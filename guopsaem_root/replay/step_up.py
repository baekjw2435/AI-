#!/usr/bin/env python3
"""Push the verified part of each root segment towards the start of the game (2026-12-10).

usage: PROVEN_DIR=... step_up.py ROUNDS.json SIZES.json REVIEW.json DICT WORD_COUNT WORK OUT.json
       [--cap S] [--workers W] [--stop-after U] [--deadline SECONDS]
For each clean segment with at least one verified position (REVIEW.json from review2.py), start at the earliest
verified position k0 and go up one move at a time:
  * if the position after the actual move, P_{k+1}, is a verified LOSS for its player to move, P_k is a WIN for the
    player who moved (the actual move wins): its certificate is built by merging (verifier_v4/merge_root_v4.py,
    no search) and checked with verify_v4 ('merge');
  * otherwise P_k is solved with a search limit of S seconds (certificate v4) and checked with verify_v4 ('search').
Going up stops at the segment start, after U consecutive undecided positions, or at the deadline.
A turning point is again a move k with P_k a verified win for the mover and P_{k+1} a verified win for the opponent.
Certificates are kept only while needed for the next merge and for turning points (their SHA-256 is recorded).
"""
import argparse
import json
from multiprocessing import Pool
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'verifier_v3')); sys.path.insert(0, str(G / 'tools'))
from verify_v3 import ModelV3  # noqa: E402
import solve_common as sc  # noqa: E402

A = M = GW = None
T_END = 0.0


def init(args, t_end):
    global A, M, GW, T_END
    A, T_END = args, t_end
    M = ModelV3(Path(args.dict).read_bytes(), args.n)
    GW = {}
    for w in M.words:
        GW.setdefault(M.word_group(w), []).append(w)


def write_pos(d, pos):
    d.mkdir(parents=True, exist_ok=True)
    (d / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
    cur, cnt, used = M.position(pos)
    (d / 'in.txt').write_bytes(M.numeric_input(cur, cnt))
    return used


def verify(d, want, nodes):
    ok, v = sc.verify(Path(A.dict), A.n, d / 'pos.json', d / 'proof.v4.gz', d / 'in.txt', want, nodes or 0)
    return ok, v.get('proof_sha256')


def search(d, pos):
    used = write_pos(d, pos)
    sol = sc.solve(d / 'in.txt', d / 'proof.v4.gz', A.cap, 1024)
    rec = {'method': 'search', 'result': sol.get('result'), 'seconds': sol.get('seconds'), 'nodes': sol.get('mid_calls')}
    if rec['result'] in ('win', 'loss') and (d / 'proof.v4.gz').exists():
        ok, h = verify(d, 'W' if rec['result'] == 'win' else 'L', sol.get('proof_nodes'))
        rec.update({'verified': ok, 'proof_sha256': h, 'proof_nodes': sol.get('proof_nodes')})
        g = sol.get('best_group')
        if rec['result'] == 'win' and g is not None and g >= 0:
            rec['winning_words'] = sorted(w for w in GW.get(g, []) if w not in used)
    return rec


def merge(d, pos, child_dir):
    write_pos(d, pos)
    r = subprocess.run([sys.executable, str(G / 'verifier_v4' / 'merge_root_v4.py'), A.dict, str(A.n), str(d / 'pos.json'),
                        str(d / 'proof.v4.gz'), f"{child_dir / 'pos.json'}:{child_dir / 'proof.v4.gz'}",
                        '--input', str(d / 'in.txt')], capture_output=True, text=True)
    rec = {'method': 'merge', 'result': None}
    if r.returncode != 0 or not (d / 'proof.v4.gz').exists():
        rec['error'] = (r.stderr or r.stdout)[-300:]
        return rec
    ok, h = verify(d, 'W', 0)
    rec.update({'result': 'win' if ok else None, 'verified': ok, 'proof_sha256': h})
    return rec


def one(s):
    key0, seg, mv, used, k0 = s['key'], s['seg'], s['moves'], s['used'], s['k0']
    if time.time() > T_END:
        return {'key': key0, 'k0': k0, 'seg_from': seg['from'], 'skipped': True, 'results': {}, 'turning_points': [], 'earliest_verified': None}
    base = Path(A.work) / key0
    segw = [x['word'] for x in mv[seg['from']:seg['to']]]

    def pos_at(k):
        return {'initial_syllable': seg['start_syllable'], 'history': segw[:k - seg['from']], 'initial_used_words': used}

    def mover(k):
        return mv[k]['turn'] if k < len(mv) else 1 - mv[k - 1]['turn']

    res = {}
    # certificate for the starting point (the review deleted most certificates)
    rec = search(base / f'p{k0}', pos_at(k0))
    rec['mover'] = mover(k0)
    res[k0] = rec
    misses = 0 if rec.get('verified') else 1
    k = k0
    while k > seg['from'] and time.time() < T_END and misses < A.stop_after:
        k -= 1
        child = res[k + 1]
        d = base / f'p{k}'
        if child.get('verified') and child['result'] == 'loss':
            rec = merge(d, pos_at(k), base / f'p{k + 1}')
            if not rec.get('verified'):
                # e.g. the canonical form of P_k drops the actual move's group, so merge_root_v4 refuses it
                err = rec.get('error') or 'merge not verified'
                rec = search(d, pos_at(k))
                rec['merge_error'] = err
        else:
            rec = search(d, pos_at(k))
        rec['mover'] = mover(k)
        rec['actual'] = mv[k]['word']
        res[k] = rec
        misses = 0 if rec.get('verified') else misses + 1
        # the child's certificate is no longer needed unless it is part of a turning point, either with the new
        # position (k, k+1) or with its own child (k+1, k+2); before 2026-12-10 15:00 the second case was missed
        def win(x):
            return bool(x and x.get('verified') and x['result'] == 'win')
        if not (win(rec) and win(child)) and not (win(child) and win(res.get(k + 2))):
            if k + 1 != k0:
                (base / f'p{k + 1}' / 'proof.v4.gz').unlink(missing_ok=True)
    tps = []
    for k in sorted(res):
        a, b = res.get(k), res.get(k + 1)
        if a and b and a.get('verified') and b.get('verified') and a['result'] == 'win' and b['result'] == 'win':
            tps.append({'ply': k + 1, 'player_index': a['mover'], 'actual': mv[k]['word'], 'winning_alternatives': a.get('winning_words')})
    return {'key': key0, 'k0': k0, 'seg_from': seg['from'], 'results': res, 'turning_points': tps,
            'earliest_verified': min([k for k, x in res.items() if x.get('verified')], default=None)}


def main():
    ap = argparse.ArgumentParser()
    for x in ('rounds', 'sizes', 'review', 'dict'):
        ap.add_argument(x)
    ap.add_argument('n', type=int); ap.add_argument('work'); ap.add_argument('out')
    ap.add_argument('--cap', type=float, default=30.0); ap.add_argument('--workers', type=int, default=3)
    ap.add_argument('--stop-after', type=int, default=2); ap.add_argument('--deadline', type=float, default=9000)
    a = ap.parse_args()
    t_end = time.time() + a.deadline
    W = set(Path(a.dict).read_text(encoding='utf-8').split())
    R = {(r['match_id'], r['round']): r for r in json.loads(Path(a.rounds).read_text(encoding='utf-8'))['rounds']}
    S = json.loads(Path(a.sizes).read_text(encoding='utf-8'))
    P = json.loads(Path(a.review).read_text(encoding='utf-8'))['positions']
    jobs = []
    for s in S:
        r = R[(s['match_id'], s['round'])]
        seg = r['root_segments'][s['seg']]
        ks = [x['k'] for x in P.values() if x['match_id'] == s['match_id'] and x['round'] == s['round'] and x['seg'] == s['seg'] and x.get('verified')]
        if not ks or min(ks) <= seg['from']:
            continue
        jobs.append({'key': f"{s['match_id']}_r{s['round']}_s{s['seg']}", 'seg': seg, 'moves': r['moves'],
                     'used': sorted({x['word'] for x in r['moves'][:seg['from']]} & W), 'k0': min(ks),
                     'names': r['names']})
    jobs.sort(key=lambda j: j['k0'] - j['seg']['from'])
    print('segments', len(jobs), flush=True)
    out = []
    t0 = time.time()
    with Pool(a.workers, initializer=init, initargs=(a, t_end)) as pool:
        for i, o in enumerate(pool.imap_unordered(one, jobs), 1):
            j = next(x for x in jobs if x['key'] == o['key'])
            o['names'] = j['names']
            out.append(o)
            if i % 10 == 0:
                Path(a.out).write_text(json.dumps({'partial': True, 'segments': out}, ensure_ascii=False) + '\n', encoding='utf-8')
                print(i, round(time.time() - t0), 'verified', sum(sum(1 for x in s['results'].values() if x.get('verified')) for s in out),
                      'new turning points', sum(len(s['turning_points']) for s in out), flush=True)
    Path(a.out).write_text(json.dumps({'partial': False, 'cap': a.cap, 'segments': out}, ensure_ascii=False) + '\n', encoding='utf-8')
    print('done', len(out), round(time.time() - t0), flush=True)


if __name__ == '__main__':
    main()

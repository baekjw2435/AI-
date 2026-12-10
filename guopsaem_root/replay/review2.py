#!/usr/bin/env python3
"""Solve the small and static positions of the clean root segments, then find turning points (2026-12-10).

usage: review2.py ROUNDS.json SIZES.json DICT WORD_COUNT WORK OUT.json [--cap S] [--max-core C] [--workers W]
Positions (same convention as review.py) whose canonical form is static or has at most C words are solved with a
search limit of S seconds (certificate v4) and checked with verify_v4 (all acceptance conditions). The certificate
is kept only for positions that take part in a turning point; for the others its SHA-256 is recorded and the file
removed (it can be rebuilt by solving the same position again). A turning point ('missed win') is a move k with
P_k a verified win for the player who moved and P_{k+1} a verified win for the opponent.
"""
import argparse
import hashlib
import json
from multiprocessing import Pool
from pathlib import Path
import shutil
import sys
import time

G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'verifier_v3')); sys.path.insert(0, str(G / 'tools'))
from verify_v3 import ModelV3  # noqa: E402
import solve_common as sc  # noqa: E402

A = M = GW = None


def init(args):
    global A, M, GW
    A = args
    M = ModelV3(Path(args.dict).read_bytes(), args.n)
    GW = {}
    for w in M.words:
        GW.setdefault(M.word_group(w), []).append(w)


def one(job):
    key, pos = job
    d = Path(A.work) / key
    d.mkdir(parents=True, exist_ok=True)
    (d / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
    cur, cnt, used = M.position(pos)
    (d / 'in.txt').write_bytes(M.numeric_input(cur, cnt))
    sol = sc.solve(d / 'in.txt', d / 'proof.v4.gz', A.cap, 512)
    rec = {'key': key, 'result': sol.get('result'), 'seconds': sol.get('seconds'), 'nodes': sol.get('mid_calls'),
           'proof_nodes': sol.get('proof_nodes'), 'best_group': sol.get('best_group')}
    if rec['result'] in ('win', 'loss') and (d / 'proof.v4.gz').exists():
        ok, v = sc.verify(Path(A.dict), A.n, d / 'pos.json', d / 'proof.v4.gz', d / 'in.txt',
                          'W' if rec['result'] == 'win' else 'L', rec['proof_nodes'] or 0)
        rec['verified'] = ok
        rec['proof_sha256'] = v.get('proof_sha256')
        if rec['result'] == 'win' and (rec['best_group'] or -1) >= 0:
            g = rec['best_group']
            rec['winning_words'] = sorted(w for w in GW.get(g, []) if w not in used)
            rec['winning_to'] = M.names[M.edges[g][1]]
    return rec


def main():
    ap = argparse.ArgumentParser()
    for x in ('rounds', 'sizes', 'dict'):
        ap.add_argument(x)
    ap.add_argument('n', type=int); ap.add_argument('work'); ap.add_argument('out')
    ap.add_argument('--cap', type=float, default=2.0); ap.add_argument('--max-core', type=int, default=1000)
    ap.add_argument('--workers', type=int, default=3)
    a = ap.parse_args()
    R = {(r['match_id'], r['round']): r for r in json.loads(Path(a.rounds).read_text(encoding='utf-8'))['rounds']}
    S = json.loads(Path(a.sizes).read_text(encoding='utf-8'))
    jobs, meta = [], {}
    for s in S:
        r = R[(s['match_id'], s['round'])]
        seg = r['root_segments'][s['seg']]
        mv = r['moves']
        used = sorted({x['word'] for x in mv[:seg['from']]} & WORDS)
        segw = [x['word'] for x in mv[seg['from']:seg['to']]]
        for row in s['rows']:
            if 'error' in row or not (row['static'] != -1 or row['core_words'] <= a.max_core):
                continue
            k = row['k']
            key = f"{s['match_id']}_r{s['round']}_s{s['seg']}_p{k}"
            pos = {'initial_syllable': seg['start_syllable'], 'history': segw[:k - seg['from']], 'initial_used_words': used}
            mover = mv[k]['turn'] if k < len(mv) else 1 - mv[k - 1]['turn']
            meta[key] = {'match_id': s['match_id'], 'round': s['round'], 'seg': s['seg'], 'k': k, 'mover': mover,
                         'names': r['names'], 'actual': mv[k]['word'] if k < len(mv) else None, 'static': row['static'],
                         'core_words': row['core_words'], 'segment_to': seg['to'], 'round_moves': len(mv), 'loser': r['loser']}
            jobs.append((key, pos))
    jobs.sort(key=lambda j: meta[j[0]]['core_words'])
    print('positions to solve', len(jobs), flush=True)
    t0 = time.time()
    res = {}
    with Pool(a.workers, initializer=init, initargs=(a,)) as pool:
        for i, rec in enumerate(pool.imap_unordered(one, jobs, chunksize=2), 1):
            rec.update(meta[rec['key']])
            res[rec['key']] = rec
            if i % 200 == 0:
                print(i, round(time.time() - t0), sum(1 for x in res.values() if x.get('verified')), flush=True)
    # turning points
    tps = []
    for key, x in res.items():
        nxt = f"{x['match_id']}_r{x['round']}_s{x['seg']}_p{x['k'] + 1}"
        y = res.get(nxt)
        if not y or not x.get('verified') or not y.get('verified') or x['k'] >= x['segment_to']:
            continue
        if x['result'] == 'win' and y['result'] == 'win':
            tps.append({'match_id': x['match_id'], 'round': x['round'], 'ply': x['k'] + 1,
                        'player': x['names'][x['mover']] if x['mover'] < len(x['names']) else x['mover'],
                        'actual': x['actual'], 'winning_alternatives': x.get('winning_words'), 'to': x.get('winning_to'),
                        'keys': [key, nxt]})
        if x['result'] == 'loss' and y['result'] == 'loss':
            tps.append({'inconsistent': True, 'keys': [key, nxt]})
    keep = {k for t in tps for k in t['keys']}
    for key in res:
        if key not in keep:
            shutil.rmtree(Path(a.work) / key, ignore_errors=True)
    Path(a.out).write_text(json.dumps({'cap': a.cap, 'max_core': a.max_core, 'dictionary': a.dict, 'positions': res,
                                       'turning_points': tps}, ensure_ascii=False) + '\n', encoding='utf-8')
    print('done', len(res), round(time.time() - t0), 'verified', sum(1 for x in res.values() if x.get('verified')),
          'turning points', len(tps), flush=True)


WORDS = set()
if __name__ == '__main__':
    WORDS = set(Path(sys.argv[3]).read_text(encoding='utf-8').split())
    main()

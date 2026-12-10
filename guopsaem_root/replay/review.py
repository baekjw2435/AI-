#!/usr/bin/env python3
"""Backward review of pure-root segments of real games (2026-12-10).

usage: review.py ROUNDS.json DICT WORD_COUNT WORK OUT.json [--cap S] [--min-len L] [--workers W] [--stop-after U]
ROUNDS.json comes from parse_morae.py (same dictionary). Rounds with skill mode or letter-ban mode are skipped.
For every root segment of at least L moves, positions are solved from the END backwards:
  P_k = the position before move k of the round (k = segment end: the position after the last root word).
  It is given to the model as initial_syllable = the syllable received at the segment start, history = the segment
  words before k, initial_used_words = every dictionary word played earlier in the same round.
Each position: one solver_v5 call (search limit S seconds, certificate v4 if solved), then verify_v4 with all
acceptance conditions (solve_common.verify). Going backwards stops after U consecutive undecided positions.
A move k is a turning point ('missed win') when P_k is a verified win for the player who moved at k and P_{k+1} is
a verified win for the opponent. The winning alternative is the group the solver proved (best_group), named with
the unused words of that group. Verdicts are for the root dictionary game; real games also allow non-root words and
the flood rule (a syllable sent many times in a round gets locked), which the model does not have: the number of
earlier sends of the alternative's end syllable in the round is reported next to each finding.
"""
import argparse
import json
from multiprocessing import Pool
from pathlib import Path
import sys
import time

G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'verifier_v3')); sys.path.insert(0, str(G / 'tools'))
from verify_v3 import ModelV3  # noqa: E402
import solve_common as sc  # noqa: E402

A = None
M = None
GW = None


def init(args):
    global A, M, GW
    A = args
    M = ModelV3(Path(args.dict).read_bytes(), args.n)
    GW = {}
    for w in M.words:
        GW.setdefault(M.word_group(w), []).append(w)


def solve_pos(pos, d):
    d.mkdir(parents=True, exist_ok=True)
    (d / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
    try:
        cur, cnt, used = M.position(pos)
    except Exception as e:  # noqa: BLE001
        return {'result': 'bad_position', 'error': str(e)[:200]}
    core, st = M.normalize(cur, cnt)
    (d / 'in.txt').write_bytes(M.numeric_input(cur, cnt))
    t0 = time.time()
    sol = sc.solve(d / 'in.txt', d / 'proof.v4.gz', A.cap, 512)
    rec = {'result': sol.get('result'), 'seconds': sol.get('seconds'), 'nodes': sol.get('mid_calls'), 'static': st,
           'proof_nodes': sol.get('proof_nodes'), 'best_group': sol.get('best_group'), 'wall': round(time.time() - t0, 3),
           'core_words': sum(core) if st == -1 else 0}
    if rec['result'] in ('win', 'loss') and (d / 'proof.v4.gz').exists():
        ok, v = sc.verify(Path(A.dict), A.n, d / 'pos.json', d / 'proof.v4.gz', d / 'in.txt',
                          'W' if rec['result'] == 'win' else 'L', rec['proof_nodes'] or 0)
        rec['verified'] = ok
        rec['verify_seconds'] = v.get('elapsed_seconds')
        if not ok:
            rec['verify_error'] = {k: v.get(k) for k in ('acceptance', 'error')}
        if rec['result'] == 'win' and rec['best_group'] is not None and rec['best_group'] >= 0:
            g = rec['best_group']
            rec['winning_words'] = sorted(w for w in GW.get(g, []) if w not in used)
            rec['winning_to'] = M.names[M.edges[g][1]]
    else:
        (d / 'proof.v4.gz').unlink(missing_ok=True)
    return rec


def one(job):
    r, si = job
    seg = r['root_segments'][si]
    mv = r['moves']
    words = set()  # dictionary words played earlier in the round
    for x in mv[:seg['from']]:
        if x['word'] in M.word_group_key:
            words.add(x['word'])
    segw = [x['word'] for x in mv[seg['from']:seg['to']]]
    base = Path(A.work) / f"{r['match_id']}_r{r['round']}_s{si}"
    out = {'match_id': r['match_id'], 'round': r['round'], 'names': r['names'], 'segment': seg, 'words': segw,
           'loser': r['loser'], 'positions': {}}
    miss = 0
    for k in range(seg['to'], seg['from'] - 1, -1):
        mover = mv[k]['turn'] if k < len(mv) else (1 - mv[k - 1]['turn'])
        pos = {'initial_syllable': seg['start_syllable'], 'history': segw[:k - seg['from']],
               'initial_used_words': sorted(words)}
        rec = solve_pos(pos, base / f'p{k}')
        rec['mover'] = mover
        rec['actual_move'] = mv[k]['word'] if k < len(mv) else None
        out['positions'][k] = rec
        if rec['result'] in ('win', 'loss') and rec.get('verified'):
            miss = 0
        else:
            miss += 1
            if miss >= A.stop_after:
                break
    # turning points
    P = out['positions']
    found = []
    for k in range(seg['from'], seg['to']):
        a, b = P.get(k), P.get(k + 1)
        if not a or not b or not a.get('verified') or not b.get('verified'):
            continue
        if a['result'] == 'win' and b['result'] == 'win':
            syl = a.get('winning_to')
            sends = sum(1 for x in mv[:k] if x['word'][-1] == (a.get('winning_words') or ['?'])[0][-1])
            found.append({'move_index': k, 'ply_in_round': k + 1, 'player': r['names'][a['mover']] if a['mover'] < len(r['names']) else a['mover'],
                          'actual': mv[k]['word'], 'winning_alternatives': a.get('winning_words'), 'to': syl,
                          'earlier_sends_of_alternative_end': sends})
        if a['result'] == 'loss' and b['result'] == 'loss':
            found.append({'move_index': k, 'inconsistent': True})
    out['turning_points'] = found
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rounds'); ap.add_argument('dict'); ap.add_argument('n', type=int); ap.add_argument('work'); ap.add_argument('out')
    ap.add_argument('--cap', type=float, default=2.0); ap.add_argument('--min-len', type=int, default=10)
    ap.add_argument('--workers', type=int, default=3); ap.add_argument('--stop-after', type=int, default=2)
    ap.add_argument('--limit', type=int, default=0)
    a = ap.parse_args()
    R = json.loads(Path(a.rounds).read_text(encoding='utf-8'))['rounds']
    jobs = [(r, i) for r in R if not r['skill_mode'] and not r['letter_ban_mode']
            for i, s in enumerate(r['root_segments']) if s['length'] >= a.min_len]
    jobs.sort(key=lambda j: -j[0]['root_segments'][j[1]]['length'])
    if a.limit:
        jobs = jobs[:a.limit]
    print('segments', len(jobs), flush=True)
    t0 = time.time()
    res = []
    with Pool(a.workers, initializer=init, initargs=(a,)) as pool:
        for i, o in enumerate(pool.imap_unordered(one, jobs), 1):
            res.append(o)
            if i % 20 == 0:
                Path(a.out).write_text(json.dumps({'partial': True, 'segments': res}, ensure_ascii=False) + '\n', encoding='utf-8')
                print(i, round(time.time() - t0), sum(len(x['turning_points']) for x in res), flush=True)
    Path(a.out).write_text(json.dumps({'partial': False, 'cap': a.cap, 'min_len': a.min_len, 'dictionary': a.dict,
                                       'segments': res}, ensure_ascii=False) + '\n', encoding='utf-8')
    print('done', len(res), round(time.time() - t0), 'turning points', sum(len(x['turning_points']) for x in res))


if __name__ == '__main__':
    main()

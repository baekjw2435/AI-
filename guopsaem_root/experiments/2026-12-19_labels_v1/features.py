#!/usr/bin/env python3
"""Cheap structural features of every move in labels_v1.jsonl, computed in the root model at the next position
(opponent to move). Inputs for later comparison of evaluation methods only; they are not verdicts.
 next_static: static label of the next position for the opponent (1 W, 0 L, -1 none)
 opp_groups / opp_words: opponent's raw legal move groups / words
 next_core_words / next_core_groups: size of the normalized next position
 opp_core_moves: opponent's move groups that survive normalization
 opp_self_loop_words: unused words at the next vertex that start and end there (single-source loops)
 opp_instant_wins: opponent replies after which we are statically lost (traps)
 opp_bad_replies: opponent replies after which we are statically won
 our_min_groups / our_mean_groups: our raw legal groups after each opponent reply (two-ply mobility)"""
import json, sys, statistics
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
GT = Path('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_testset_v1')
M = ModelV3((GT / 'words_2942.txt').read_bytes(), 2942)
GW = {}
for w in sorted(M.words): GW.setdefault(M.word_group(w), []).append(w)
def word_for(g, used):
    for w in GW[g]:
        if w not in used: return w
def feats(pos):
    v, cnt, used = M.position(pos)
    S, st = M.normalize(v, cnt)
    legal = [g for g in M.available[v] if cnt[g] > 0]
    f = {'next_static': st, 'opp_groups': len(legal), 'opp_words': sum(cnt[g] for g in legal),
         'next_core_words': sum(S) if st == -1 else 0, 'next_core_groups': sum(1 for x in S if x) if st == -1 else 0,
         'opp_core_moves': sum(1 for g in M.available[v] if S[g] > 0) if st == -1 else 0,
         'opp_self_loop_words': sum(cnt[g] for g in legal if M.edges[g][0] == (v,) and M.edges[g][1] == v)}
    wins = bad = 0; ours = []
    for g in legal:
        w = word_for(g, used)
        p2 = dict(pos); p2['history'] = list(pos['history']) + [w]
        v2, c2, u2 = M.position(p2)
        S2, st2 = M.normalize(v2, c2)
        if st2 == 0: wins += 1
        elif st2 == 1: bad += 1
        ours.append(sum(1 for h in M.available[v2] if c2[h] > 0))
    f.update({'opp_instant_wins': wins, 'opp_bad_replies': bad,
              'our_min_groups': min(ours) if ours else 0, 'our_mean_groups': round(statistics.mean(ours), 3) if ours else 0})
    return f
def item_rows(l):
    it = json.loads(l); rows = []
    for m in it['moves']:
        p = dict(it['position']); p['history'] = list(p.get('history', [])) + [m['word']]
        rows.append(json.dumps({'item': it['id'], 'group': m['group'], 'value': m['value'], **feats(p)}, ensure_ascii=False))
    return rows
if __name__ == '__main__':
    from multiprocessing import Pool
    lines = open('labels_v1.jsonl', encoding='utf-8').read().splitlines()
    with Pool(4) as pool, open('features_v1.jsonl', 'w', encoding='utf-8') as fo:
        for rows in pool.imap(item_rows, lines, chunksize=4):
            for r in rows: fo.write(r + '\n')
    print('done')

#!/usr/bin/env python3
"""Supplementary test set v1s (2026-12-19), selected by remaining core words, fixed before any computation.
Bins: <=500, 501-1000, 1001-1500, 1501-2000, >=2001 core words. Candidates: ../gt/candidates.json (clean rounds,
non-static, >=2 legal groups), excluding the 15 matches of testset_v1. One position per match over the whole set.
Per bin: random order (seed 20261220); bins take turns; a position is taken if its legal moves still fit in the
bin's budget of 60 moves; a bin stops when nothing fits. All raw legal groups are children (pre-normalization)."""
import json, random, sys, collections
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
G = Path('../gt')
M = ModelV3(Path('words_2942.txt').read_bytes(), 2942)
C = json.load(open(G / 'candidates.json'))
V1 = json.load(open(G / 'testset_v1.json'))
v1m = {p['match_id'] for p in V1}
ROUNDS = {(r['match_id'], r['round']): r for r in json.load(open(G / 'rounds_2942.json'))['rounds']}
BINS = [('B1', 0, 500), ('B2', 501, 1000), ('B3', 1001, 1500), ('B4', 1501, 2000), ('B5', 2001, 10**9)]
BUDGET = 60
rng = random.Random(20261220)
pools = {}
for name, lo, hi in BINS:
    xs = [c for c in C if lo <= c['core_words'] <= hi and c['match_id'] not in v1m]
    xs.sort(key=lambda c: c['input_sha256']); rng.shuffle(xs); pools[name] = xs
print({k: len(v) for k, v in pools.items()})
used_m = set(); chosen = {n: [] for n, _, _ in BINS}; left = {n: BUDGET for n, _, _ in BINS}; ptr = {n: 0 for n, _, _ in BINS}
active = [n for n, _, _ in BINS]
while active:
    for n in list(active):
        xs = pools[n]; took = False
        while ptr[n] < len(xs):
            c = xs[ptr[n]]; ptr[n] += 1
            if c['match_id'] in used_m or c['legal_groups'] > left[n]: continue
            chosen[n].append(c); used_m.add(c['match_id']); left[n] -= c['legal_groups']; took = True; break
        if not took or left[n] < 2: active.remove(n)
out = []
for n, lo, hi in BINS:
    for i, c in enumerate(chosen[n], 1):
        p = dict(c); p['bin'] = n; p['id'] = f'{n}-{i:02d}'
        pos = p['position']; v, cnt, used = M.position(pos)
        # FLOOD bookkeeping (not in the model): how often each final syllable was sent earlier in this round
        r = ROUNDS[(c['match_id'], c['round'])]
        sent = collections.Counter(mv['word'][-1] for mv in r['moves'][:c['ply']])
        p['flood_sent_counts_top'] = sent.most_common(3)
        p['flood_markers_before'] = [[m['at_move'], m['what'], m['args']] for m in r['markers'] if m['kind'] == 'bc' and m['at_move'] <= c['ply']]
        kids = []
        for g in M.available[v]:
            if cnt[g] == 0: continue
            ws = sorted(w for w, k in M.word_group_key.items() if M.group[k] == g and w not in used)
            tgt = M.names[M.edges[g][1]]
            kids.append({'group': g, 'words': ws, 'target': tgt, 'pos': dict(pos, history=[ws[0]]),
                         'flood_sent_count_of_next': sent.get(ws[0][-1], 0)})
        assert len(kids) == c['legal_groups']
        p['children'] = kids
        out.append(p)
        print(p['id'], c['match_id'][:8], 'ply', c['ply'], c['syllable'], 'core', c['core_words'], 'legal', c['legal_groups'], c['phrase_rule'][:2], 'flood', c['flood'], 'maxsent', sent.most_common(1))
print('positions', len(out), 'children', sum(len(p['children']) for p in out), {n: BUDGET - left[n] for n in left})
Path('testset_supp_v1.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')

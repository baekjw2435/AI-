#!/usr/bin/env python3
"""Facts about the 면 hub in the 3,683-word list (2026-12-02): words into and out of 면, pair cancellation at the basic
position, and whether short forced returns to 면 exist (static check that ignores word depletion; not a proof).

usage: hub_facts.py OUT.json
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

G = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(G / 'verifier_v3'))
from verify_v3 import ModelV3  # noqa: E402

m = ModelV3((G / 'words_3683.txt').read_bytes(), 3683)
gw = defaultdict(list)
for x in m.words:
    gw[m.word_group(x)].append(x)
M = {n: i for i, n in enumerate(m.names)}['면']
cur, cnt, _ = m.position({'initial_syllable': '면', 'history': []})
paired = m.reduce(cur, cnt)
core, _ = m.normalize(cur, cnt)
ret = defaultdict(int)
for g, (src, t) in enumerate(m.edges):
    if t == M and cnt[g]:
        for s in src:
            ret[s] += cnt[g]


def opts(v):
    return [(g, m.edges[g][1]) for g in m.available[v] if cnt[g]]


out_g = [g for g in m.available[M] if cnt[g]]
in_g = [g for g, (src, t) in enumerate(m.edges) if t == M and cnt[g]]
doc = {'out_groups': len(out_g), 'out_words': sum(cnt[g] for g in out_g),
       'in_groups': len(in_g), 'in_words': sum(cnt[g] for g in in_g),
       'out': [{'words': sorted(gw[g]), 'to': m.names[m.edges[g][1]], 'count': cnt[g], 'after_pairing': paired[g],
                'core': core[g]} for g in out_g],
       'core_first_moves': []}
for g in out_g:
    if not core[g]:
        continue
    X = m.edges[g][1]
    three = [m.names[Y] for _, Y in opts(X) if ret[Y] == 0]
    four = []
    for gy, Y in opts(X):
        oz = opts(Y)
        if oz and all(Z != M and ret[Z] > 0 for _, Z in oz):
            four.append(sorted(gw[gy]))
    doc['core_first_moves'].append({'words': sorted(gw[g]), 'to': m.names[X], 'b_options': len(opts(X)),
                                    'three_ply_return_for_every_b_option': not three, 'b_options_without_return': three,
                                    'four_ply_return_moves_when_opponent_at_면': four})
Path(sys.argv[1]).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(doc['out_groups'], doc['out_words'], doc['in_groups'], doc['in_words'], len(doc['core_first_moves']))
for c in doc['core_first_moves']:
    print(c['to'], c['three_ply_return_for_every_b_option'], c['four_ply_return_moves_when_opponent_at_면'])

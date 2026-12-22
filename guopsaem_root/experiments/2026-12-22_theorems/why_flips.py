import json, sys
from flips_syllables import *
R3 = json.load(open('one_syllable.json'))
for k in (16, 20, 24): print(k, 'unsolved cells', sum(x == '?' for kk, s, n, v, w in R3 if kk == k for x in v.values()), 'of', sum(16 for r in R3 if r[0] == k), 'by syllable', {q: sum(v[q] == '?' for kk, s, n, v, w in R3 if kk == k) for q in SY if any(v[q] == '?' for kk, s, n, v, w in R3 if kk == k)})
base = values(lst(grow.order[:16]))
for n in (4, 8, 12):
    for i in range(24):
        add = random.Random(f'add{n}-{i}').sample(grow.order[16:88], n); W = lst(grow.order[:16] + add); v = next(x[2] for j, x in enumerate(json.load(open('flips_syllables.json'))) if x[0] == n and j % 24 == i)
        f = {s: base[s] + '->' + v[s] for s in SY if v[s] not in (base[s], '?')}
        if f:
            m = ModelV3('\n'.join(W).encode(), 0); dead = [w for w in W if w[-1] not in {x[0] for x in W} and conv(w[-1]) not in {x[0] for x in W}]
            print(n, i, f, '벚/벳 added:', [s for s in add if s in '벚벳'], 'words into dead ends:', dead)

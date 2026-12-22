"""Random tiny dictionaries: every extracted theorem is compared with exhaustive search in random positions that satisfy it."""
import random, sys
from functools import lru_cache
from theorems import *
seed0, N = int(sys.argv[1]), int(sys.argv[2]); checked = used = bad = th = big = dyn = 0
SY = '가나다라마바사아랴략약리이녀여낙락'
for seed in range(seed0, seed0 + N):
    rng = random.Random(seed); sy = rng.sample(SY, rng.randint(4, 6)); mids = '갹걱격곡'
    W = sorted({rng.choice(sy) + ''.join(rng.choice(mids) for _ in range(rng.randint(0, 1))) + rng.choice(sy) for _ in range(rng.randint(8, 15))})
    m = ModelV3('\n'.join(W).encode(), 0); E = m.edges; n = len(m.keys)
    @lru_cache(None)
    def val(v, c):                              # exhaustive on the raw counts, no reductions at all
        for g in m.available[v]:
            if c[g]:
                d = c[:g] + (c[g] - 1,) + c[g + 1:]
                if not val(E[g][1], d): return 1
        return 0
    X = Extractor(m)
    def moves(node, v, c):
        c = tuple(c); w = val(v, c); mv = {}
        for g in m.available[v]:
            if c[g]:
                d = c[:g] + (c[g] - 1,) + c[g + 1:]
                if not w: mv[g] = None
                elif not val(E[g][1], d): return {g: None}
        return mv
    full = tuple(m.full_counts)
    for v in range(n): X.prove(v, X.reduced(full), val(v, full), None, moves)
    th += X.made; dyn += X.made - X.static_made; big += sum(1 for L in X.store.values() for G in L if any(lo > 0 for _, (lo, hi) in G))
    for _ in range(400):
        raw = tuple(rng.randint(0, k) if rng.random() < .5 else k for k in full); red = X.reduced(raw)
        for (v, r), L in X.store.items():
            for G in L:
                checked += 1
                if X.holds(G, red):
                    used += 1
                    if val(v, raw) != r: bad += 1
print('dictionaries', N, 'theorems', th, 'needing real play (not static)', dyn, 'checks', checked, 'applied', used, 'WRONG', bad)

"""Whole pipeline (reductions + labels + loop-parity rule) against exhaustive search written straight from the raw rules, random dictionaries with 두음."""
import sys; from loop_reach import *; from functools import lru_cache
from verify_v3 import conv
seed0 = int(sys.argv[1]); pos = bad = fired = 0; t = time.time()
import loop_reach as LR; orig = LR.scc_even
def counted(m, c, v):
    global fired
    r = orig(m, c, v); fired += r; return r
LR.scc_even = counted
seed = seed0
while time.time() - t < 35:
    seed += 1; rng = random.Random(seed); sy = rng.sample('가나다마바락낙름늠려여', rng.randint(4, 7))
    W = sorted({rng.choice(sy) + ''.join(rng.choice('갹걱격곡') for _ in range(rng.randint(0, 1))) + rng.choice(sy) for _ in range(rng.randint(9, 17))} | {s + s for s in rng.sample(sy, 1)}); n = len(W)
    @lru_cache(None)
    def raw(h, used): return any(not used >> i & 1 and w[0] in (h, conv(h)) and not raw(w[-1], used | 1 << i) for i, w in enumerate(W))
    m = ModelV3('\n'.join(W).encode(), n)
    for h in sorted({w[-1] for w in W}):
        v, c, _ = m.position({'initial_syllable': h, 'history': []}); pos += 1; bad += int(LR.solve(m, v, c, True, 10**6)[0]) != int(raw(h, 0))
print('seed', seed0, 'dictionaries', seed - seed0, 'positions', pos, 'rule fired', fired, 'WRONG', bad)

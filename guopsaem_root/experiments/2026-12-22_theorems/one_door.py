"""ONE-DOOR RULE.  In the reduced game, let X != current vertex have an odd single-source loop (one left after cancelling), no shared loop, and exactly ONE
remaining non-loop word entering it.  Whoever plays that word loses: nobody has held X before, so the loop is unused; afterwards X can never be entered
again, so the receiver wins (without the loop if that wins, otherwise by playing the loop).  Hence the word can be deleted.  Repeat with the old reductions."""
from theorems import *
def close(m, v, counts, log=None):
    c = bytearray(counts); loop = {m.edges[g][1]: g for g in m.loops}; shared = {t for g, (s, t) in enumerate(m.edges) if len(s) > 1 and t in s}
    while True:
        k, st = m.normalize(v, bytes(c))
        if st != -1: return k, st
        c = bytearray(k); ent = {}
        for g, (src, t) in enumerate(m.edges):
            if c[g] and src != (t,): ent.setdefault(t, []).append(g)
        kill = [(x, G[0]) for x, G in ent.items() if x != v and x in loop and c[loop[x]] % 2 and x not in shared and len(G) == 1 and c[G[0]] == 1]
        if not kill: return bytes(c), -1
        if log is not None: log.append([(m.names[x], g) for x, g in kill])
        for x, g in kill: c[g] = 0
def brute_test(seed0, secs):
    import random, time; from functools import lru_cache; from verify_v3 import conv
    t = time.time(); seed = seed0; pos = bad = used = dec = 0
    while time.time() - t < secs:
        seed += 1; rng = random.Random(seed); sy = rng.sample('가나다마바락낙름늠려여', rng.randint(4, 8))
        W = sorted({rng.choice(sy) + ''.join(rng.choice('갹걱격곡') for _ in range(rng.randint(0, 1))) + rng.choice(sy) for _ in range(rng.randint(8, 16))} | {s + s for s in rng.sample(sy, 2)}); E = [(w[0], w[-1]) for w in W]
        @lru_cache(None)
        def raw(h, u): return any(not u >> i & 1 and a in (h, conv(h)) and not raw(b, u | 1 << i) for i, (a, b) in enumerate(E))
        m = ModelV3('\n'.join(W).encode(), len(W))
        @lru_cache(None)
        def val(v, c):
            c, st = m.normalize(v, c)
            if st != -1: return st
            for g in m.available[v]:
                if c[g]:
                    d = bytearray(c); d[g] -= 1
                    if not val(m.edges[g][1], bytes(d)): return 1
            return 0
        for h in sorted({w[-1] for w in W}):
            v, c, _ = m.position({'initial_syllable': h, 'history': []}); L = []; k, st = close(m, v, c, L); pos += 1; used += bool(L); dec += bool(L) and st != -1
            bad += int(st if st != -1 else val(v, k)) != int(raw(h, 0))
    print('dictionaries', seed - seed0, 'positions', pos, 'rule used in', used, 'decided outright', dec, 'WRONG', bad)
if __name__ == '__main__':
    if sys.argv[1] == 'test': brute_test(int(sys.argv[2]), 25); sys.exit()
    for path, n in ((R / 'site/words_2948.txt', 2948), (R / 'words_2280.txt', 2280)):
        m = ModelV3(path.read_bytes(), n); W = m.words; v, c, _ = m.position({'initial_syllable': '면', 'history': []}); a, st = m.normalize(v, c); L = []; b, s2 = close(m, v, c, L)
        name = lambda g: '·'.join(w for w in W if m.word_group[m.word_group_key and w] == g) if False else '·'.join(w for w in W if m.word_group(w) == g)
        print(n, 'words: core', sum(a), 'words', sum(1 for x in a if x), 'groups ->', sum(b), 'words', sum(1 for x in b if x), 'groups; status', s2, 'rounds', len(L))
        for i, r in enumerate(L): print('  round', i + 1, [f'{x}<-{name(g)}' for x, g in r])
        fm = lambda c: [m.names[m.edges[g][1]] for g in m.available[v] if c[g]]
        print('  first moves of 면 before', fm(a), 'after', fm(b)); alive = lambda c: len({s for g, (src, t) in enumerate(m.edges) if c[g] for s in src}); print('  syllables', alive(a), '->', alive(b))

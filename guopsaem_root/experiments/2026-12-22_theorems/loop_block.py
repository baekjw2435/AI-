"""201 words: which words create the odd closed trails that stop the two-move proof of 락 (낙타사슴 -> 슴벅/슴뻑 -> loop theorem)?"""
from loop_reach import *
for k in (32, 34, 35, 36, 88, 120):
    W = grow.sub(k); m = ModelV3('\n'.join(W).encode(), len(W))
    for h in (['낙타사슴', '슴벅'], ['낙타사슴', '슴뻑']):
        v, c, _ = m.position({'initial_syllable': '락', 'history': h}); c, st = m.normalize(v, c)
        if st != -1: print(k, len(W), h, 'static', 'LW'[st]); continue
        l = {m.edges[g][1]: g for g in m.loops}.get(v); ok = scc_even(m, c, v); out = f'{k} {len(W)} {h} loop {bool(l is not None and c[l])} even {ok} core words {sum(c)}'
        if not ok and k <= 36:
            fix = []
            for g in range(len(c)):
                if c[g]:
                    d = bytearray(c); d[g] = 0; d, s2 = m.normalize(v, bytes(d))
                    if s2 == 1 or (s2 == -1 and l is not None and d[l] and scc_even(m, d, v)): fix.append('·'.join(w for w in W if m.word_group(w) == g))
            out += f' | removing any ONE of these word groups makes the theorem apply: {fix}'
        print(out)

import sys; from loop_reach import *; import loop_reach as LR, multiprocessing as mp
def one(a):
    k, s = a; W = grow.sub(k); m = ModelV3('\n'.join(W).encode(), len(W)); v0, c0, _ = m.position({'initial_syllable': s, 'history': []}); kinds = {'no way back': 0, 'way back, all even': 0}; orig = scc_even
    def f(mm, c, v):
        r = orig(mm, c, v)
        if r: kinds['way back, all even' if any(c[g] and t == v and src != (v,) for g, (src, t) in enumerate(mm.edges)) else 'no way back'] += 1
        return r
    LR.scc_even = f; r = solve(m, v0, c0, True, 3500); LR.scc_even = orig
    simple = lambda mm, c, v: not any(c[g] and t == v and src != (v,) for g, (src, t) in enumerate(mm.edges))
    LR.scc_even = simple; q = solve(m, v0, c0, True, 3500); LR.scc_even = orig
    return k, len(W), s, 'general', r, 'only the no-way-back form', q, kinds
if __name__ == '__main__':
    with mp.Pool(3) as p:
        for r in p.imap(one, [(32, s) for s in '꾼둑락춤몽급'] + [(28, s) for s in '형름꽝'] + [(24, s) for s in '균겅쇄틀면']): print(*r, flush=True)
    F = (R / 'site/words_2948.txt').read_text().split(); m = ModelV3('\n'.join(F).encode(), 2948); v, c, _ = m.position({'initial_syllable': '면', 'history': []}); c, st = m.normalize(v, c); L = []
    for l in m.loops:
        t = m.edges[l][1]
        if c[l]:
            inw = sum(c[g] for g, (src, x) in enumerate(m.edges) if x == t and g != l); L.append((inw, m.names[t], [w for w in F if m.word_group(w) == l], [w for g, (src, x) in enumerate(m.edges) if x == t and g != l and c[g] for w in F if m.word_group(w) == g][:4]))
    L.sort(); print('full list: syllables with an odd loop left', len(L), 'of', sum(1 for g in range(1) ) and len({m.edges[g][1] for g in range(len(c)) if c[g]})); print('entering words <=2:', sum(x[0] <= 2 for x in L)); print([x[:2] + (x[3],) for x in L if x[0] <= 2])

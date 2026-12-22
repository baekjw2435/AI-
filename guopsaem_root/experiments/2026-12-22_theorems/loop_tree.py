import sys; from loop_reach import *; import multiprocessing as mp
def tree(k, s, cap=400):
    W = grow.sub(k); m = ModelV3('\n'.join(W).encode(), len(W)); v, c, _ = m.position({'initial_syllable': s, 'history': []}); loop = {m.edges[g][1]: g for g in m.loops}; seen = {}
    word = lambda g: '·'.join(w for w in W if m.word_group(w) == g)
    def show(v, c, ind, val):
        c, st = m.normalize(v, c); nm = m.names[v]
        if st != -1: print(ind + f'[{nm} {"LW"[st]}: 막다른 곳 규칙]'); assert st == val; return
        if (v, c) in seen: print(ind + f'[{nm}: 앞에서 나온 국면 #{seen[v, c]}]'); return
        seen[v, c] = len(seen) + 1; tag = f'#{len(seen)} '
        if v in loop and c[loop[v]] and scc_even(m, c, v): print(ind + tag + f'[{nm} W: 고리 정리, 고리 단어 {word(loop[v])}]'); assert val == 1; return
        o = [g for g in m.available[v] if c[g]]; o.sort(key=lambda g: sum(1 for h in m.available[m.edges[g][1]] if c[h]))
        for g in o:
            d = bytearray(c); d[g] -= 1; t = m.edges[g][1]
            if val:
                r = solve(m, t, bytes(d), True, cap)
                if r[0] == 0: print(ind + tag + f'{nm} W: {word(g)} 를 낸다'); show(t, bytes(d), ind + '   ', 0); return
            else: print(ind + tag + f'{nm} L: 상대가 {word(g)}'); show(t, bytes(d), ind + '   ', 1)
    show(v, c, '', {'꾼': 0, '락': 1, '둑': 1}[s]); print('---')
def one(a):
    k, s = a; W = grow.sub(k); m = ModelV3('\n'.join(W).encode(), len(W)); v, c, _ = m.position({'initial_syllable': s, 'history': []}); return k, len(W), s, solve(m, v, c, True, 1500)
if __name__ == '__main__':
    if len(sys.argv) > 1: tree(32, '락'); tree(32, '꾼')
    else:
        with mp.Pool(3) as p:
            for r in p.imap(one, [(k, s) for k in (34, 36, 40, 44, 50, 60) for s in '락꾼']): print(*r, flush=True)

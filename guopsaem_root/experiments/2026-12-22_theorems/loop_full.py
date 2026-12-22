import sys; from loop_reach import *; import multiprocessing as mp
FULL = (R / 'site/words_2948.txt').read_text().split(); OLD = (R / 'words_2280.txt').read_text().split()
L = {599: grow.sub(88), 949: grow.sub(120), 2280: OLD, 2948: FULL}
def one(a):
    k, s = a; W = L[k]; m = ModelV3('\n'.join(W).encode(), len(W)); v, c, _ = m.position({'initial_syllable': s, 'history': []}); return k, s, solve(m, v, c, True, {599: 1500, 949: 1000, 2280: 350, 2948: 350}[k])
if __name__ == '__main__':
    J = [(k, s) for k in L for s in '락꾼둑']
    with mp.Pool(3) as p:
        for r in p.imap_unordered(one, J): print(*r, flush=True)

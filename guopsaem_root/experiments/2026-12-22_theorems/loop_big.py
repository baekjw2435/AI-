import sys; from loop_reach import *
import multiprocessing as mp
def one(a):
    k, s = a; W = grow.sub(k); m = ModelV3('\n'.join(W).encode(), len(W)); v, c, _ = m.position({'initial_syllable': s, 'history': []}); return k, s, solve(m, v, c, True, 9000)
if __name__ == '__main__':
    J = [(int(k), s) for k in sys.argv[1].split(',') for s in sys.argv[2].split(',')]
    with mp.Pool(3) as p:
        for r in p.imap_unordered(one, J): print(*r, flush=True)

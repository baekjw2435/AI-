"""Independent check (my reductions + one-door closure + loop rule, no code from the hand-proof job): 면 in the full list minus 39 words."""
import sys, time; from loop_reach import scc_even; from one_door import *
FULL = (R / 'site/words_2948.txt').read_text().split()
CUT = '면긍 면대칭 면벚 면억 면쟁 면절정쟁 면접시험 면착 면플란넬 면혜 면후란넬 첩섭 첩시꽂 첩운 첩혈쌍웅 눙에실겅 딩겅 딩겅딩겅 맹겅 뿔겅 청겅 칭겅 격쇄 견본쇄 견쇄 곽인쇄 륜전인쇄 맹인인쇄 억쇄 엿쇄 청쇄 또꼬냥꽝 또꼬망꽝 멩꽝 푼체꽝 학산꽝 균핵 객창 춤알못'.split()
def search(W, s, cap, hist=(), oneclose=True, secs=40):
    m = ModelV3('\n'.join(W).encode(), len(W)); loop = {m.edges[g][1]: g for g in m.loops}; memo = {}; n = [0]; t0 = time.time()
    def f(v, c):
        c, st = close(m, v, c) if oneclose else m.normalize(v, c)
        if st != -1: return st
        k = (v, c)
        if k in memo: return memo[k]
        n[0] += 1
        if n[0] > cap or time.time() - t0 > secs: raise TimeoutError
        if v in loop and c[loop[v]] and scc_even(m, c, v): memo[k] = 1; return 1
        o = [g for g in m.available[v] if c[g]]; o.sort(key=lambda g: (sum(1 for h in m.available[m.edges[g][1]] if c[h]))); r = 0
        kids = []
        for g in o:                                  # look one move ahead for an immediate answer first
            d = bytearray(c); d[g] -= 1; t = m.edges[g][1]; kids.append((g, t, bytes(d)))
        for g, t, d in kids:
            if close(m, t, d)[1] == 0: memo[k] = 1; return 1
        for g, t, d in kids:
            if not f(t, d): r = 1; break
        memo[k] = r; return r
    v, c, _ = m.position({'initial_syllable': s, 'history': list(hist)}); a = m.normalize(v, c)[0]; b = close(m, v, c)
    try: r = 'LW'[f(v, c)]
    except TimeoutError: r = '?'
    return dict(words=len(W), start=s, hist=list(hist), core=(sum(a), sum(b[0])), result=r, positions=n[0], secs=round(time.time() - t0, 1))
if __name__ == '__main__':
    import multiprocessing as mp, grow
    assert len(CUT) == 39 and set(CUT) <= set(FULL); W = [w for w in FULL if w not in set(CUT)]
    J = [(W, '면', 20000), (W, '꾼', 20000), ([w for w in FULL if w not in set(CUT) - {w2 for w2 in CUT if w2[0] == '면'}], '면', 20000)]
    J += [(grow.sub(k), '면', 5000) for k in (20, 24, 28)]; H = '/tmp/claude-0/s/277957607726/scratchpad/theory/hand/'
    J += [(open(H + 'L_2868.txt').read().split(), '면', 20000), ([w for w in grow.sub(28) if w not in ('객몽', '현몽')], '면', 5000)]
    print('L_2909 equals full minus the 39:', set(open(H + 'L_2909.txt').read().split()) == set(W))
    with mp.Pool(3) as p:
        for r in [p.apply_async(search, j) for j in J]: print(r.get(), flush=True)

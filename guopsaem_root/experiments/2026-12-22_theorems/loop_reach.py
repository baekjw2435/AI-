"""How often does the loop-parity theorem decide a position the attractor labels cannot?  Memo-less negamax with memo on small lists, with/without the rule; and its reach in full-list positions."""
import sys, json, time, random
sys.path.insert(0, '/tmp/claude-0/s/277957607726/scratchpad/growth'); sys.setrecursionlimit(10000)
import grow; from theorems import *
def scc_even(m, c, v):
    """True if every closed trail through v (v's own single-source loops ignored) is even: 2-colour the strongly connected part of v."""
    n = len(m.keys); adj = [[] for _ in range(n)]; radj = [[] for _ in range(n)]
    for g, k in enumerate(c):
        if k:
            src, t = m.edges[g]
            for s in src:
                if s == t == v and len(src) == 1: continue
                adj[s].append(t); radj[t].append(s)
    def reach(A):
        seen = {v}; q = [v]
        for x in q:
            for y in A[x]:
                if y not in seen: seen.add(y); q.append(y)
        return seen
    S = reach(adj) & reach(radj); col = {v: 0}; q = [v]
    for x in q:
        for y in adj[x] + radj[x]:
            if y in S:
                if y not in col: col[y] = 1 - col[x]; q.append(y)
                elif col[y] == col[x]: return False
    return True
def solve(m, v, counts, rule, cap):
    loop = {m.edges[g][1]: g for g in m.loops}; memo = {}; n = [0]
    def f(v, c):
        c, st = m.normalize(v, c)
        if st != -1: return st
        k = (v, c)
        if k in memo: return memo[k]
        n[0] += 1
        if n[0] > cap: raise TimeoutError
        if rule and v in loop and c[loop[v]] and scc_even(m, c, v): memo[k] = 1; return 1
        r = 0; o = [g for g in m.available[v] if c[g]]
        o.sort(key=lambda g: sum(1 for h in m.available[m.edges[g][1]] if c[h]))
        for g in o:
            d = bytearray(c); d[g] -= 1
            if not f(m.edges[g][1], bytes(d)): r = 1; break
        memo[k] = r; return r
    try: return f(v, counts), n[0]
    except TimeoutError: return '?', n[0]
if __name__ == '__main__':
    k = int(sys.argv[1]); W = grow.sub(k); m = ModelV3('\n'.join(W).encode(), len(W)); T = {(r['k'], r['s']): r['value'] for r in json.load(open('transfer.json'))}; a = b = 0; t = time.time()
    for s in grow.order[:16]:
        v, c, _ = m.position({'initial_syllable': s, 'history': []}); x = solve(m, v, c, False, 12000); y = solve(m, v, c, True, 12000)
        for z in (x, y): assert z[0] == '?' or 'LW'[z[0]] == T[k, s], (s, z)
        print(s, T[k, s], 'without', x, 'with', y, flush=True)
        if time.time() - t > 50: break

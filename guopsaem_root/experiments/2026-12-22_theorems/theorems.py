"""Turn a verified game-tree proof into general theorems ("guards").

Theorem = (vertex v, value, need, absent):
  in ANY position at v whose reduced counts satisfy count[g] >= lo for g in need and count[g] <= hi for g in absent,
  the player to move wins (W) / loses (L).
"Reduced counts" = after cancelling u->v against v->u and loops modulo 2 (both proven steps of verifier_v3); no other
trimming, so every option of the losing side is covered, also the suicidal ones that certificates leave out.
Why sound: the winner's words get a lower bound, every option the loser did not have gets an upper bound; induction on play.
"""
import json, gzip, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / 'verifier_v3'))
from verify_v3 import ModelV3, conv
sys.setrecursionlimit(20000)

class Extractor:
    def __init__(self, model):
        m = self.m = model
        self.rev = {}
        for a, b in m.pairs: self.rev[a] = b; self.rev[b] = a
        self.loopset = set(m.loops)
        self.out = [[(g, m.edges[g][1]) for g in m.available[v]] for v in range(len(m.keys))]
        self.store = {}                         # (v, value) -> list of guards
        self.hits = self.made = self.static_made = 0
    def reduced(self, counts):
        c = list(counts)
        for a, b in self.m.pairs:
            k = min(c[a], c[b]); c[a] -= k; c[b] -= k
        for l in self.m.loops: c[l] %= 2
        return c
    # --- static labels with the order in which they were found
    def labels(self, c):
        n = len(self.out); lab = [-1] * n; info = [None] * n; pend = range(n); order = 0
        succ = [[(g, t) for g, t in o if c[g]] for o in self.out]
        while True:
            rest = []; ch = False
            for s in pend:
                allw = True; lose = None; loop = shared = 0
                for g, t in succ[s]:
                    if t == s:
                        if g in self.loopset: loop = g + 1
                        else: shared = 1
                    elif lab[t] == 0: lose = g; break
                    elif lab[t] != 1: allw = False
                if lose is not None: lab[s] = 1; info[s] = [g for g, t in succ[s] if t != s and lab[t] == 0]; ch = True
                elif allw and not shared: lab[s] = 1 if loop else 0; info[s] = loop; ch = True
                else: rest.append(s)
            if not ch: return lab, info
            pend = rest
    def static_guard(self, v, c, L):
        lab, info = L; memo = {}
        def lose_part(t, skip):                 # every option of the loser at t is answered or absent
            G = {}
            for g, s in self.out[t]:
                if g == skip: continue
                if c[g] == 0: G[g] = (0, 0)
                else: self.merge(G, rec(s))
            return G
        def rec(s):
            if s in memo: return memo[s]
            if lab[s] == 0: G = lose_part(s, None)
            elif isinstance(info[s], int):      # W by its own loop
                l = info[s] - 1; G = lose_part(s, l); self.merge(G, {l: (1, 999)})
            else:
                G = None
                for g in info[s]:
                    H = dict(rec(self.m.edges[g][1])); self.merge(H, {g: (1, 999)})
                    if G is None or len(H) < len(G): G = H
            memo[s] = G; return G
        return rec(v)
    def merge(self, G, H):
        for g, (lo, hi) in H.items():
            a = G.get(g)
            G[g] = (lo, hi) if a is None else (max(a[0], lo), min(a[1], hi))
    def lift(self, H, g):                       # guard of the child after playing g -> condition before playing g
        G = {}
        r = self.rev.get(g)
        for k, (lo, hi) in H.items():
            if k == r and lo == 0: continue     # g available means its reverse is cancelled away
            G[k] = (lo + 1 if lo else 0, hi + 1 if hi < 999 else hi) if k == g else (lo, hi)
        return G
    def holds(self, G, c): return all(lo <= c[g] <= hi for g, (lo, hi) in G)
    def find(self, v, val, c):
        for G in self.store.get((v, val), ()):
            if all(lo <= c[g] <= hi for g, (lo, hi) in G): return G
        return None
    def add(self, v, val, G):
        G = tuple(sorted(G.items(), key=lambda kv: (kv[1][1] != 0, kv[0]))); self.store.setdefault((v, val), []).append(G); self.made += 1; return G
    def prove(self, v, c, val, node, moves):
        """moves(node, v, c) -> {group: child node}. Returns a guard that holds in c."""
        G = self.find(v, val, c)
        if G is not None: self.hits += 1; return G
        L = self.labels(c)
        if L[0][v] != -1:
            if L[0][v] != val: raise ValueError('value mismatch at static node')
            self.static_made += 1; return self.add(v, val, self.static_guard(v, c, L))
        mv = moves(node, v, c)
        if val:
            (g, ch), = mv.items(); t = self.m.edges[g][1]
            if not c[g]: raise ValueError('witness not available')
            c[g] -= 1; H = self.prove(t, c, 0, ch, moves); c[g] += 1
            G = self.lift(dict(H), g); lo, hi = G.get(g, (0, 999)); G[g] = (max(lo, 1), hi)
        else:
            G = {}
            for g, t in self.out[v]:
                if c[g] == 0: self.merge(G, {g: (0, 0)}); continue
                if g in mv:
                    c[g] -= 1; H = self.prove(t, c, 1, mv[g], moves); c[g] += 1
                    self.merge(G, self.lift(dict(H), g))
                else:                           # option the certificate leaves out because the reply wins at once
                    if L[0][t] != 1: raise ValueError('uncovered option')
                    c[g] -= 1; L2 = self.labels(c)
                    if L2[0][t] != 1: raise ValueError('reply not static')
                    H = self.find(t, 1, c) or self.add(t, 1, self.static_guard(t, c, L2)); c[g] += 1
                    self.merge(G, self.lift(dict(H), g))
        return self.add(v, val, G)

def load_cert(path):
    nodes = []
    with gzip.open(path, 'rt') as f:
        f.readline()
        for l in f:
            d = json.loads(l); nodes.append((d['r'] == 'W', dict(d['m'])))
    return nodes

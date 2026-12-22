"""Theorems behind the certified answers of the practice lists: how many conditions, and does the theorem of a small list still apply in the larger ones?"""
import json, sys
from theorems import *
P = Path(__file__).parent / 'practice'
def model(k):
    d = (P / f'words_k{k}.txt').read_bytes(); return ModelV3(d, len(d.split()))
MS = {k: model(k) for k in (16, 20, 24)}
def words_of(m, g): return [w for w in m.words if m.word_group[w] == g] if isinstance(m.word_group, dict) else [w for w in m.words if m.word_group(w) == g]
def extract(k, s):
    m = MS[k]; X = Extractor(m); nodes = load_cert(P / 'certificates' / f'{k}_{s}.v4.gz')
    v, c, _ = m.position({'initial_syllable': s, 'history': []}); red = X.reduced(c)
    G = X.prove(v, red, int(nodes[-1][0]), len(nodes) - 1, lambda n, v, c: nodes[n][1])
    assert X.holds(G, red); return m, X, G, nodes
def name(m, g): src, t = m.edges[g]; return ('/'.join(m.names[x] for x in src), m.names[t])
rows = {}
for k in (16, 20, 24):
    syl = sorted(f.name[3:-6] for f in (P / 'certificates').glob(f'{k}_*.v4.gz'))
    print(f'== {MS[k] and len(MS[k].words)} words'); 
    for s in syl:
        m, X, G, nodes = extract(k, s)
        need = [g for g, (lo, hi) in G if lo > 0]; absent = [g for g, (lo, hi) in G if lo == 0]
        # apply the same theorem to larger lists: compare signed net counts by (source, target) names
        ok = []
        for K in (20, 24):
            if K <= k: continue
            M = MS[K]; r = Extractor(M).reduced(M.position({'initial_syllable': s, 'history': []})[1])
            idx = {}
            for g in range(len(M.edges)): idx.setdefault(name(M, g), g)
            v = M.vertex_of(s); fail = [name(m, g) for g, (lo, hi) in G if not lo <= (r[idx[name(m, g)]] if name(m, g) in idx else 0) <= hi]
            # options the loser gains at vertices where the theorem lets him move are new groups: detect them too
            LV = {x for (vv, val), L in X.store.items() if val == 0 for x in [m.names[vv]]}
            newopt = [name(M, g) for g in range(len(M.edges)) if r[g] and any(m2 in LV for m2 in name(M, g)[0].split('/')) and name(M, g) not in {name(m, q) for q in range(len(m.edges))}]
            ok.append((len(M.words), len(fail), len(newopt)))
        print(s, 'W' if nodes[-1][0] else 'L', 'nodes', len(nodes), 'lemmas', X.made, 'need', len(need), 'absent', len(absent), 'larger lists (words, broken conditions, new loser options)', ok)
        rows[k, s] = (m, G, need)
for s in ('슨', '꾼', '틀', '면'):
    m, G, need = rows[16, s]
    print(s, '60단어: 필요한 단어 묶음', [words_of(m, g) for g in need])

"""Which single added syllable flips an answer of the 60-word list?  And does the flip survive in the 79- and 125-word lists?"""
from flips_syllables import *
def job3(a):
    k, s = a; K = grow.order[:k] + ([s] if s else []); W = lst(K); return k, s, len(W), values(W), sorted(set(W) - set(lst(grow.order[:k])))
if __name__ == '__main__':
    with Pool(3) as p: R3 = p.map(job3, [(k, s) for k in (16, 20, 24) for s in [None] + grow.order[k:120]], chunksize=4)
    json.dump(R3, open('one_syllable.json', 'w'), ensure_ascii=False)
    for k in (16, 20, 24):
        b = next(v for kk, s, n, v, w in R3 if kk == k and s is None); n0 = sum(1 for r in R3 if r[0] == k) - 1; print('==', len(lst(grow.order[:k])), 'words;', n0, 'syllables tried one at a time; flips:')
        for kk, s, n, v, w in R3:
            if kk == k and s and any(v[x] not in (b[x], '?') for x in SY): print('  +', s, {x: b[x] + '->' + v[x] for x in SY if v[x] not in (b[x], '?')}, 'added words', w)

"""Fair control: keep the 16 most-used syllables, add n syllables picked at random from ranks 17-88 (instead of the next ones by usage)."""
import sys, random, json; sys.path.insert(0, '/tmp/claude-0/s/277957607726/scratchpad/growth')
import grow; from flips import *
def lst(K): S = set(K); return sorted({w for s in S for w in grow.lines[s] if w[-1] in S and len(w) >= 2})
def job2(a):
    n, seed = a; K = grow.order[:16] + random.Random(f'add{n}-{seed}').sample(grow.order[16:88], n); W = lst(K); return n, len(W), values(W)
if __name__ == '__main__':
    base = values(lst(grow.order[:16])); print('60 words', ''.join(base[s] for s in SY))
    with Pool(3) as p: R2 = p.map(job2, [(n, i) for n in (4, 8, 12) for i in range(24)], chunksize=1)
    json.dump(R2, open('flips_syllables.json', 'w'), ensure_ascii=False)
    for n in (4, 8, 12):
        Q = [(w, v) for m, w, v in R2 if m == n]; un = sum(v[s] == '?' for w, v in Q for s in SY)
        per = {s: f"{sum(v[s]==base[s] for w,v in Q)}/{sum(v[s]!='?' for w,v in Q)}" for s in SY}
        print(f'+{n} syllables, {min(w for w,v in Q)}-{max(w for w,v in Q)} words: all solved answers unchanged in {sum(all(v[s] in (base[s],"?") for s in SY) for w,v in Q)}/{len(Q)} lists, unsolved {un}/{len(Q)*16}', per)

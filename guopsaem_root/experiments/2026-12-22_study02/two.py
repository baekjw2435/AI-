"""counterexample to 'if no set of doors flips the loop-free board, the loop holder wins'; also a search for the smallest one"""
from itertools import combinations; from facts2 import *
def win(L,s):
    L=tuple(L)
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(L))
    return f(s,0)
n='마가다바사'
E=[(2,3),(4,1),(2,3),(0,4),(0,1),(3,0),(4,2),(3,0),(1,3)]
def show(E):
    W=[n[a]+m+n[b] for (a,b),m in zip(E,'갸걔거게겨계고교구규그기')]; D=[w for w in W if w[-1]=='마']
    print(W,'고리 마마 포함해 마를 받은 사람:', '승' if win(W+['마마'],'마') else '패','| 고리 없이, 문을 지운 모든 경우:',[(d,'승' if win([w for w in W if w not in d],'마') else '패') for k in range(len(D)+1) for d in combinations(D,k)])
show(E)
import random; rng=random.Random(5); best=None
import time; t=time.time()
while time.time()-t<30:
    k=rng.randint(3,5); m=rng.randint(4,8 if best is None else len(best)-1); E=[(rng.randrange(k),rng.randrange(k)) for _ in range(m)]
    if (0,0) in E: continue
    W=[n[a]+x+n[b] for (a,b),x in zip(E,'갸걔거게겨계고교구규그기')]; D=[w for w in W if w[-1]=='마']
    if len(D)<2 or win(W+['마마'],'마'): continue
    if all(win([w for w in W if w not in d],'마') for q in range(len(D)+1) for d in combinations(D,q)): best=E; print(len(E)); show(E)
    if best and len(best)<=4: break

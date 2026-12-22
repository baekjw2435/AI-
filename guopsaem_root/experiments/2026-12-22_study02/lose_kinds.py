"""When does the holder of an unused exclusive loop lose?  Small random graphs, exact values. Collect losing cases and test candidate sufficient conditions for a win with two or more doors.
 position: X held, one loop, k>=2 doors. Quantities on the loop-free board G:
  g : value of X in G;  h : value for P in G when P himself may not enter X (O may hand X to P; then play goes on in the FULL game rule set?)"""
import random, sys, time; from functools import lru_cache; from collections import Counter
def study(seed,secs,nv=(4,7),ne=(6,13)):
    rng=random.Random(seed); t=time.time(); C=Counter(); ex={}
    while time.time()-t<secs:
        n=rng.randint(*nv); X=0; E=[(rng.randrange(n),rng.randrange(n)) for _ in range(rng.randint(*ne))]; E=[e for e in E if e!=(0,0)]
        doors=[i for i,e in enumerate(E) if e[1]==0]
        if len(doors)<2: continue
        N=len(E); LB=1<<N
        @lru_cache(None)
        def f(v,u): # full game, loop available iff bit N clear
            if v==0 and not u&LB and not f(0,u|LB): return True
            return any(not u>>i&1 and a==v and not f(b,u|1<<i) for i,(a,b) in enumerate(E))
        W=f(0,0); g=f(0,LB)
        # number of P's winning first words in G ; minimal number of doors
        D=0
        for i in doors: D|=1<<i
        gm=f(0,LB|D)                                  # no doors, no loop
        crit=sum(1 for i in doors if f(0,LB|1<<i)!=g) # single doors whose removal flips G
        srcs=len({E[i][0] for i in doors})
        @lru_cache(None)
        def r(v,u,p): # loop-free board, P may not enter X
            return any(not u>>i&1 and a==v and not (p and b==0) and not r(b,u|1<<i,1-p) for i,(a,b) in enumerate(E))
        h=r(0,LB,1)
        key=(len(doors) if len(doors)<4 else 4,'g' if g else '-','gm' if gm else '-','h' if h else '-','crit%d'%min(crit,3))
        C[key,W]+=1
        if not W and key not in ex: ex[key]=E
    return C,ex
if __name__=='__main__':
    C,ex=study(int(sys.argv[1]),40); keys=sorted({k for k,_ in C},key=str)
    print('doors, G win, G without doors win, win without own re-entry, critical doors | holder wins / loses')
    for k in keys: print(k,C[k,True],C[k,False],ex.get(k,'') if C[k,False] and C[k,False]<40 else '')

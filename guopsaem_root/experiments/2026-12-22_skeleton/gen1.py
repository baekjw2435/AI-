"""Theorem 1, any number of doors, 두음 included: if the holder of X (exclusive unused loop) loses, then without the loop he wins, and he loses there if he may not hand X over himself."""
import random, sys, time; from functools import lru_cache
from two_door_conv import conv
def run(seed,secs):
    rng=random.Random(seed); t=time.time(); n=lose=bad=conv_used=many=0
    while time.time()-t<secs:
        sy=rng.sample('가나다마바락낙름늠려여',rng.randint(3,6)); X=rng.choice(sy)
        E=[(rng.choice(sy),rng.choice(sy)) for _ in range(rng.randint(5,13))]
        E=[e for e in E if not (e[1]==X and e[0] in (X,conv(X)))]        # no other self-returning word at X
        ell=(rng.choice([X,conv(X)]),X)
        if any(s!=X and ell[0] in (s,conv(s)) for s in sy): continue      # exclusive
        G=E+[ell]; N=len(G)
        @lru_cache(None)
        def f(h,u): return any(not u>>i&1 and G[i][0] in (h,conv(h)) and not f(G[i][1],u|1<<i) for i in range(N))
        @lru_cache(None)
        def r(h,u,p):  # G without the loop; p=1: P to move, P may not play into X
            return any(not u>>i&1 and G[i][0] in (h,conv(h)) and not (p and G[i][1]==X) and not r(G[i][1],u|1<<i,1-p) for i in range(N))
        L=1<<N-1; n+=1; full=f(X,0); conv_used+=any(conv(b)!=b and any(q[0]==conv(b) for q in E) for a,b in E); many+=sum(e[1]==X for e in E)>1
        if not full: lose+=1; bad+= not (f(X,L) and not r(X,L,1))
    print('cases',n,'with 두음',conv_used,'two or more doors',many,'holder loses',lose,'VIOLATIONS',bad)
run(int(sys.argv[1]),40)

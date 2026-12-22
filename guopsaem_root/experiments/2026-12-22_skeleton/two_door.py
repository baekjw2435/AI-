"""Raw check, straight from the rules (no reductions), of the exact two-door lemma and its controls."""
import random, sys, time
from functools import lru_cache
def conv(s):
    o=ord(s)-0xAC00; i,r=divmod(o,588); v=r//28
    if i==5 and v in(2,6,7,12,17,20): return chr(0xAC00+11*588+r)
    if i==5 and v in(0,1,8,11,13,18): return chr(0xAC00+2*588+r)
    if i==2 and v in(6,12,17,20): return chr(0xAC00+11*588+r)
    return s
def val(E,h):
    n=len(E); P={}
    @lru_cache(None)
    def f(h,u): return any(not u>>i&1 and E[i][0] in (h,conv(h)) and not f(E[i][1],u|1<<i) for i in range(n))
    return f(h,0)
def main(seed,secs):
    rng=random.Random(seed); t=time.time(); n=bad=lost=0; two=[0,0]; loopstat=[[0,0],[0,0]]; ex=None
    while time.time()-t<secs:
        sy=rng.sample('가나다마바락낙름늠려여',rng.randint(4,7)); X=rng.choice(sy)
        E=[(rng.choice(sy),rng.choice(sy)) for _ in range(rng.randint(5,12))]
        L=[e for e in E if e==(X,X)]; base=[e for e in E if not(e[1]==X)]      # drop every word into X, then add one loop and one or two doors
        base=[e for e in base]
        if conv(X)!=X: continue                                                  # a loop playable only from X: no other received syllable may use it
        if any(conv(s)==X and s!=X for s in sy): continue
        us=[s for s in sy if s!=X]; e=(rng.choice(us),X); G=base+[e]
        full=val(G+[(X,X)],X); gp=val(G,X); gm=val(base,X)
        pred= not (gp and not gm); n+=1; bad+=pred!=full; lost+=not full
        e2=(rng.choice(us),X); f2=val(G+[e2,(X,X)],X); p2=not(val(G+[e2],X) and not val(base,X)); two[0]+=1; two[1]+=p2!=f2
    print('cases',n,'WRONG',bad,'receiver loses in',lost,'| control with one more door: cases',two[0],'formula wrong',two[1])
main(int(sys.argv[1]),40)

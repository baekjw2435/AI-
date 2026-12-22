"""SKELETON THEOREM, raw rules with 두음.
 L(R): syllables X with a fixed loop word l_X still unused, playable at no other receivable syllable.
 sk(x,R): X in L(R) -> win by decree.  Otherwise win iff some legal word leads to y not in L(R) with sk(y,R-w)=loss.
 (*) at (X,R), X in L(R): sk(X,R-l_X)=loss, or some other legal word leads to y not in L(R) with sk(y,R-w)=loss.
 Claim: if (*) holds at every reachable position whose syllable has a live loop, sk is the true value of every reachable position.
 Economical claim: enough to check positions met when the sk-winner plays ONE chosen sk-winning word and the sk-loser plays everything."""
import random, sys, time; from functools import lru_cache; from facts2 import conv
def run(seed,secs):
    rng=random.Random(seed); t=time.time(); boards=full=diff=eco=ecobad=need=real=0; pos=star_fail=0
    while time.time()-t<secs:
        sy=rng.sample('가나다마바락낙름늠려여',rng.randint(4,8)); E=[(rng.choice(sy),rng.choice(sy)) for _ in range(rng.randint(8,15))]
        for x in rng.sample(sy,rng.randint(1,3)): E.append((x,x))
        N=len(E); start=rng.choice(sy); can=lambda i,s:E[i][0] in (s,conv(s)); ell={}
        for i,(a,b) in enumerate(E):
            if can(i,b) and not any(s!=b and can(i,s) for s in sy) and b not in ell: ell[b]=i
        live=lambda x,u: x in ell and not u>>ell[x]&1
        @lru_cache(None)
        def f(s,u): return any(not u>>i&1 and can(i,s) and not f(E[i][1],u|1<<i) for i in range(N))
        @lru_cache(None)
        def skmove(s,u):   # a word that wins according to the skeleton, or None ; for a live X this is exactly (*)
            for i in range(N):
                if not u>>i&1 and can(i,s):
                    y=E[i][1]; v=u|1<<i
                    if not live(y,v) and skmove(y,v) is None: return i
            return None
        sk=lambda s,u: live(s,u) or skmove(s,u) is not None
        boards+=1
        seen={(start,0)}; q=[(start,0)]; ok=True
        for s,u in q:
            if live(s,u) and skmove(s,u) is None: ok=False; star_fail+=1
            for i in range(N):
                if not u>>i&1 and can(i,s):
                    k=(E[i][1],u|1<<i)
                    if k not in seen: seen.add(k); q.append(k)
        pos+=len(q); real+=any(live(s,u) for s,u in q)
        if ok: full+=1; diff+=any(sk(s,u)!=f(s,u) for s,u in q)
        S={(start,0)}; q=[(start,0)]; good=True
        for s,u in q:
            if sk(s,u):
                i=skmove(s,u)
                if i is None: good=False; break
                nx=[i]
            else: nx=[i for i in range(N) if not u>>i&1 and can(i,s)]
            for i in nx:
                k=(E[i][1],u|1<<i)
                if k not in S: S.add(k); q.append(k)
        if good: eco+=1; ecobad+=sk(start,0)!=f(start,0)
        else: need+=1
    print('boards',boards,'positions',pos,'| (*) everywhere',full,'skeleton differs from truth in',diff,'| economical check passed',eco,'wrong',ecobad,'| failed',need)
run(int(sys.argv[1]),40)

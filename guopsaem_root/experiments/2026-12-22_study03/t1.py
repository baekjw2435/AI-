"""soundness + strength on small random boards (exact values by exhaustive search)"""
import random, sys, time; from functools import lru_cache; from cert import *
rng=random.Random(int(sys.argv[1])); t=time.time(); n=L=pr=wrong=0; fl=0
while time.time()-t<45:
    sy=rng.sample('가나다마바락낙름늠려여',rng.randint(4,8)); W=sorted({rng.choice(sy)+rng.choice('갸거겨')+rng.choice(sy) for _ in range(rng.randint(6,16))}|{x+x for x in rng.sample(sy,rng.randint(0,3))}); s0=rng.choice(sy)
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(W))
    v=f(s0,0); n+=1
    if v and rng.random()<.8: continue
    nm,R,F=cert(W,s0,5,1); L+=not v
    if R is not None: assert check(W,s0,R,F); pr+=1; wrong+=v; fl+=bool(F)
print('판',n,'지는 자리',L,'예약 증명 성공',pr,'틀림',wrong,'고리 뒤집기 사용',fl)

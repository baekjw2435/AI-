import random, sys, time; from functools import lru_cache; from c2 import *
rng=random.Random(int(sys.argv[1])); t=time.time(); n=L=pr=wrong=fl=0
while time.time()-t<40:
    sy=rng.sample('가나다마바락낙름늠려여',rng.randint(4,8)); W=sorted({rng.choice(sy)+rng.choice('갸거겨')+rng.choice(sy) for _ in range(rng.randint(6,17))}|{x+x for x in rng.sample(sy,rng.randint(0,4))}); s0=rng.choice(sy)
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(W))
    v=f(s0,0); n+=1
    if v and rng.random()<.8: continue
    L+=not v; p=plan(W,s0)
    if p: g,_=replay(W,s0,p[0],p[1]); assert not g,(W,s0,p,g); pr+=1; wrong+=v; fl+=bool(p[1])
print('판',n,'지는 자리',L,'예약 증명 성공',pr,'틀림',wrong,'고리를 마지막에 씀',fl)

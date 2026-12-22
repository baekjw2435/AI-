import random, time, sys, os; from functools import lru_cache; from bx import *
rng=random.Random(int(sys.argv[1])); t=time.time(); n=q=bad=cb=chk=0
while time.time()-t<float(os.environ.get("TT","40")):
    sy=rng.sample('가나다마바락낙름늠려여',rng.randint(3,7)); W=sorted({rng.choice(sy)+rng.choice('갸거겨고')+rng.choice(sy) for _ in range(rng.randint(5,15))}|{x+x for x in rng.sample(sy,rng.randint(0,3))}); s0=rng.choice(sy); b=B(W,[s0]); W=[w for w in W if w in b.gi]
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(W))
    # random legal-ish histories (any subset used is fine for the query)
    Q=[]
    for _ in range(12):
        k=rng.randint(0,min(5,len(W))); h=rng.sample(W,k); Q.append(h)
    for lem in (1,0):
        o=b.run(Q,s0,5,1,3000,lem); n+=1
        mm=globals().get("mm",0)+sum(int(l.split("mism ")[1].split()[0]) for l in o[-1:] if "mism" in l)
        for h,l in zip(Q,o):
            y=h[-1][-1] if h else s0; u=sum(1<<W.index(w) for w in h); q+=1; r='LW'[f(y,u)]; bad+=l[0]!=r
            box=[tuple(map(int,z.split(','))) for z in l.split(' :')[1].split()] if ' :' in l else []
            for _ in range(20):       # every position inside the box must have the same value
                m=rng.randrange(1<<len(W)); c=[0]*len(b.g)
                for i,w in enumerate(W): c[b.gi[w]]+=not m>>i&1
                # push into the box
                m2=m
                for g,lb,ub in box:
                    ws=[w for w in b.g[g][1]]; free=[w for w in ws if not m2>>W.index(w)&1]; used=[w for w in ws if w not in free]
                    while len(free)<lb: w=used.pop(); free.append(w); m2&=~(1<<W.index(w))
                    while len(free)>ub: w=free.pop(); m2|=1<<W.index(w)
                chk+=1; cb+=('LW'[f(y,m2)]!=r)
print("어긋남",globals().get("mm",0),"판",n,'질문',q,'틀림',bad,'상자 확인',chk,'상자 틀림',cb)

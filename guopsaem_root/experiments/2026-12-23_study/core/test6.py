"""무작위 작은 판: core 의 답·상자·증명서를 끝까지 다 해 본 답과 비교. TT=초 python3 test6.py 씨앗 exe"""
import random, time, sys, os, subprocess; from functools import lru_cache; from bx import *; import cert6
sd=int(sys.argv[1]); exe=sys.argv[2]; rng=random.Random(sd); t=time.time(); n=q=bad=cb=chk=un=mm=0; import collections; st=collections.Counter(); p=f'/tmp/claude-0/s/277957607726/scratchpad/indep/r6_core/tc{os.getpid()}.txt'
while time.time()-t<float(os.environ.get("TT","40")):
    sy=rng.sample('가나다마바락낙름늠려여',rng.randint(2,7)); W=sorted({rng.choice(sy)+rng.choice('갸거겨고')+rng.choice(sy) for _ in range(rng.randint(5,15))}|{x+k+x for x in rng.sample(sy,rng.randint(0,min(3,len(sy)))) for k in rng.sample(['','가','나','다','라'],rng.randint(1,4))}); W=W if len(W)<=17 else rng.sample(W,17); s0=rng.choice(sy); b=B(W,[s0]); W=[w for w in W if w in b.gi]
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(W))
    Q=[]
    for _ in range(12): Q.append(rng.sample(W,rng.randint(0,min(5,len(W)))))
    for lem in (2,1,0):
        inp=b.head+'-20 NOISE %d\n'%rng.choice([0,3])+''.join(b.q(h,s0) for h in Q); env=dict(os.environ,CHK=str(n%2)) if n%2 else os.environ
        o=subprocess.run([exe,'5','1','3000',str(lem)],input=inp,capture_output=True,text=True,env=env).stdout.strip().split('\n'); n+=1; assert len(o)==len(Q)
        mm+=int(o[-1].split("mism ")[1].split()[0]); LOG=[]
        for h,l in zip(Q,o):
            y=h[-1][-1] if h else s0; u=sum(1<<W.index(w) for w in h); q+=1; r='LW'[f(y,u)]; bad+=l[0]!=r and l[0]!='?'; un+=l[0]=='?'
            if l[0]=='?': continue
            LOG.append((int(l.split(' id ')[1].split()[0]),y,h,int(l[0]=='W')))
            box=[tuple(map(int,z.split(','))) for z in l.split(' :')[1].split()] if ' :' in l else []
            for _ in range(20):
                m2=rng.randrange(1<<len(W))
                for g,lb,ub in box:
                    ws=b.g[g][1]; free=[w for w in ws if not m2>>W.index(w)&1]; used=[w for w in ws if w not in free]
                    while len(free)<lb: w=used.pop(); free.append(w); m2&=~(1<<W.index(w))
                    while len(free)>ub: w=free.pop(); m2|=1<<W.index(w)
                chk+=1; cb+=('LW'[f(y,m2)]!=r)
        if n%4==0:
            o=subprocess.run([exe,'5','1','3000',str(lem)],input=inp+f"-3 {p} {len(LOG)} {' '.join(str(x[0]) for x in LOG)}\n",capture_output=True,text=True,env=env).stdout
            k,s=cert6.check(W,[ws for _,ws in b.g],b.S,p,None,None,None,conv,LOG); st.update(s); st['증명서']+=1
print('어긋남',mm,'판',n,'질문',q,'틀림',bad,'모름',un,'상자 확인',chk,'상자 틀림',cb,dict(st)); os.path.exists(p) and os.remove(p)

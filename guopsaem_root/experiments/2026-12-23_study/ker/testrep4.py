import random, time, sys, os; from functools import lru_cache; from pos import *; import cert
from bx import B
rng=random.Random(int(sys.argv[1])); t=time.time(); n=q=bad=unk=nc=0
while time.time()-t<float(sys.argv[2]):
    sy=rng.sample('가나다마바락낙름늠려여',rng.randint(6,9)); W=sorted({rng.choice(sy)+rng.choice('갸거겨고')+rng.choice(sy) for _ in range(rng.randint(14,19))}|{x+x for x in rng.sample(sy,rng.randint(0,3))}); s0=rng.choice(sy); b=B(W,[s0])
    while len(b.gi)<len(W): W=[w for w in W if w in b.gi]; b=B(W,[s0])
    if not W: continue
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(W))
    L=Live(W,start=s0,secs=1,xa='1 5 1 1',tt=1,exe='./rep4'); L.b=b if False else L.b; LOG=[]; SEQ=[]; n+=1; _w=L.p.stdin.write
    class PX:
        def write(s,x): SEQ.append(x); return _w(x)
        def flush(s): L0.flush()
        def close(s): L0.close()
    L0=L.p.stdin; L.p.stdin=PX()
    for h in rng.sample(L.b.S,min(3,len(L.b.S))): L.p.stdin.write(f"-4 1 {L.b.ix[h]} 1 1 1 5\n"); break
    for _ in range(3):
        k=rng.randint(0,min(4,len(W))); used=rng.sample(W,k); y=rng.choice(L.b.S); bud=rng.choice([0,0,1,3])
        hs=rng.sample(W,min(len(W),rng.randint(1,3))); repq(L,used,y,1,[(w,rng.randint(0,1)) for w in hs],rng.choice([1,3,3000]),rng.choice([0,1,5]),rng.choice([0,1,5])); l=L.lics; q+=1; nc+=int(l.split('sur ')[1].split()[0])
        r=l[0]; u=sum(1<<W.index(w) for w in used)
        if r=='?': unk+=1; continue
        if r!='LW'[f(y,u)]: bad+=1; print(repr(SEQ),'|','틀림',W,used,y,r)
        a=L.ask2(used,y)
        if a!=r: print('불일치',a,r); break
        LOG.append((L.id(),y,used,int(r=='W')))
    if LOG:
        p=f'./ct{os.getpid()}.txt'; L.dumpall(p,[x[0] for x in LOG]); cert.check(W,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG); os.remove(p)
    L.p.stdin.close(); L.p.wait()
print('판',n,'질문',q,'틀림',bad,'모름',unk,'닫힌 주장',nc)

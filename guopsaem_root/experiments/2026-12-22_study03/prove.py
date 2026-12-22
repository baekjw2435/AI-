"""proof search whose leaves are reservation plans.  A = side to be beaten."""
import sys, time; from c2 import *; from dead2 import reduce; from multiprocessing import Pool
from subs import sub
D=None; T0=time.time()
def pl(s,U): return [w for w in D if w[0] in (s,conv(s)) and w not in U]
def ev(a):
    s,U,K,secs,ban=a; W=[w for w in D if w not in U]; v,W,_=reduce(W,s)
    if v=='L': return 0,None,frozenset()
    if v=='W': return 99,None,None
    for k in range(K+1):
        p=plan(W,s,k,secs,1,ban)
        if p=='time': return 50+k,None,None
        if p:
            try: g=frozenset(replay(W,s,p[0],p[1],4000)[0])
            except AssertionError: return 40,None,None
            return k,p,g
    return 30+K,None,None
class Pr:
    def __init__(s,procs,secs,limit): s.pool=Pool(procs); s.secs=secs; s.m={}; s.end=time.time()+limit; s.n=0; s.best={}; s.failB={}
    def evs(s,J):
        need=[j for j in J if j not in s.m]
        if need:
            s.n+=len(need)
            for j,r in zip(need,s.pool.imap(ev,need)): s.m[j]=r
        return [s.m[j] for j in J]
    def A(s,x,U,d,K):
        """is the mover at x beaten?"""
        ban=frozenset()
        for _ in range(3):
            if time.time()>s.end: raise TimeoutError
            k,p,g=s.evs([(x,U,K,s.secs,ban)])[0]
            if k>=30: return False
            if k==0: s.best[x,U]=(p,()); return True
            if d==0: return False
            bad=None
            for y,V in sorted(g,key=lambda t:len(t[1])):
                if not s.B(y,U|V,d-1,K): bad=y; break
            if bad is None: s.best[x,U]=(p,tuple((y,U|V) for y,V in g)); return True
            ban=ban|{bad}
        return False
    def B(s,y,U,d,K):
        if (y,U) in s.best: return True
        if s.failB.get((y,U,K),-1)>=d: return False
        if time.time()>s.end: raise TimeoutError
        W=[w for w in D if w not in U]; v,_,_=reduce(W,y)
        if v=='W': s.best[y,U]='정리'; return True
        if v=='L': s.failB[y,U,K]=99; return False
        R=pl(y,U); E=s.evs([(r[-1],U|{r},K,s.secs,frozenset()) for r in R])
        for r,e in sorted(zip(R,E),key=lambda t:t[1][0]):
            if e[0]>=30: break
            if s.A(r[-1],U|{r},d,K): s.best[y,U]=r; return True
        s.failB[y,U,K]=d; return False
if __name__=='__main__':
    k0,K,dm,secs,limit=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); D=sub(k0); P=Pr(3,secs,limit); print(k0,len(D),'단어')
    try:
        for d in range(dm+1):
            r=P.A('면',frozenset(),d,K); print('깊이',d,'결과',r,'계획 계산',P.n,'%.0fs'%(time.time()-T0),flush=True)
            if r: print('증명 자리',len(P.best)); break
    except TimeoutError: print('시간 끝','계획 계산',P.n,'B 실패',len(P.failB),'성공',len(P.best))
    P.pool.terminate()

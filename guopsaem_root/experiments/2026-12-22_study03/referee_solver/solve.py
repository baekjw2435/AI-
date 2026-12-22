# own solver: raw rules, words grouped only by (set of receivable syllables able to play it, last letter); negamax DFS with memo.
from base import *
import time
sys.setrecursionlimit(100000)
class TO(Exception): pass
class Solver:
    def __init__(s,L,start,used=()):
        L=[w for w in L if w not in used]
        by=index(L); R=[start]; seen={start}
        for x in R:
            for w in moves(by,x):
                if w[-1] not in seen: seen.add(w[-1]); R.append(w[-1])
        s.R=R; s.ix={x:i for i,x in enumerate(R)}; G={}; s.words=[]
        for w in L:
            src=tuple(i for i,x in enumerate(R) if can(w,x))
            if src: G.setdefault((src,s.ix[w[-1]]),[]).append(w)
        s.g=list(G); s.gw=[G[k] for k in s.g]; s.c0=tuple(len(x) for x in s.gw)
        s.out=[[i for i,(src,t) in enumerate(s.g) if x in src] for x in range(len(R))]
        s.to=[t for _,t in s.g]; s.memo={}; s.n=0; s.nw=sum(s.c0); s.hist={}
    def canon(s,x,c):
        # keep only reachable part
        seen={x}; st=[x]; keep=set()
        out,to=s.out,s.to
        while st:
            y=st.pop()
            for i in out[y]:
                if c[i]:
                    keep.add(i); t=to[i]
                    if t not in seen: seen.add(t); st.append(t)
        return tuple([v if i in keep else 0 for i,v in enumerate(c)])
    def win(s,x,c):
        c=s.canon(x,c); k=(x,c); r=s.memo.get(k)
        if r is not None: return r
        s.n+=1
        if s.n&1023==0 and time.time()>s.dl: raise TO
        out,to=s.out,s.to; cand=[]
        for i in out[x]:
            if c[i]:
                t=to[i]; mob=0; lose=True
                for j in out[t]:
                    m=c[j]-(j==i)
                    if m>0: mob+=1
                if mob==0: s.memo[k]=True; return True
                cand.append((mob,-s.hist.get((x,i),0),i,t))
        cand.sort()
        for mob,_,i,t in cand:
            d=c[:i]+(c[i]-1,)+c[i+1:]
            if not s.win(t,d):
                s.memo[k]=True; s.hist[(x,i)]=s.hist.get((x,i),0)+1; return True
        s.memo[k]=False; return False
    def run(s,secs=50):
        s.dl=time.time()+secs
        try: return s.win(0,s.c0)
        except TO: return None
if __name__=='__main__':
    L51=open('list51.txt').read().split()
    for nm,L in (('51',L51),('163',S163)):
        t=time.time(); S=Solver(L,'면'); r=S.run(25); print(nm,'단어',S.nw,'묶음',len(S.g),'면 받은 사람 승?',r,'자리',S.n,'%.1fs'%(time.time()-t),flush=True)

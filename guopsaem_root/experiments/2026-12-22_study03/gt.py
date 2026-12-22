"""goal-tree proof search.  B-node = B must win after receiving s.  A reply r is good if a reservation plan answers everything except some goals; the goals are B-nodes again.
A finished tree is a proof that A loses (every plan is replayed by raw rules, every leaf is a finished plan or a reduction rule)."""
import sys, time, json, pickle; A=sys.argv; mode=A[1]; limit=float(A[2]); K=int(A[3]); SEC=float(A[4]); START=A[5].split(',') if len(A)>5 else []; sys.argv=['x']
import goals as G; from goals import *; from multiprocessing import Pool
if mode!='0':
    from subs import sub; G.D=D=sub(int(mode)); G.M=M=ModelV3('\n'.join(D).encode(),len(D))
SYL=sorted({w[-1] for w in D}|{'면'}); grp={}
for w in D: grp.setdefault((tuple(s for s in SYL if w[0] in (s,conv(s))),w[-1]),[]).append(w)
tw={w:L for L in grp.values() for w in L}
def canon(U):
    c={}
    for w in U: c.setdefault(tw[w][0],[]).append(w)
    return frozenset(x for f,L in c.items() for x in tw[f][:len(L)])
def anode(a):
    s,U,r,ban,first,k0=a; V0=U|{r} if r else U; s1=r[-1] if r else s; W=[w for w in D if w not in V0]; v,W,_=reduce(W,s1)
    if v=='L': return a,'done',None,[]
    if v=='W': return a,'no',None,[]
    ban=set(ban); k=k0; Kx=k0+(K if k0 else K+(5 if first else 0))
    while k<=Kx:
        p=plan(W,s1,k,SEC*(3 if first else 1),1,tuple(ban))
        if p=='time' or p is None: k+=1; continue
        try: g=replay(W,s1,p[0],p[1],5000)[0]
        except AssertionError: k+=1; continue
        g={(y,canon(V0|V)) for y,V in g}; bad=set()
        for y,V in sorted(g,key=lambda t:(t[0],len(t[1]))):
            if y in bad: continue
            if pred(y,V)[0] in('패','확정L'): bad.add(y)
        if bad: ban|=bad; continue
        return a,'plan',(p,sorted(ban)),sorted(g,key=lambda t:(t[0],sorted(t[1])))
    return a,'more',Kx,sorted(ban)
def gen(a):
    y,U=a; q,go=pred(y,U)
    if q=='확정W': return a,'W',[]
    if q in('패','확정L'): return a,'L',[]
    return a,'?',go
INF=10**6
class Node:
    __slots__=('st','rep','pn')
    def __init__(s): s.st='new'; s.rep={}; s.pn=1   # rep: reply -> [status, plan, goals, ban]
N={}; path=set()
def pn(x):
    n=N[x]
    if n.st=='W': return 0
    if n.st=='L': return INF
    if n.st=='new': return 1
    b=INF
    for r,(st,p,g,ban,kt) in n.rep.items():
        if st=='done': return 0
        if st=='wait': b=min(b,max(2,n.rep[r][4]+1))
        if st=='plan': b=min(b,min(INF,sum(N[y].pn for y in g)))
    return b
def refresh():
    ch=True
    while ch:
        ch=False
        for x in N:
            v=pn(x)
            if v!=N[x].pn: N[x].pn=v; ch=True
def pick(x,seen):
    n=N[x]
    if n.st=='new': return [('gen',x)]
    if x in seen: return []
    seen=seen|{x}; wait=[r for r,q in n.rep.items() if q[0]=='wait']
    if wait:
        lo=min(n.rep[r][4] for r in wait); w0=[r for r in wait if n.rep[r][4]==lo]; pl=[sum(N[y].pn for y in q[2]) for q in n.rep.values() if q[0]=='plan']
        if lo==0 or not pl or lo+1<=min(pl): return [('ev',x,r) for r in w0]
    best=min((sum(N[y].pn for y in q[2]),r) for r,q in n.rep.items() if q[0]=='plan')[1]; out=[]
    for y in sorted(n.rep[best][2],key=lambda y:N[y].pn):
        if N[y].pn: out+=pick(y,seen)
        if len(out)>=6: break
    return out
def main():
    t0=time.time(); root=('면',canon(frozenset(START))) if not START else (START[-1][-1],canon(frozenset(START))); N[root]=Node(); ex=0; last=0
    Amode=not START or len(START)%2==0
    if Amode: N[root].st='open'; N[root].rep={None:['wait',None,[],frozenset(),0]}
    first=True
    with Pool(3) as pool:
        while time.time()-t0<limit:
            refresh()
            if N[root].pn==0 or N[root].pn>=INF: break
            T=pick(root,frozenset())
            if not T: print('막힘'); break
            gs=[t[1] for t in T if t[0]=='gen'][:6]; ev=[(t[1],t[2]) for t in T if t[0]=='ev'][:6]
            for a,v,go in pool.imap_unordered(gen,gs):
                n=N[a]; n.st={'W':'W','L':'L'}.get(v,'open')
                if v=='?': n.rep={r:['wait',None,[],frozenset(),0] for r in go}
            for a,st,p,g in pool.imap_unordered(anode,[(x[0],x[1],r,tuple(sorted(N[x].rep[r][3])),first,N[x].rep[r][4]) for x,r in ev]):
                x=(a[0],a[1]); q=N[x].rep[a[2]]; ex+=1
                if st=='more': q[4]=p+1; q[3]=frozenset(g); q[0]='wait' if p<18 else 'no'; q[2]=[]; continue
                q[0]=st; q[1]=p; q[2]=g
                for y in g: N.setdefault(y,Node())
                if p: q[3]=frozenset(p[1])
            first=False; refresh()
            for x,n in N.items():            # a goal turned out hopeless: ask for another plan without that syllable
                if n.st=='open':
                    for r,q in n.rep.items():
                        if q[0]=='plan':
                            bad={y[0] for y in q[2] if N[y].pn>=INF}
                            if bad: q[3]=frozenset(q[3]|bad); q[0]='wait'; q[2]=[]
            if time.time()-last>10 or N[root].pn==0: last=time.time(); print('%.0fs'%(time.time()-t0),'남은 목표',N[root].pn,'자리',len(N),'계획',ex,flush=True)
    refresh(); print('끝' ,'증명됨' if N[root].pn==0 else ('이 방법으로 안 됨' if N[root].pn>=INF else '미완'),'남은 목표',N[root].pn,'자리',len(N),'계획',ex,'%.0fs'%(time.time()-t0)); pickle.dump((root,{k:(n.st,n.rep,n.pn) for k,n in N.items()}),open(f'gt_{mode}_{len(START)}.pkl','wb'))
if __name__=='__main__': main()

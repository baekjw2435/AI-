# exhaustive test of the two-worlds claim on random small dictionaries (all masks, all syllables)
import random,sys,time
import numpy as np
from collections import Counter
def gen(rng):
    m=rng.randint(3,6)              # non-k syllables 1..m ; k=0
    z=rng.randint(1,m)
    conv={}
    for s in range(1,m+1):
        if rng.random()<.35:
            t=rng.randint(1,m)
            if t!=s: conv[s]=t      # s may also play words starting with t (one-way)
    W=[(0,0),(0,z)]
    nk=rng.randint(1,4)
    allowz=rng.random()<.15         # z may itself own a K word (edge case outside the real dictionary)
    while nk:
        a=rng.randint(1,m)
        if not allowz and (a==z or conv.get(z)==a): 
            if all(b==z or conv.get(z)==b for b in range(1,m+1)): break
            continue
        W.append((a,0)); nk-=1
    n=rng.randint(9,13)
    while len(W)<n: W.append((rng.randint(1,m),rng.randint(1,m)))
    return m,z,conv,W
PC={}
def layers(n):
    if n not in PC:
        a=np.arange(1<<n,dtype=np.int64); c=np.zeros(1<<n,np.int64)
        for i in range(n): c+=(a>>i)&1
        PC[n]=[np.nonzero(c==j)[0] for j in range(n+1)]
    return PC[n]
def table(m,conv,W,alive):
    """val[y][mask]=1 iff W; only words in 'alive' exist; other bits are ignored"""
    n=len(W); V=np.zeros((m+1,1<<n),bool)
    out=[[i for i in alive if W[i][0]==y or conv.get(y)==W[i][0]] for y in range(m+1)]
    for L in layers(n)[1:]:
        for y in range(m+1):
            r=np.zeros(len(L),bool)
            for i in out[y]:
                h=(L>>i)&1>0
                r|= h & ~V[W[i][1]][L&~(1<<i)]
            V[y][L]=r
    return V
# NOTE: bits of non-alive words stay in the mask but never matter; layers by full popcount are still a valid order
def run(seed,tmax):
    rng=random.Random(seed); t0=time.time(); C=Counter(); bad=Counter(); nd=0; ex={}
    while time.time()-t0<tmax:
        m,z,conv,W=gen(rng); n=len(W); nd+=1
        allw=list(range(n)); K=[i for i in allw if W[i][1]==0 and i!=0]
        pl=lambda y,i: W[i][0]==y or conv.get(y)==W[i][0]
        V=table(m,conv,W,allw)
        D1=[i for i in allw if i not in K]
        V1=table(m,conv,W,D1)
        M=np.arange(1<<n); kk=(M&1)>0; kz=(M&2)>0
        p1=kk&~kz; p2=~kk&~kz; p0=kk&kz
        for y in range(1,m+1):
            bad['phase1']+=int((V[y][p1]!=V1[y][p1]).sum()); C['phase1 states']+=int(p1.sum())
        v2=np.zeros(1<<n,bool); v2naive=np.zeros(1<<n,bool); v2noconv=np.zeros(1<<n,bool); v2allK=np.zeros(1<<n,bool)
        kbits=sum(1<<i for i in K)
        for r in range(1<<len(K)):
            R=[K[j] for j in range(len(K)) if r>>j&1]; rb=sum(1<<i for i in R)
            SK={y for y in range(1,m+1) if any(pl(y,i) for i in R)}
            D2=[i for i in D1 if W[i][1] not in SK]
            V2=table(m,conv,W,D2)
            sel=p2&((M&kbits)==rb)
            for y in range(1,m+1):
                want=np.ones(int(sel.sum()),bool) if y in SK else V2[y][sel]
                bad['phase2']+=int((V[y][sel]!=want).sum()); C['phase2 states']+=int(sel.sum())
            s0=p0&((M&kbits)==rb)
            v2naive[s0]=V2[z][s0]; v2[s0]= True if z in SK else V2[z][s0]
            # wrong variants as negative controls
            SKn={W[i][0] for i in R}
            v2noconv[s0]= True if z in SKn else table(m,conv,W,[i for i in D1 if W[i][1] not in SKn])[z][s0]
            SKa={y for y in range(1,m+1) if any(pl(y,i) for i in K)}
            v2allK[s0]= True if z in SKa else table(m,conv,W,[i for i in D1 if W[i][1] not in SKa])[z][s0]
            C['z in SK']+= z in SK; C['conv reaches K']+= SK!=SKn
            C['K syll partly used']+= any(sum(pl(y,i) for i in R)<sum(pl(y,i) for i in K) and y in SK for y in range(1,m+1))
            C['K word used up, syll normal again']+= SK!=SKa
            C['K syll without way in']+= any(all(W[i][1]!=y for i in D1) for y in SK)
        a=V[0][p0]; nv1=~V1[z][p0]
        bad['formula (corrected)']+=int((a!=(nv1|v2[p0])).sum()); C['formula states']+=int(p0.sum())
        bad['CONTROL naive v2 when z owns K word']+=int((a!=(nv1|v2naive[p0])).sum())
        bad['CONTROL conv ignored']+=int((a!=(nv1|v2noconv[p0])).sum())
        bad['CONTROL used K words not released']+=int((a!=(nv1|v2allK[p0])).sum())
        bad['CONTROL v1 only']+=int((a!=nv1).sum()); bad['CONTROL v2 only']+=int((a!=v2[p0]).sum())
        C['꽝=W']+=int(a.sum()); C['꽝=L']+=int((~a).sum())
        C['v1=L']+=int(nv1.sum()); C['v2=W']+=int(v2[p0].sum())
        C['v1L v2L']+=int((nv1&~v2[p0]).sum()); C['v1W v2W']+=int((~nv1&v2[p0]).sum()); C['v1L v2W']+=int((nv1&v2[p0]).sum())
    print('dicts',nd); 
    for a,b in C.items(): print('  count',a,b)
    for a,b in bad.items(): print('  mismatch',a,b)
run(int(sys.argv[1]),float(sys.argv[2]))

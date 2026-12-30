"""troot.py 이름 바탕 : 뿌리마다 증명수, 나눈 수, 가장 작은 증명(각 이김에서 가장 싼 수만)에 남은 갈래"""
import sys,os; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); P=dict(zip(d['pvk'].tolist(),d['pvv'].tolist())); H=dict(zip(d['hfk'].tolist(),d['hfv'].tolist())); TX=dict(zip(range(n0,n0+len(d['xtr'])),d['xtr'].tolist()))
K=lambda x:[int(z) for z in KN[KS[x]:KS[x]+KL[x]]]; W=lambda x:e.g[path(x)[-1]][0] if len(path(x)) else ''
sys.setrecursionlimit(10000); mem={}; from math import log1p,exp
def two(x):      # (짐 값, 이김 값)
    if V[x]>=0: return (0.0,0.0)
    if x in mem: return mem[x]
    if x not in spl: r=(0.5+log1p(exp(P[x])),0.5+log1p(exp(-P[x]))) if x in P else ((2.5,1.5) if R[x] else (1.5,2.5))
    else:
        q=[two(z) for z in K(x) if V[z]<0]; r=(sum(b for a,b in q),min(a for a,b in q)) if q else (0,0)
    mem[x]=r; return r
pn=lambda x:min(two(x))
def cnt(x,s):
    if x in s or x not in spl: return
    s.add(x)
    for z in K(x): cnt(z,s)
def show(x,d_,b,g):
    if V[x]>=0: return
    p=path(x); q=[z for z in K(x) if V[z]<0] if x in spl else []
    if x not in spl: print('  '*d_+e.S[Y[x]],'LW'[g],' '.join(e.g[a][0] for a in p[b:])[-120:],'값',[round(v,1) for v in two(x)],[round(v,1) for v in H.get(x,[])],'시간',round(TX.get(x,0),3)); return
    if g: q and show(min(q,key=lambda z:two(z)[0]),d_,b,0)
    else:
        for z in sorted(q,key=lambda z:-two(z)[1]): show(z,d_,b,1)
rs=sorted((x for x in spl if x<n0 and V[x]<0),key=pn)
for x in rs:
    s=set(); cnt(x,s); p=[e.g[g][0] for g in path(x)]; a,b=two(x); print(e.S[Y[x]],'주장','LW'[R[x]],'짐',round(a,1),'이김',round(b,1),'뒤집힐 쪽' if (b<=a)!=bool(R[x]) else '','나눈 수',len(s),' '.join(p[-6:]))
rs=[x for x in rs if (two(x)[1]<=two(x)[0])==bool(R[x]) and e.S[Y[x]] in os.environ.get('G',''.join(e.S))]
for x in rs[:int(os.environ.get('N','2'))]: a,b=two(x); print('##',e.S[Y[x]],'보이려는 답','LW'[b<=a]); show(x,1,len(path(x)),int(b<=a))

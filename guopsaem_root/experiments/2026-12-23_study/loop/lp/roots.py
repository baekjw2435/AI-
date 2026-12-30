"""roots.py 이름 바탕 : 나눠 푸는 뿌리마다 나무 크기, 안 풀린 첫 갈래, 가장 깊은 곳을 보인다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); par=d['xpar']; pg=d['xpg']
K=lambda x:[int(z) for z in KN[KS[x]:KS[x]+KL[x]]]
W=lambda x:e.g[path(x)[-1]][0] if len(path(x)) else ''
rs=[x for x in spl if x<n0 and V[x]<0]; st={}
def size(x):
    s=[x]; n=u=0; ts=collections.Counter()
    while s:
        y=s.pop(); n+=1
        if V[y]>=0: continue
        if y in spl: s+=K(y)
        else: u+=1; ts[round(float(TR[y]),1)]+=1
    return n,u,dict(ts)
o_=lambda z:'LW'[R[z]]
rows=[]
for x in rs:
    q=[z for z in K(x) if V[z]<0]; rows.append((size(x),x,q))
rows.sort(key=lambda r:r[0][1]); print('뿌리',len(rs))
for (n,u,t),x,q in rows:
    p=[e.g[g][0] for g in path(x)]; print(e.S[Y[x]],o_(x),f'나무 {n} 잎 {u}',t,'|',' '.join(p[-5:]),'| 안 풀린 갈래',len(q),'/',KL[x],' '.join(W(z)+'('+str(size(z)[1])+')' for z in q[:7]))

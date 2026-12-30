"""haz1.py 저장본이름 바탕 : 산 자리마다 값(모음 방식별)과 나눈 수를 뽑아 lp/이름.hz.npz 로 둔다. 푼 자리의 답도"""
import sys,resource; import numpy as np; sys.path[:0]=['.','lp','cross']; sys.setrecursionlimit(20000); import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); P=dict(zip(d['pvk'].tolist(),map(tuple,d['pvv'].tolist())))
K=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); det={}
def st(x):
    if V[x]>=0: return int(V[x])
    if x in det: return det[x]
    det[x]=-1; r=-1
    if x in spl: q=[st(z) for z in K(x)]; r=1 if 0 in q else 0 if all(v==1 for v in q) else -1
    det[x]=r; return r
for x in spl: st(x)
val=V.copy(); 
for x,r in det.items(): val[x]=r
lv=[int(x) for x in np.nonzero(L)[0] if x>=n0 and val[x]<0 and (x in spl or x in P)]; sz={}
def size(x):
    if x in sz: return sz[x]
    sz[x]=1+sum(size(z) for z in K(x) if z in spl and val[z]<0); return sz[x]
C=[]
for p in (1,1.5,2,3,20):
    T={}
    def two(x):
        if x in T: return T[x]
        if x not in spl: r=P.get(x,(3.1,1.4) if R[x] else (1.4,3.1))
        else: q=[two(z) for z in K(x) if val[z]<0]; b=[t[1] for t in q]; m=max(b) if b else 0; r=(m*sum((t/m)**p for t in b)**(1/p) if m>0 else 0,min((t[0] for t in q),default=0))
        T[x]=r; return r
    C.append([two(x) for x in lv])
sx=np.array(sorted(spl)); ks=KS[lv]; np.savez(f'lp/{A}.hz.npz',lv=lv,C=np.array(C,np.float32),size=[size(x) if x in spl else 0 for x in lv],R=R[lv],val=val,sx=sx,KS=KS,KL=KL,KN=KN); print(A,'산 자리',len(lv),'나눈 것',len(spl),'메모리MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024)

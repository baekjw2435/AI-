"""infl.py 이름 바탕 저장본 : 갈래를 나눈 뒤 값이 얼마나 부푸는지. 처음 값(나누기 전) 대 지금 값(아래에서 올라온 값), 나눈 수마다. 모음 방식 p(1=합, 큰수=가장 큰 것) 비교"""
import sys,math; import numpy as np; sys.path[:0]=['.','lp','cross']; sys.setrecursionlimit(20000)
import hl; A,BN,SN=sys.argv[1:4]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(SN,allow_pickle=True)
spl=set(d['sx'].tolist()); P=dict(zip(d['pvk'].tolist(),map(tuple,d['pvv'].tolist()))); hk=d['hfk']; hv=d['hfv']
ZE=np.load(f'lp/{A}.ze.npy').tolist(); ZT=np.load(f'lp/{A}.zt.npy').tolist()
def eff_(r_,a,w,o_,y_):
    a=math.log1p(min(a,1e3)); f1=.6*max(0,min(w,30)-6); f2=.6*max(0,min(o_,30)-6); w=min(w,6.); o_=min(o_,6.); q=[]
    for c in ZE[2*r_:2*r_+2]: z=c[0]+c[1]*a+c[2]*w+c[3]*o_+c[4+y_]; q.append(min(12.,math.log1p(math.exp(-z)) if z>-30 else 12.))
    q[0]+=f1; q[1]+=f2; return (q[1],q[0]) if r_ else (q[0],q[1])
def cost_(r_,a,w,o_,y_):
    p,q=eff_(r_,a,w,o_,y_); c=ZT[r_]; z=c[0]+c[1]*math.log1p(min(a,1e3))+c[2]*min(w,6)+c[3]*max(0,min(w,30)-6)+c[4]*min(o_,6)+c[5]*max(0,min(o_,30)-6)+c[6+y_]; z=max(-12.,min(12.,z)); t=math.log1p(math.exp(-z)); f=math.log1p(math.exp(z))
    return (p+f,q+t) if r_ else (p+t,q+f)
K=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); det={}
def st(x):
    if V[x]>=0: return int(V[x])
    if x in det: return det[x]
    r=-1
    if x in spl: q=[st(z) for z in K(x)]; r=1 if 0 in q else 0 if all(v==1 for v in q) else -1
    det[x]=r; return r
pos=np.searchsorted; so=np.argsort(hk); hk=hk[so]; hv=hv[so]
def h0(x):
    i=np.searchsorted(hk,x); return hv[i] if i<len(hk) and hk[i]==x else None
S=[x for x in spl if x>=n0 and L[x]]; print('산 나눈 자리',len(S),'정해진 것',sum(st(x)>=0 for x in S))
sz={}
def size(x):
    if x in sz: return sz[x]
    sz[x]=1+sum(size(z) for z in K(x) if z in spl and st(z)<0); return sz[x]
def back(p):
    T={}
    def two(x):
        if x in T: return T[x]
        if x not in spl: r=P.get(x,(3.1,1.4) if R[x] else (1.4,3.1))
        else:
            q=[two(z) for z in K(x) if st(z)<0]; b=[t[1] for t in q]; m=max(b); r=(m*sum((t/m)**p for t in b)**(1/p) if m>0 else 0,min(t[0] for t in q))
        T[x]=r; return r
    return two
rows=[]; base=[]
for x in S:
    if st(x)>=0: continue
    f=h0(x)
    if f is None: continue
    c=cost_(int(R[x]),float(f[0]),float(f[1]),float(f[2]),int(Y[x])); base.append((x,c))
print('재는 자리',len(base)); B=[1,2,4,10,30,100,300,1000,3000,1e9]
for p in (1,1.5,2,3,20):
    two=back(p)
    for g,nm in ((0,'짐을'),(1,'이김을')):      # 자리의 싼 쪽이 g 인 것만
        a=np.array([(size(x),c[g],two(x)[g],R[x]) for x,c in base if two(x)[g]<=two(x)[1-g]])
        if len(a)<10: continue
        print(f'p={p}',nm,' '.join(f'[{int(lo)}~:{((a[:,0]>=lo)&(a[:,0]<hi)).sum()} {a[(a[:,0]>=lo)&(a[:,0]<hi),1].mean():.1f}→{a[(a[:,0]>=lo)&(a[:,0]<hi),2].mean():.1f}]' for lo,hi in zip(B,B[1:]) if ((a[:,0]>=lo)&(a[:,0]<hi)).sum()>4))

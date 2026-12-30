import numpy as np,glob,math
d=np.load('lp/snB.hs.npz',allow_pickle=True); hk=d['hfk']; hv=d['hfv']; o=np.argsort(hk); hk=hk[o]; hv=hv[o]; ZT=np.load('lp/gr1.zt.npy'); n0=len(d['tr'])-len(d['xy']); Y=d['xy']; R=d['xr']
res={}
for f in glob.glob('lp/longask_*.npy'):
    for r in np.load(f):
        v=[t for t in r[2::2] if t>=0]; 
        if v: res[int(r[0])]=(int(r[1]),int(v[0]))
        else: res.setdefault(int(r[0]),(int(r[1]),-1))
for f in glob.glob('lp/loc_*.npy'):
    for r in np.load(f):
        if r[2]>=0: res[int(r[0])]=(int(r[1]),int(r[2]))
        else: res.setdefault(int(r[0]),(int(r[1]),-1))
rows=[]
for x,(g,v) in res.items():
    i=np.searchsorted(hk,x)
    if i>=len(hk) or hk[i]!=x or x<n0: continue
    a,w,q,_=hv[i]; r=int(R[x-n0]); c=ZT[r]; z=c[0]+c[1]*math.log1p(min(a,1e3))+c[2]*min(w,6)+c[3]*max(0,min(w,30)-6)+c[4]*min(q,6)+c[5]*max(0,min(q,30)-6)+c[6+int(Y[x-n0])]; p=1/(1+math.exp(-z)); p=p if g==r else 1-p; rows.append((g==r,p,v,g,a,w,q))
a=np.array(rows,float); print('갈래',len(a),'풀린 것',(a[:,2]>=0).sum())
k=a[a[:,2]>=0]; ok=k[:,2]==k[:,3]; print('풀린 것: 예측 평균',k[:,1].mean().round(3),'실제',ok.mean().round(3))
for lo,hi in ((0,.5),(.5,.7),(.7,.85),(.85,.95),(.95,1.01)):
    m=(k[:,1]>=lo)&(k[:,1]<hi); q=(a[:,1]>=lo)&(a[:,1]<hi); print(f'예측 {lo}~{hi}: 풀린 {m.sum()} 맞음 {ok[m].sum()} | 전체 {q.sum()}')
print('바라는 답이 원래 주장과 같은 갈래',int(a[:,0].sum()),'/',len(a)); 
for t in (1,0):
    m=k[:,0]==t; print('주장과 같은 쪽' if t else '주장과 반대쪽','풀린',m.sum(),'맞음',ok[m].sum(),'예측',k[m,1].mean().round(3) if m.sum() else '')

"""eff.py 이름 : 갈래를 잰 값으로 다음 물음(0.06초)에 풀릴 확률과, 못 풀고 나눈 뒤 드는 나눔 수를 본다"""
import sys; import numpy as np
from scipy.optimize import minimize
A=sys.argv[1]; d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); base=len(d['tr'])-len(d['xy']); k=d['hfk']; v=d['hfv']; m=k>=base; k=k[m]; v=v[m]
tr=d['xtr'][k-base]; s=dict(zip(d['xs'].tolist(),d['vs'].tolist())); un=np.array([int(x) not in s for x in k]); r=d['xr'][k-base]; spl=set(d['sx'].tolist()); sp=np.array([int(x) in spl for x in k])
c=np.loadtxt(f'lp/{A}.cal',ndmin=2)[-12000:]      # 풀린 것: 주장, 증명수, 바라는 거리, 반대 거리, 잰 시간, 맞음, 글자, 쓴 시간
print('못 푼 갈래',len(k),'그중 0.06초도 실패',int((un&(tr>=0.059)).sum()),'풀린 기록',len(c),'쓴 시간별',{t:int((np.round(c[:,7],3)==t).sum()) for t in np.unique(np.round(c[:,7],3))[:12]})
q=c[(c[:,7]<0.03)&(c[:,4]<0.03)]; f=un&(tr>=0.059)&(v[:,3]<0.03); X=np.concatenate([q[:,1:4],v[f,:3]]); y=np.r_[np.ones(len(q)),np.zeros(int(f.sum()))]; print('0.012초로 잰 것: 다음에 풀림',len(q),'실패',int(f.sum()))
F=np.stack([np.ones(len(X)),np.log1p(np.minimum(X[:,0],1e3)),np.minimum(X[:,1],12),np.minimum(X[:,2],12),np.minimum(X[:,1:3].min(1),12)],1); t=y*2-1
for nm,cc in (('증명수',[0,1]),('두 거리',[0,2,3]),('셋',[0,1,2,3]),('가까운 쪽 거리',[0,1,4])):
    g=lambda b:np.logaddexp(0,-t*(F[:,cc]@b)).mean()+1e-3*(b[1:]**2).sum(); b=minimize(g,np.zeros(len(cc))).x; print(nm,np.round(b,2),'손실',round(g(b),3),'기준',round(-(y.mean()*np.log(y.mean())+(1-y.mean())*np.log(1-y.mean())),3))
for lo,hi in ((0,0.3),(0.3,0.7),(0.7,1.5),(1.5,3),(3,6),(6,1e9)):
    z=(X[:,0]>=lo)&(X[:,0]<hi); print(f'증명수 {lo}~{hi}:',int(z.sum()),'풀림',round(float(y[z].mean()),2) if z.any() else '-','| 거리 0~1, 1~2, 2~3, 3~5, 5~:',' '.join(f'{y[z&(X[:,1]>=a)&(X[:,1]<b)].mean():.2f}({int((z&(X[:,1]>=a)&(X[:,1]<b)).sum())})' if (z&(X[:,1]>=a)&(X[:,1]<b)).any() else '-' for a,b in ((0,1.01),(1.01,2.01),(2.01,3.01),(3.01,5.01),(5.01,99))))

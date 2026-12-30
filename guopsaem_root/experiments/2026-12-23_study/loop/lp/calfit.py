"""calfit.py 이름 [더할 이름..] : 갈래마다 잰 값과 실제 답(이름.cal)으로 이길 것 같은 정도의 식(공통 4개 + 받은 글자마다 치우침)을 맞춰 이름.zc 에 쓴다"""
import sys,os; import numpy as np
from scipy.optimize import minimize
A=sys.argv[1]; D=[]
for a in sys.argv[1:]:
    f=f'lp/{a}.cal'
    if os.path.exists(f): D.append(np.loadtxt(f,ndmin=2)[-(20000 if a==A else 6000):])
d=np.concatenate(D); o=[]
for w in (0,1):
    q=d[d[:,0]==w]
    if len(q)<500: sys.exit('자료가 적음')
    t=(q[:,5]==1)*2-1.0; F=np.stack([np.ones(len(q)),np.log1p(np.minimum(q[:,1],1e3)),q[:,2],np.minimum(q[:,3],10)],1); y=q[:,6].astype(int); n=len(q)
    def f(b,s=slice(None)):
        z=(F[s]*b[:4]).sum(1)+b[4+y[s]]; p=-t[s]/(1+np.exp(np.clip(t[s]*z,-50,50)))/len(z); g=np.zeros_like(b); g[:4]=F[s].T@p; np.add.at(g,4+y[s],p); g[1:4]+=6e-4*b[1:4]; g[4:]+=4e-3*b[4:]
        return np.logaddexp(0,-t[s]*z).mean()+3e-4*(b[1:4]**2).sum()+2e-3*(b[4:]**2).sum(),g
    r=np.random.default_rng(1).random(n)<0.8; b=minimize(f,np.zeros(260),args=(np.nonzero(r)[0],),jac=True,method='L-BFGS-B').x; z=(F[~r]*b[:4]).sum(1)+b[4+y[~r]]; print('이김' if w else '짐',n,np.round(b[:4],2),'시험 손실',round(float(np.logaddexp(0,-t[~r]*z).mean()),3),'맞힘',round(float(((z>0)==(t[~r]>0)).mean()),3))
    o.append(minimize(f,b,args=(slice(None),),jac=True,method='L-BFGS-B').x)
np.save(f'lp/{A}.zc.tmp.npy',np.stack(o)); os.replace(f'lp/{A}.zc.tmp.npy',f'lp/{A}.zc.npy')

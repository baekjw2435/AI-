"""calfit.py 이름 [더할 이름..] : 갈래마다 잰 값과 그다음 물음의 결과(이름.cal)로 "다음 물음에 바라는 답으로 풀릴 확률"의 식을 맞춰 이름.ze 에 쓴다.
줄: 주장 안쪽증명수 바라는거리 반대거리 잰시간 결과(1 맞음, 0 반대, -1 못 풂) 글자 쓴시간. 식은 주장마다 둘(주장대로 풀림, 반대로 풀림), 공통 4개와 글자마다 치우침"""
import sys,os; import numpy as np
from scipy.optimize import minimize
A=sys.argv[1]; D=[]
for a in sys.argv[1:]:
    f=f'lp/{a}.cal'
    if os.path.exists(f): D.append(np.loadtxt(f,ndmin=2)[-(40000 if a==A else 10000):])
d=np.concatenate(D); d=d[(d[:,4]<0.03)&((d[:,5]<0)|(d[:,7]<0.03))]; o=[]
for w in (0,1):
    q=d[d[:,0]==w]
    if len(q)<500: sys.exit('자료가 적음')
    F=np.stack([np.ones(len(q)),np.log1p(np.minimum(q[:,1],1e3)),np.minimum(q[:,2],6),np.minimum(q[:,3],6)],1); y=q[:,6].astype(int); n=len(q); r=np.random.default_rng(1).random(n)<0.8
    for goal in (1,0):
        t=(q[:,5]==goal)*2-1.0
        def f(b,s):
            z=(F[s]*b[:4]).sum(1)+b[4+y[s]]; p=-t[s]/(1+np.exp(np.clip(t[s]*z,-50,50)))/len(z); g=np.zeros_like(b); g[:4]=F[s].T@p; np.add.at(g,4+y[s],p); g[1:4]+=6e-4*b[1:4]; g[4:]+=2e-3*b[4:]
            return np.logaddexp(0,-t[s]*z).mean()+3e-4*(b[1:4]**2).sum()+1e-3*(b[4:]**2).sum(),g
        b=minimize(f,np.zeros(260),args=(np.nonzero(r)[0],),jac=True,method='L-BFGS-B').x; z=(F[~r]*b[:4]).sum(1)+b[4+y[~r]]; m=(t>0).mean(); print('주장','이김' if w else '짐','주장대로' if goal else '반대로',n,f'풀린 비율 {m:.2f}',np.round(b[:4],2),'시험 손실',round(float(np.logaddexp(0,-t[~r]*z).mean()),3),'기준',round(float(-(m*np.log(m)+(1-m)*np.log(1-m))),3))
        o.append(minimize(f,b,args=(slice(None),),jac=True,method='L-BFGS-B').x)
np.save(f'lp/{A}.ze.tmp.npy',np.stack(o)); os.replace(f'lp/{A}.ze.tmp.npy',f'lp/{A}.ze.npy')      # 차례: 짐주장-맞음, 짐주장-반대, 이김주장-맞음, 이김주장-반대

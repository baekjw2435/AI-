"""calib.py 이름 : 갈래마다 잰 값(안쪽 증명수, 바라는 답까지 거리, 반대 답까지 거리)과 실제로 풀린 답을 견준다"""
import sys; import numpy as np
from scipy.optimize import minimize
d=np.loadtxt(f'lp/{sys.argv[1]}.cal'); print('풀린 갈래',len(d))
B=((0,1.5),(1.5,3),(3,5),(5,8),(8,99))
for w in (0,1):
    q=d[d[:,0]==w]; ok=q[:,5]==1; print('바라는 답','이김' if w else '짐','풀린 것',len(q),'바란 대로',round(float(ok.mean()),3))
    F=np.stack([np.ones(len(q)),np.log1p(q[:,1]),q[:,2],q[:,3]],1); t=ok*2-1.0
    for nm,c in (('안쪽 증명수',[0,1]),('바라는 답 거리',[0,2]),('반대 답 거리',[0,3]),('두 거리',[0,2,3]),('셋 다',[0,1,2,3])):
        f=lambda b:np.logaddexp(0,-t*(F[:,c]@b)).mean()+1e-3*(b[1:]**2).sum(); b=minimize(f,np.zeros(len(c))).x; print('  ',nm,np.round(b,2),'손실',round(f(b),3),'맞힘',round(float(((F[:,c]@b>0)==ok).mean()),3))
    for lo,hi in B:
        g=(q[:,2]>=lo)&(q[:,2]<hi); print(f'   바라는 {lo}~{hi} | 반대 0~1.5, ~3, ~5, ~8, 8~ :',' '.join(f"{int((g&(q[:,3]>=a)&(q[:,3]<b)).sum())}:{ok[g&(q[:,3]>=a)&(q[:,3]<b)].mean():.2f}" if (g&(q[:,3]>=a)&(q[:,3]<b)).sum() else '-' for a,b in B))

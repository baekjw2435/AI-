"""haz2.py 앞 뒤 : 앞 시점에 살아 있던 자리가 뒤 시점까지 들인 나눔 수마다 바라는 답으로 풀린 비율. 어떤 값이 그 비율을 잘 맞히는지"""
import sys; import numpy as np; sys.setrecursionlimit(20000)
a=np.load(f'lp/{sys.argv[1]}.hz.npz'); b=np.load(f'lp/{sys.argv[2]}.hz.npz'); lv=a['lv']; C=a['C']; sz=a['size']; R=a['R']; vb=b['val']; KS,KL,KN=b['KS'],b['KL'],b['KN']; new=set(np.setdiff1d(b['sx'],a['sx']).tolist()); spl=set(b['sx'].tolist()); print('두 시점 사이 나눔',len(new))
ef={}
def eff(x):
    if x in ef: return ef[x]
    ef[x]=0; ef[x]=(x in new)+sum(eff(z) for z in KN[KS[x]:KS[x]+KL[x]].tolist() if z in spl); return ef[x]
E=np.array([eff(int(x)) for x in lv]); g=(C[0][:,1]<C[0][:,0]).astype(int); s=vb[lv]; ok=(s==g); bad=(s>=0)&(s!=g); print('들인 자리',(E>0).sum(),'바라는 답',(ok&(E>0)).sum(),'반대',(bad&(E>0)).sum())
SB=[0,1,3,10,30,100,1000,1e9]; c=np.array([C[k][np.arange(len(lv)),g] for k in range(5)]); CB=[0,3,4,5,6,8,11,15,20,30,1e9]
for r in (0,1):
    print('\n받는 쪽 차례','보이려는 답이 이김(수 고르기)' if r else '보이려는 답이 짐(모두 막기)'); m=(E>0)&(g==r)
    for lo,hi in zip(SB,SB[1:]):
        q=m&(sz>=lo)&(sz<hi); 
        if q.sum()<5: continue
        out=[]
        for x,y in zip(CB,CB[1:]):
            w=q&(c[0]>=x)&(c[0]<y)
            if w.sum()>=5: out.append(f'{x:.0f}~:{w.sum()}개 푼 {ok[w].sum()} 들임 {E[w].sum()} 율 {ok[w].sum()/E[w].sum():.3f}')
        print(f'  나눈 수 {int(lo)}~',' | '.join(out))
# 율 = exp(-(k*값+상수)) 로 볼 때의 푸아송 우도: 모음 방식 비교
from scipy.optimize import minimize
for r in (0,1):
    m=(E>0)&(g==r); 
    for nm,F in [(f'p={p}',[c[k]]) for k,p in enumerate((1,1.5,2,3,20))]+[('나눈 수만',[np.log1p(sz)])]+[(f'p={p}+나눈 수',[c[k],np.log1p(sz)]) for k,p in enumerate((1,1.5,2,3,20))]+[('log 값 p=1',[np.log(c[0]+.1)]),('log 값 p=1+나눈 수',[np.log(c[0]+.1),np.log1p(sz)])]:
        X=np.stack([np.ones(m.sum())]+[f[m] for f in F],1); y=ok[m]*1.; n=E[m]*1.
        def L(w): z=np.clip(X@w,-30,5); mu=n*np.exp(z); return (mu-y*z).sum()
        w=minimize(L,np.zeros(X.shape[1]),method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-4,fatol=1e-3)).x; print('수 고르기' if r else '모두 막기',nm,'손실',round(L(w)/m.sum(),4),'계수',w.round(3))

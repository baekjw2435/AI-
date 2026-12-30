import numpy as np
from scipy.optimize import minimize
d=np.loadtxt('lp/gr1.cal',ndmin=2)[-120000:]; ZE=np.load('lp/gr1.ze.npy')
h=d[(d[:,5]>=0)&((d[:,4]>=0.03)|(d[:,7]>=0.05))]; print('나눠서 풀린 갈래',len(h),'주장짐',int((h[:,0]==0).sum()),'맞음',h[h[:,0]==0][:,5].mean().round(3),'주장이김',int((h[:,0]==1).sum()),'맞음',h[h[:,0]==1][:,5].mean().round(3))
def auc(s,y):
    o=np.argsort(s,kind='stable'); r=np.empty(len(s)); r[o]=np.arange(1,len(s)+1); n1=y.sum(); n0=len(y)-n1; return (r[y==1].sum()-n1*(n1+1)/2)/(n1*n0)
for c in (0,1):
    q=h[h[:,0]==c]; y=q[:,5]; a=np.log1p(np.minimum(q[:,1],1e3)); w=q[:,2]; o=q[:,3]; let=q[:,6].astype(int)
    now=ZE[2*c][0]+ZE[2*c][1]*a+ZE[2*c][2]*np.minimum(w,6)+ZE[2*c][3]*np.minimum(o,6)+ZE[2*c][4:][let]-0.6*np.clip(np.minimum(w,30)-6,0,None)
    F=np.stack([np.ones(len(q)),a,np.minimum(w,6),np.clip(np.minimum(w,30)-6,0,None),np.minimum(o,6),np.clip(np.minimum(o,30)-6,0,None)],1); n=len(q); tr=np.arange(n)<0.8*n; t=y*2-1
    def f(b,s=tr):
        z=F[s]@b[:6]+b[6:][let[s]]; p=-t[s]/(1+np.exp(np.clip(t[s]*z,-50,50)))/s.sum(); g=np.concatenate([F[s].T@p,np.bincount(let[s],weights=p,minlength=256)]); g[1:6]+=6e-4*b[1:6]; g[6:]+=2e-3*b[6:]; return np.logaddexp(0,-t[s]*z).mean()+3e-4*(b[1:6]**2).sum()+1e-3*(b[6:]**2).sum(),g
    b=minimize(f,np.zeros(262),jac=True,method='L-BFGS-B').x; z=F@b[:6]+b[6:][let]; s=~tr; m=y[s].mean()
    print('주장','짐이'[c],'시험',int(s.sum()),'맞는 비율',m.round(3),'| 구별력: 지금 값',auc(now[s],y[s]).round(3),'답 맞히는 식',auc(z[s],y[s]).round(3),'손실',np.logaddexp(0,-t[s]*z[s]).mean().round(3),'기준',round(float(-(m*np.log(m)+(1-m)*np.log(1-m))),3),'계수',b[:6].round(2))

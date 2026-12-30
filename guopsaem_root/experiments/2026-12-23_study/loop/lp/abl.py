import numpy as np
from scipy.optimize import minimize
d=np.loadtxt('lp/gr1.cal',ndmin=2)[-140000:]
def auc(s,y):
    o=np.argsort(s,kind='stable'); r=np.empty(len(s)); r[o]=np.arange(1,len(s)+1); n1=y.sum(); n0=len(y)-n1; return (r[y==1].sum()-n1*(n1+1)/2)/(n1*n0)
def fit(q,y,cols):
    a=np.log1p(np.minimum(q[:,1],1e3)); w=q[:,2]; o=q[:,3]; let=q[:,6].astype(int); A=[np.ones(len(q)),a,np.minimum(w,6),np.clip(np.minimum(w,30)-6,0,None),np.minimum(o,6),np.clip(np.minimum(o,30)-6,0,None)]
    F=np.stack([A[i] for i in cols],1); k=len(cols); t=y*2-1; tr=np.arange(len(q))%5!=0
    def f(b,s=tr):
        z=F[s]@b[:k]+b[k:][let[s]]; p=-t[s]/(1+np.exp(np.clip(t[s]*z,-50,50)))/s.sum(); g=np.concatenate([F[s].T@p,np.bincount(let[s],weights=p,minlength=256)]); g[1:k]+=6e-4*b[1:k]; g[k:]+=2e-3*b[k:]; return np.logaddexp(0,-t[s]*z).mean()+3e-4*(b[1:k]**2).sum()+1e-3*(b[k:]**2).sum(),g
    b=minimize(f,np.zeros(k+256),jac=True,method='L-BFGS-B').x; z=F@b[:k]+b[k:][let]; s=~tr; return auc(z[s],y[s]).round(3),np.logaddexp(0,-t[s]*z[s]).mean().round(3)
for nm,m,yy in (('답(나눠서 풀린 것)',(d[:,5]>=0)&((d[:,4]>=0.03)|(d[:,7]>=0.05)),lambda q:q[:,5]),('다음 물음에 바라는 답',(d[:,4]<0.03)&((d[:,5]<0)|(d[:,7]<0.03)),lambda q:(q[:,5]==1)*1.0)):
    for c in (0,1):
        q=d[m&(d[:,0]==c)]; y=yy(q); print(nm,'주장','짐이'[c],len(q),'모두',fit(q,y,[0,1,2,3,4,5]),'증명수 빼고',fit(q,y,[0,2,3,4,5]),'증명수만',fit(q,y,[0,1]))

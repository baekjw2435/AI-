import numpy as np
ZT=np.load('lp/gr1.zt.npy'); d=np.loadtxt('lp/gr1.cal',ndmin=2)[-150000:]
def z_(q):
    r=q[:,0].astype(int); C=ZT[r]; y=q[:,6].astype(int); w=q[:,2]; o=q[:,3]; return C[:,0]+C[:,1]*np.log1p(np.minimum(q[:,1],1e3))+C[:,2]*np.minimum(w,6)+C[:,3]*np.clip(np.minimum(w,30)-6,0,None)+C[:,4]*np.minimum(o,6)+C[:,5]*np.clip(np.minimum(o,30)-6,0,None)+C[np.arange(len(q)),6+y]
for nm,m in (('0.06초에 풀린 것',(d[:,5]>=0)&(d[:,4]<.03)&(d[:,7]<.05)),('나눈 뒤에 풀린 것',(d[:,5]>=0)&(d[:,7]>=.05))):
    q=d[m]; z=z_(q); y=q[:,5]; print(nm,len(q)); 
    for lo,hi in zip((-99,-3,-1,0,.85,1.7,3,5),(-3,-1,0,.85,1.7,3,5,99)):
        k=(z>=lo)&(z<hi)
        if k.sum(): print(f'  z {lo}~{hi} 예측 {(1/(1+np.exp(-z[k]))).mean():.2f} 실제 {y[k].mean():.2f} ({k.sum()})',end=';')
    print()

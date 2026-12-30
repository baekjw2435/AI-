"""dist.py 이름 바탕 : 버티는 뿌리끼리(받은 글자와 승패가 같은 무리) 쓴 단어 묶음의 모음이 얼마나 다른지 잰다"""
import sys,collections; import numpy as np; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
b=np.nonzero((L[:n0]==1)&(V[:n0]<0))[0].tolist(); lv=set(b)
F=collections.defaultdict(list)
for x in b:
    if x in spl: F[(e.S[Y[x]],int(R[x]))].append(x)
G=len(e.g)
for k,q in sorted(F.items(),key=lambda t:-len(t[1]))[:14]:
    A=np.zeros((len(q),G),np.int16)
    for i,x in enumerate(q):
        for g in path(x): A[i,g]+=1
    s=A.sum(1); u,c=np.unique(A,axis=0,return_counts=True)
    D=np.abs(A[:,None,:200000]-A[None]).sum(2) if len(q)<=500 else None
    if D is None: q2=np.random.default_rng(1).choice(len(q),400,replace=False); D=np.abs(A[q2][:,None]-A[None]).sum(2); D[np.arange(400),q2]=999
    else: np.fill_diagonal(D,999)
    nn=np.sort(D,1); print(k,len(q),'쓴 수 중간',np.median(s),'가장 가까운 이웃까지',np.percentile(nn[:,0],[10,50,90]),'다섯째',np.percentile(nn[:,4],[10,50,90]) if len(q)>5 else '','차이2 이하 짝',(D<=2).sum(1).mean().round(1),'4 이하',(D<=4).sum(1).mean().round(1),'6 이하',(D<=6).sum(1).mean().round(1),flush=True)

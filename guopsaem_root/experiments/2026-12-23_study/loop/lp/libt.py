"""libt.py : TT 의 답 가운데 '진짜로 갈 수 있는 자리'(쓴 말들이 끝말로 이어지는 것)가 얼마나 되는지, 글자마다 몇 개인지"""
import sys,pickle,time,collections; import numpy as np; sys.argv=['amp3.py','gr2','gp2c','1','1']; src_=open('lp/amp3.py').read(); exec(src_[:src_.index("if __name__=='__main__':")])
t=time.time(); TT,PLAN=pickle.load(open('lp/kG.tt','rb')); K=list(TT); print(len(K),f'{time.time()-t:.0f}초',flush=True); nl=len(e.S); p=list(range(nl))
def f(i):
    while p[i]!=i: i=p[i]
    return i
for g in range(N):
    for s in src[g]: p[f(s)]=f(src[g][0] if isinstance(src[g],(list,tuple)) else min(src[g]))
h=np.random.default_rng(1).integers(1,1<<62,nl); H=np.array([h[f(i)] for i in range(nl)],np.int64); W_=np.array([H[next(iter(src[g]))]-H[to[g]] if len(src[g]) else 7 for g in range(N)],np.int64)
st0=None; b=pre; print('판 시작 합',int(W_[np.array(pre)].sum()))
c=collections.Counter(); nr=0; t=time.time()
x=int(open('lp/gr2.crits').readline().split()[0]); bb=pre+[int(q) for q in path(x)]; base=int((W_[np.array(bb)].sum()+H[int(Y[x])])); xs=[int(l.split()[0]) for l in open('lp/gr2.crits')][:50]; print('같은가',all(int(W_[np.array(pre+[int(q) for q in path(x)])].sum()+H[int(Y[x])])==base for x in xs))
for i in range(0,len(K),20000):
    k=K[i:i+20000]; L_=np.array([len(q)//2 for q in k]); a=np.frombuffer(b''.join(k),np.int16).astype(np.int64); o_=np.concatenate([[0],np.cumsum(L_)]); y=a[o_[:-1]]; w=W_[np.where(a<N,a,0)]; w[o_[:-1]]=0; cs=np.concatenate([[0],np.cumsum(w)]); r=(cs[o_[1:]]-cs[o_[:-1]]+H[y])==base; nr+=int(r.sum())
    for q in np.nonzero(r)[0].tolist(): c[int(y[q]),TT[k[q]]]+=1
print('진짜 자리',nr,'/',len(K),f'{time.time()-t:.0f}초',[(e.S[y],v,n) for (y,v),n in c.most_common(30)])

import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); R=np.asarray(R); TR=np.asarray(TR); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); xs=d['xs']; vs=d['vs']
b=xs<n0; f=vs!=R[xs]; t=TR[xs]
print('저장본에 든 푼 자리: 바탕',int(b.sum()),'뒤집힘',int((b&f).sum()),'/ 나무',int((~b).sum()),'뒤집힘',int((~b&f).sum()))
for a,c in ((0,.05),(.05,.5),(.5,3),(3,10),(10,30),(30,999)):
    m=b&(t>=a)&(t<c); print(f'바탕 한도 {a}~{c}: 푼 것 {int(m.sum())} 뒤집힘 {int((m&f).sum())}')
print(collections.Counter((e.S[Y[i]],'LW'[v]) for i,v in zip(xs[b&f],vs[b&f])).most_common(20))
g=xs[b&f]; g=g[np.argsort(-TR[g])][:12]
for i in g: print(e.S[Y[i]],'LW'[R[i]],'→ 반대',round(float(TR[i]),2),' '.join(e.g[q][0] for q in path(i)[-6:]))

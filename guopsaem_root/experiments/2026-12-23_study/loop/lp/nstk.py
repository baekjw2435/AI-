"""stk.py 이름 바탕 : 저장본에서, 나누지 않은 산 바탕 자리와 그 위 자리들을 본다(고르는 길을 막는지)"""
import sys,collections; sys.path.insert(0,'lp'); import numpy as np, hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN)[:13]; Sy=e.S; spl=rd('spl') if callable(rd) else None
b=np.nonzero((L[:n0]>0)&(V[:n0]<0))[0]; print('산 바탕',len(b),'spl',type(spl))
S=np.zeros(len(L),bool)
if spl is not None: S[:len(spl)]=spl>0
u=[x for x in b.tolist() if not S[x]]; print('안 나눈 것',len(u),collections.Counter((Sy[int(Y[x])],int(R[x])) for x in u).most_common(12),'물은 시간',collections.Counter(np.round(TR[u],2).tolist()).most_common(6))

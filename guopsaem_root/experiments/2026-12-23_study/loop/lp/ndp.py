"""ndp.py 이름 바탕 번호.. : 자리의 값, 부모와 형제를 보인다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; g=lambda p:' '.join(e.g[t][0] for t in p)
for x in map(int,sys.argv[3:]):
    p=[int(t) for t in path(x)]; print(x,S[int(Y[x])],'우리차례' if R[x] else '상대차례','값',int(V[x]),'깊이',len(p),'바탕' if x<n0 else '새',g(p[-6:]),'| 자식',[(int(z),S[int(Y[z])],int(V[z])) for z in KN[KS[x]:KS[x]+KL[x]].tolist()][:12])
    P=[int(i) for i in np.nonzero((KS[:len(KL)]<=0)|(KL>0))[0].tolist() if KL[i]>0 and x in KN[KS[i]:KS[i]+KL[i]]] if len(sys.argv)<6 else []
    for i in P[:4]: print('   부모',i,S[int(Y[i])],'우리' if R[i] else '상대','값',int(V[i]),'깊이',len(path(i)),'자식',[(int(z),S[int(Y[z])],int(V[z])) for z in KN[KS[i]:KS[i]+KL[i]].tolist()][:12])

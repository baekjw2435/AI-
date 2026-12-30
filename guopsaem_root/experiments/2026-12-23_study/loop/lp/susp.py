"""susp.py 이름 바탕 확률파일 하한 : 막는 자리마다 '원래 답이 그대로일 확률'을 배운 모델로 매긴다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,PV,LO=sys.argv[1:5]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); M={}
for i,l in enumerate(open(PV)):
    if i: q=l.split(); M[int(q[0])]=(float(q[1]),{int(q[3+2*j]):float(q[4+2*j]) for j in range(int(q[2]))})
def P(y,p):
    if y not in M: return 0.5
    b,w=M[y]; s=b+sum(w.get(g,0) for g in p); return 1/(1+np.exp(-s))
h=[x for x in rd if x<n0 and TR[x]>=float(LO)]; c=collections.defaultdict(list)
for x in h: a=P(int(Y[x]),path(x)); c[e.S[Y[x]],int(R[x])].append(a if R[x] else 1-a)
print('자리',len(h)); al=[q for v in c.values() for q in v]; print('그대로일 확률 분포',np.histogram(al,[0,.05,.2,.5,.8,.95,1.01])[0])
for k,v in sorted(c.items(),key=lambda q:-len(q[1]))[:16]: print(k[0],'우리' if k[1] else '상대',len(v),' '.join(f'{q:.2f}' for q in sorted(v)[:14]))

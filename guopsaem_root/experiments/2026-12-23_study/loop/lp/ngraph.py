"""ngraph.py 이름 바탕 : 뉘 길목들(풀린 것 포함)의 이웃 그림: 거리 4 이하로 이으면 몇 덩어리인지, 서로 다른 말은 무엇인지"""
import sys,os,collections,pickle; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; N=len(e.g); C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; g=lambda i:e.g[i][0]
U=[x for x in C if S[int(Y[x])]=='뉘']; ok=[2719787,2825629,2920576,2036420,2598386]; W=U+ok; M=np.zeros((len(W),N),np.int16)
for i,x in enumerate(W):
    for t in path(x): M[i,int(t)]+=1
D=np.stack([np.abs(M-u).sum(1) for u in M]); n=len(W)
for lim in (4,8,12):
    p=list(range(n))
    def f(i):
        while p[i]!=i: i=p[i]
        return i
    for i in range(n):
        for j in np.nonzero(D[i]<=lim)[0]: p[f(int(j))]=f(i)
    c=collections.Counter(f(i) for i in range(n)); print('거리',lim,'덩어리',sorted(c.values(),reverse=True)[:12],'푼 것이 든 덩어리 크기',[c[f(W.index(x))] for x in ok])
print('깊이',sorted(collections.Counter(M.sum(1).tolist()).items()))
dc=collections.Counter(); sub=0; tot=0
for i in range(n):
    for j in np.nonzero(D[i]==4)[0]:
        if i<j:
            d=M[i]-M[j]; a=tuple(sorted(g(t) for t in np.nonzero(d>0)[0])); b=tuple(sorted(g(t) for t in np.nonzero(d<0)[0])); tot+=1; sub+=not a or not b; dc[(a,b) if a<b else (b,a)]+=1
print('거리4 짝',tot,'한쪽이 다른 쪽을 품음',sub); [print(v,k) for k,v in dc.most_common(14)]
u=M[:len(U)]; q=u.mean(0); print('모두가 쓴 말',[g(t) for t in np.nonzero(q>=.999)[0]]); print('많이 쓴 말',[(g(int(t)),round(float(q[t]),2)) for t in np.argsort(-q) if .12<q[t]<.999][:60])
for x in ok: i=W.index(x); print('푼',x,'거리',sorted(D[i][:len(U)].tolist())[:12])

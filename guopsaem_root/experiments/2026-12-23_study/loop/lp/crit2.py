"""crit2.py 이름 바탕 : 길목끼리 얼마나 닮았나(쓴 묶음의 차이). 가장 가까운 다른 길목까지의 거리, 거리 안에 묶이는 무리의 수, 멸뉘·앙뉘가 이미 쓰인 길목의 수, 길목의 깊이"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; nyu=e.ix['뉘']; N=len(e.g); G=lambda w:e.gi[w]
c=[x for x in np.nonzero((Y[:n0]==nyu)&(R[:n0]==1)&(V[:n0]<0)&(L[:n0]>0))[0].tolist()]; U=np.zeros((len(c),N),np.int16)
for i,x in enumerate(c):
    for g in path(x): U[i,g]+=1
D=np.array([np.abs(U-U[i]).sum(1) for i in range(len(c))]); D[np.arange(len(c)),np.arange(len(c))]=999
print('길목(우리 뉘)',len(c),'가장 가까운 길목까지',sorted(collections.Counter(D.min(1).tolist()).items())[:10])
for d in (2,4,6,8,12):
    p=list(range(len(c)))
    def f(i):
        while p[i]!=i: p[i]=p[p[i]]; i=p[i]
        return i
    for i,j in zip(*np.nonzero(D<=d)): p[f(i)]=f(j)
    q=collections.Counter(f(i) for i in range(len(c))); print(' 거리',d,'이하로 이으면 무리',len(q),'큰 무리',[v for _,v in q.most_common(8)])
for w in ('멸뉘','앙뉘','뉘뉘','뉘우춤','춤가락','뉘릿뉘릿','격멸','격앙','향앙','삽앙','붕앙','궤멸','폐멸','즉멸','윤멸','청보리멸','멸몽','멸칭','멸균','멸치저냐'): print(w,int((U[:,G(w)]>0).sum()),end=' ')
print(); print('쓴 말 수',np.percentile(U.sum(1),[0,25,50,75,100]))

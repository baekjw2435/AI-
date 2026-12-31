"""fam.py 이름 바탕 : 길목(우리 뉘)을 가족으로 묶었을 때 서로 다른 말이 몇 개이고 무엇인지. 다른 말 수가 k 이하인 묶음으로 나누면 몇 묶음이 되나"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; nyu=e.ix['뉘']; N=len(e.g); nm=lambda g:e.g[g][0]
c=[x for x in np.nonzero((Y[:n0]==nyu)&(R[:n0]==1)&(V[:n0]<0)&(L[:n0]>0))[0].tolist()]; U=np.zeros((len(c),N),np.int16)
for i,x in enumerate(c):
    for g in path(x): U[i,g]+=1
def F(I): m=U[I]; return np.nonzero(m.max(0)!=m.min(0))[0]
al=F(list(range(len(c)))); print('모두 합쳐 서로 다른 말',len(al),' 모두가 쓴 말',int((U.min(0)>0).sum()))
f=U[:,al]>0; o_=np.argsort(-f.sum(0)); print('자주 갈리는 말(쓴 길목 수)',[(nm(al[k]),int(f[:,k].sum())) for k in o_[:60]])
for k in (4,6,8,10,14,20,30):      # 가까운 것부터 합치되 다른 말이 k 이하일 때만
    G=[[i] for i in range(len(c))]; D=np.abs(U[:,None]-U[None]).sum(2)
    p=sorted(((int(D[i,j]),i,j) for i in range(len(c)) for j in range(i)),key=lambda t:t[0]); w=list(range(len(c)))
    for d,i,j in p:
        a,b=w[i],w[j]
        if a==b: continue
        if len(F(G[a]+G[b]))<=k:
            G[a]+=G[b]
            for t in G[b]: w[t]=a
            G[b]=[]
    q=sorted((len(g) for g in G if g),reverse=True); print('다른 말',k,'이하: 묶음',len(q),'큰 것',q[:10])
    if k==8: g=max(G,key=len); print('   가장 큰 묶음의 다른 말',[nm(t) for t in F(g)])

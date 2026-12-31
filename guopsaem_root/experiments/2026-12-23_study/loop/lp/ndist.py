"""ndist.py 이름 바탕 : 안 풀린 길목마다, 받은 글자와 바라는 답이 같은 풀린 자리 가운데 쓴 말이 가장 덜 다른 것까지의 거리. 길목끼리의 거리도. lp/ndist.pkl 에 적는다"""
import sys,os,collections,pickle; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; N=len(e.g); C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; out={}; nb={}
def mat(X):
    M=np.zeros((len(X),N),np.uint8)
    for i,x in enumerate(X):
        for t in path(x): M[i,int(t)]+=1
    return M
g=lambda i:e.g[i][0]
for (y,r) in sorted({(int(Y[x]),int(R[x])) for x in C},key=lambda z:-sum((int(Y[x]),int(R[x]))==z for x in C)):
    U=[x for x in C if (int(Y[x]),int(R[x]))==(y,r)]; J=[int(x) for x in np.nonzero((Y==y)&(R==r)&(V==(1 if r else 0)))[0]]; J=J if len(J)<40000 else J[:40000]
    if not J: continue
    MU,MJ=mat(U).astype(np.int16),mat(J).astype(np.int16); D=np.stack([np.abs(MJ-u).sum(1) for u in MU]); DU=np.stack([np.abs(MU-u).sum(1) for u in MU]); np.fill_diagonal(DU,999)
    print(S[y],'우리' if r else '상대','길목',len(U),'풀린 같은 자리',len(J),'| 가장 가까운 풀린 것',sorted(collections.Counter(D.min(1).tolist()).items()),'| 길목끼리',sorted(collections.Counter(DU.min(1).tolist()).items()),flush=True)
    for i,x in enumerate(U):
        o_=np.argsort(D[i],kind='stable')[:6]; out[x]=[(int(D[i,j]),J[j],[g(t) for t in np.nonzero(MJ[j]>MU[i])[0]],[g(t) for t in np.nonzero(MU[i]>MJ[j])[0]]) for j in o_]
    for x in U[:5]: print('   ',x,out[x][:2])
    for i,x in enumerate(U): nb[x]=[int((DU[i]<=k).sum()) for k in (4,6,8)]+[[U[j] for j in np.nonzero(DU[i]<=8)[0]]]      # 가까운 길목이 몇 곳인가(4, 6, 8 안)
pickle.dump(out,open('lp/ndist.pkl','wb')); pickle.dump(nb,open('lp/ndnb.pkl','wb'))

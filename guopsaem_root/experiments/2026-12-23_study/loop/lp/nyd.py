"""nyd.py 이름 바탕 글자 : 풀린 자리와 안 풀린 길목에서 쓴 말의 비율 차이가 큰 말"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,CH=sys.argv[1:4]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); N=len(e.g); nm=lambda t:e.g[t][0]; cap=np.array([len(g) for g in e.g])
C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]
for ch in CH:
    for side in (0,1):
        U=[x for x in C if Y[x]==e.ix[ch] and R[x]==side]
        if not U: continue
        want=1 if side else 0; J=[int(x) for x in np.nonzero((Y==e.ix[ch])&(R==side)&(V==want))[0]]
        def M(X):
            m=np.zeros((len(X),N),int)
            for i,x in enumerate(X):
                for t in path(x): m[i,int(t)]+=1
            return m
        J=J[:6000]; a=M(U); b=M(J) if J else np.zeros((1,N)); fa=(a>=cap).mean(0); fb=(b>=cap).mean(0); d=fb-fa; o1=np.argsort(-d)[:16]; o2=np.argsort(d)[:10]
        print(f'{ch} 우리{side} 길목 {len(U)} 풀린 {len(J)} | 풀린 쪽에서 더 다 쓴 말',[(nm(g),round(float(fb[g]),2),round(float(fa[g]),2)) for g in o1]); print('   안 풀린 쪽에서 더 다 쓴 말',[(nm(g),round(float(fb[g]),2),round(float(fa[g]),2)) for g in o2])
print(collections.Counter((e.S[Y[x]],int(R[x])) for x in C).most_common(30))

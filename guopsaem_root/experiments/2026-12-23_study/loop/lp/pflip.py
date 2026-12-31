"""flip.py 이름 바탕 : 애써서 푼 바탕 자리 가운데 답이 바탕과 뒤집힌 비율(글자, 애쓴 시간, 깊이별). 오래 버틸수록 뒤집힌 것이 많아지는가"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S
d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); xs=d['xs']; xs=xs[xs<n0]; T=TR[xs]; f=V[xs]!=R[xs]; print('이 단계에서 따로 푼 바탕 자리',len(xs),'뒤집힘',int(f.sum()))
B=[-1,0,0.02,0.1,0.5,2,6,20,60,1e9]
for r in (0,1):
    print('바탕에서','짐' if r==0 else '이김','| 시간별 (푼 수, 뒤집힌 수, 비율):',end=' ')
    for a,b in zip(B,B[1:]):
        m=(T>a)&(T<=b)&(R[xs]==r)
        if m.sum(): print(f'{max(a,0):g}~{b:g}초 {int(m.sum())},{int(f[m].sum())},{f[m].mean():.0%}',end=' | ')
    print()
U=np.nonzero((L[:n0]>0)&(V[:n0]<0))[0]; TU=TR[U]; print('못 푼 바탕 자리의 애쓴 시간',[(f'{max(a,0):g}~{b:g}',int(((TU>a)&(TU<=b)).sum())) for a,b in zip(B,B[1:])])
h=xs[(T>2)]; c=collections.defaultdict(lambda:[0,0]); 
for x in h.tolist(): c[S[int(Y[x])],int(R[x])][0]+=1; c[S[int(Y[x])],int(R[x])][1]+=int(V[x]!=R[x])
print('2초 넘게 걸려 푼 자리 글자별 (푼 수, 뒤집힘)',sorted(((k[0]+('이김' if k[1] else '짐'),*v) for k,v in c.items()),key=lambda q:-q[1])[:22])
z=xs[f]; len(z) and print('뒤집힌 자리 깊이',np.percentile([len(path(x)) for x in z[:4000]],[0,25,50,75,100]),'예:'); 
for x in sorted(z[(Y[z]==e.ix['면'])].tolist(),key=lambda x:len(path(x)))[:6]: print('  ',S[int(Y[x])],len(path(x)),' '.join(e.g[g][0] for g in path(x))[-120:],round(float(TR[x]),1))

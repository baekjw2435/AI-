"""nyfeat.py 이름 바탕 글자 우리여부 : 그 글자의 푼 자리(바라는 답으로 증명됨)와 '뉘' 밑의 못 푼 잎에서 말마다 남은 비율을 비교한다"""
import sys,os,json,collections,random; sys.path[:0]=['.','lp','cross']; import hl
import numpy as np
A,BN,LT,RR=sys.argv[1:5]; RR=int(RR); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); E=os.environ; B=[w for w in E['BLK'].split(',') if w]; pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in B for g in [e.gi[w]]*len(e.g[e.gi[w]])]
ix=e.ix; N=len(e.g); cap=np.array([len(g) for g in e.g]); rng=random.Random(3)
def vec(p):
    v=np.zeros(N,int); np.add.at(v,np.array(pre+[int(t) for t in p]),1); return cap-v
lf=[json.loads(l) for l in open(f'lp/{A}.one')]; no=set(open('lp/nyleaf.no').read().split()); U=[d for d in lf if d[1]==ix[LT] and d[3]==RR and str(d[0]) not in no]; U=rng.sample(U,min(400,len(U)))
S=[x for x in range(n0,len(Y)) if Y[x]==ix[LT] and R[x]==RR and V[x]==(1 if RR else 0)] if False else [x for x in range(len(V)) if Y[x]==ix[LT] and R[x]==RR and V[x]==RR]; print('푼 자리',len(S),'못 푼 잎',len(U)); S=rng.sample(S,min(1500,len(S)))
a=np.array([vec(path(x)) for x in S]); b=np.array([vec(d[4]) for d in U]); fa=(a>0).mean(0); fb=(b>0).mean(0); d=fb-fa; q=np.argsort(-abs(d))[:22]
print('말 : 푼 자리에 남은 비율 / 못 푼 잎에 남은 비율'); print(' | '.join(f'{e.g[g][0]} {fa[g]:.2f}/{fb[g]:.2f}' for g in q)); 
for w in ('늠균','첩첩','면억','겅겅','면긍','면쟁'): g=e.gi[w]; print(w,f'{fa[g]:.2f}/{fb[g]:.2f}',end='  ')
W3=[e.gi[w] for w in ('늠균','첩첩','면억')]; print('\n셋 다 남음: 푼 자리',round(((a[:,W3]>0).all(1)).mean(),3),'못 푼 잎',round(((b[:,W3]>0).all(1)).mean(),3))

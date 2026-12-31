"""jeng.py 이름 바탕 : 못 푼 '우리 쟁' 바탕 자리에서 답마다 상태(풀림/물은 시간/나눔)를 센다. 그리고 답마다 물어본 기록(chw)의 성공률"""
import sys,os,json,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); PG=np.concatenate([o.pg,d['xpg']]); S=e.S; j=e.ix['쟁']; src=lambda g:hl.eng.acc[e.g[g][0]]
q=[x for x in np.nonzero((Y[:n0]==j)&(R[:n0]==1)&(V[:n0]<0)&(L[:n0]>0))[0].tolist()]; T=collections.defaultdict(collections.Counter)
for x in q:
    for z in KN[KS[x]:KS[x]+KL[x]].tolist():
        w=S[int(Y[z])]+('(바탕)' if z<n0 else ''); sp=any(V[k]<0 for k in KN[KS[z]:KS[z]+KL[z]].tolist())
        T[w]['우리가 이기는 답' if V[z]==0 else '지는 답' if V[z]==1 else ('나눔 ' if sp else '')+f'{TR[z]:.2g}초까지 모름']+=1
print('못 푼 우리 쟁(바탕)',len(q))
for w,c in sorted(T.items(),key=lambda t:-sum(t[1].values())): print('  쟁…'+w,dict(c.most_common(8)))
CH=[.5,2,6,20,60]; t=collections.defaultdict(lambda:[0,0])
for k,v in json.load(open(f'lp/{A}.chw')):
    if k[0]==j: t[e.g[k[1]][0],CH[k[2]]][0]+=v[0]; t[e.g[k[1]][0],CH[k[2]]][1]+=v[1]
print('답마다 따로 물은 기록',{f'{a} {b}초':f'{v[1]}/{v[0]}' for (a,b),v in sorted(t.items())})

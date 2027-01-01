"""nyknn.py 이름 바탕 : 풀린 '우리 락' 자리의 이긴 말을 쓴 말이 가까운 이웃의 표로 맞힐 수 있나(자기와 같은 길의 아래위는 빼고), 뉘 길목 밑의 락마다 예상 말"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); rk=e.ix['락']; cm=e.ix['춤']; NG=len(e.g)
X=[x for x in np.nonzero((Y==rk)&(R==1)&(V==1)&(KL>0))[0].tolist() if any(V[z]==0 for z in kid(x))]; lab=[[S[int(Y[z])] for z in kid(x) if V[z]==0] for x in X]
def vec(p):
    v=np.zeros(NG,np.int8)
    for g in p: v[g]+=1
    return v
P=[path(x) for x in X]; U=np.stack([vec(p) for p in P]); tot=collections.Counter(s for l in lab for s in set(l)); print('자리',len(X),tot.most_common(10))
rng=np.random.default_rng(1); T=rng.permutation(len(X))[:600]; hit=collections.Counter(); b0=[s for s,_ in tot.most_common(3)]
def vote(u,skip=-1,K=15,mind=0):
    d=np.abs(U-u).sum(1,dtype=np.int32); 
    if skip>=0: d[skip]=999
    if mind: d=np.where(d<mind,999,d)
    q=np.argpartition(d,K)[:K]; c=collections.Counter()
    for i in q:
        for s in set(lab[i]): c[s]+=1/(1+d[i])
    return c,int(d[q].min())
for md in (0,6,12):
    hit=collections.Counter(); dm=[]
    for i in T.tolist():
        c,m=vote(U[i],i,mind=md); dm.append(m); r=[s for s,_ in c.most_common(3)]; hit['1등']+=r[0] in lab[i]; hit['3등 안']+=any(s in lab[i] for s in r); hit['늘 형']+=b0[0] in lab[i]; hit['늘 형면탁']+=any(s in lab[i] for s in b0)
    print('차이',md,'이상만 봄 | 가장 가까운 차이 가운데값',int(np.median(dm)),{k:round(v/len(T),2) for k,v in hit.items()})
C=[l.split() for l in open(f'lp/{A}.crits')]; C=[int(q[0]) for q in C if q[1]=='뉘']; gn=lambda w:next(g for g in range(NG) if e.g[g][0]==w); n1,n2=gn('뉘우춤'),gn('춤가락'); pr=collections.Counter(); dd=[]; f=open(f'lp/{A}.nypr','w')
for q in C:
    u=vec(path(q)+[n1,n2]); c,m=vote(u); dd.append(m); pr[c.most_common(1)[0][0]]+=1; s=sum(c.values()); f.write(f"{q} {m} "+' '.join(f'{a}:{b/s:.3f}' for a,b in c.most_common(8))+'\n')
f.close(); print('뉘 밑 락: 가장 가까운 풀린 락과의 차이',sorted(dd)[::30]); print('예상 1등',pr.most_common(12))

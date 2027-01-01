"""nyknl.py 이름 바탕 글자 [자리..] : 풀린 '우리 글자'의 이긴 말을 이웃 표로 맞히기(nyknn.py 를 아무 글자에나). 자리를 주면 그 자리의 이긴 말과 이웃 표의 예상을 견준다"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,c_=sys.argv[1:4]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); rk=e.ix[c_]; NG=len(e.g)
X=[x for x in np.nonzero((Y==rk)&(R==1)&(V==1)&(KL>0))[0].tolist() if any(V[z]==0 for z in kid(x))]; lab=[[S[int(Y[z])] for z in kid(x) if V[z]==0] for x in X]; ps={x:i for i,x in enumerate(X)}
def vec(p):
    v=np.zeros(NG,np.int8)
    for g in p: v[g]+=1
    return v
U=np.stack([vec(path(x)) for x in X]); tot=collections.Counter(s for l in lab for s in set(l)); print(c_,'풀린 우리 자리',len(X),tot.most_common(14))
def vote(u,skip=-1,K=15,mind=0):
    d=np.abs(U-u).sum(1,dtype=np.int32)
    if skip>=0: d[skip]=999
    if mind: d=np.where(d<mind,999,d)
    q=np.argpartition(d,K)[:K]; c=collections.Counter()
    for i in q:
        for s in set(lab[i]): c[s]+=1/(1+d[i])
    return c,int(d[q].min())
rng=np.random.default_rng(1); T=rng.permutation(len(X))[:500]; b0=[s for s,_ in tot.most_common(3)]
for md in (0,8,14):
    hit=collections.Counter()
    for i in T.tolist():
        c,m=vote(U[i],i,mind=md); r=[s for s,_ in c.most_common(5)]; hit['1등']+=r[0] in lab[i]; hit['3등 안']+=any(s in lab[i] for s in r[:3]); hit['5등 안']+=any(s in lab[i] for s in r); hit['늘 셋']+=any(s in lab[i] for s in b0)
    print('차이',md,'이상만',{k:round(v/len(T),2) for k,v in hit.items()})
for x in map(int,sys.argv[4:]):
    c,m=vote(vec(path(x)),ps.get(x,-1)); print(x,'값',int(V[x]),'이긴 말',lab[ps[x]] if x in ps else '-','예상',[(a,round(b/sum(c.values()),2)) for a,b in c.most_common(5)],'가장 가까운 차이',m)

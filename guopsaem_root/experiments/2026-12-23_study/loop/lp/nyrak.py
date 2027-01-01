"""nyrak.py 이름 바탕 : 풀린 '우리 락'(이김)이 무슨 말로 이겼나, 뉘 길목 밑의 '우리 락'에서 그 말은 지금 어떤 상태인가(지는 답으로 밝혀짐/모름)"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); rk=e.ix['락']; gn=lambda g:e.g[g][0]
import inspect
def moves(x):   # 자식마다 (글자,값)
    return [(S[int(Y[z])],int(V[z])) for z in kid(x)]
X=np.nonzero((Y==rk)&(R==1)&(V==1)&(KL>0))[0]; c=collections.Counter(); al=collections.Counter(); ls=collections.Counter()
for x in X.tolist():
    for s,v in set(moves(x)):
        al[s]+=1; c[s]+=v==0; ls[s]+=v==1
print('풀린 우리 락(이김)',len(X),'이긴 말이 간 글자',c.most_common(14)); print('  같은 자리에서 지는 말로 밝혀진 것',ls.most_common(14))
X0=np.nonzero((Y==rk)&(R==1)&(V==0))[0]; print('풀린 우리 락(짐)',len(X0)); X1=np.nonzero((Y==rk)&(R==0)&(V>=0))[0]; print('상대 락 이김/짐',int((V[X1]==1).sum()),int((V[X1]==0).sum()))
C=[l.split() for l in open(f'lp/{A}.crits')]; C=[int(q[0]) for q in C if q[1]=='뉘']; st=collections.defaultdict(collections.Counter); n=0; cm=e.ix['춤']
for q in C:
    for z in kid(q):
        if Y[z]==cm:
            for t in kid(z):
                if Y[t]==rk:
                    n+=1
                    for s,v in set(moves(t)): st[s][v]+=1
print('뉘 밑의 우리 락',n); print('말이 간 글자마다 {값:수} (1=지는 말로 밝혀짐, -1=모름)'); print({s:dict(v) for s,v in sorted(st.items(),key=lambda q:-c[q[0]])})

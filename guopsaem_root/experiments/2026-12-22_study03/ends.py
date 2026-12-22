import sys; sys.argv=['x']
from subs import sub, order, acc
F=open('dict.txt').read().split()
for k in (39,42,45,48,52,56,60,64,80,100):
    L=sub(k); K=order[:k]; E={w[-1] for w in L}
    de=[s for s in K if s in E and not any(acc(w,s) for w in L)]; print(k,len(L),'잘려서 생긴 막다른 음절',len(de),[(s,sum(acc(w,s) for w in F)) for s in de])
add=set('셸즙청락벅뻑')
for kk in (34,39,42,45,48):
    K=set(order[:kk])|add; L=[w for w in F if w[-1] in K and any(acc(w,s) for s in K)]; E={w[-1] for w in L}; print('락 시험',len(K),len(L),[s for s in K if s in E and not any(acc(w,s) for w in L)])

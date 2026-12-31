"""cens.py 이름 바탕 : 남은 바탕 자리를 (글자, 승패, 이미 쓴 단어 수)로 세고, 남은 자리들이 함께 매달린 맨 위 자리들을 본다"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN)
Z=[x for x in range(n0) if L[x] and V[x]<0]; dep={x:len(path(x)) for x in Z}
c=collections.Counter((e.S[Y[x]],'W' if R[x] else 'L') for x in Z); print('남은 바탕',len(Z),c.most_common(30))
h=collections.Counter(dep[x]//10*10 for x in Z); print('쓴 단어 수(10개씩)',sorted(h.items()))
top=sorted(Z,key=lambda x:dep[x])[:25]
for x in top: print(dep[x],e.S[Y[x]],'W' if R[x] else 'L','…'+' '.join(e.g[g][0] for g in path(x)[-9:]))
S=[x for x in range(n0) if V[x]>=0 and TR[x]>=0.25]; print('애써 푼 바탕',len(S),'그중 뒤집힌 것',sum(V[x]!=R[x] for x in S))
hs=collections.Counter(len(path(x))//5*5 for x in S); hu=collections.Counter(dep[x]//5*5 for x in Z if TR[x]>=1.9 or 1)
print('깊이별 푼 것/남은 것',' '.join(f'{k}:{hs[k]}/{hu[k]}' for k in sorted(set(hs)|set(hu))))
cs=collections.Counter((e.S[Y[x]],'W' if R[x] else 'L') for x in S); print('글자별 푼 것/남은 것',' '.join(f'{a}{b}:{cs[a,b]}/{c[a,b]}' for a,b in sorted(set(cs)|set(c),key=lambda k:-c[k])[:44]))

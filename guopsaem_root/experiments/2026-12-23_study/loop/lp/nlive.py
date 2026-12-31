"""live.py 이름 바탕 : 길목마다 남은 말 수(깊이), 물은 시간, 뻑 자리의 두 답(A 상대 면, B 우리 면)이 본 계산기에서 얼마나 자랐나. 가장 작은 길목부터 적는다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); nm=lambda g:e.g[g][0]
def under(x):
    s=[x]; sn={x}
    while s:
        for z in kid(s.pop()):
            if V[z]<0 and z not in sn: sn.add(z); s.append(z)
    return len(sn)
Q=[x for x in range(n0) if Y[x]==e.ix['뉘'] and R[x]==1 and L[x] and V[x]<0]; r=[(len(path(x)),x,under(x)) for x in Q]; print('깊이 분포',sorted(collections.Counter(d for d,_,_ in r).items())); r.sort(key=lambda t:-t[0])
U=collections.Counter(); g0=collections.Counter(int(t) for t in path(r[0][1])); print('가장 깊은 길목의 말',' '.join(nm(int(t)) for t in path(r[0][1])))
for d,x,n in r[:14]: a=collections.Counter(int(t) for t in path(x)); print(x,'깊이',d,'산 자리',n,'첫 길목과 다른 말:', '없는 것',[nm(g) for g in (g0-a)],'더 있는 것',[nm(g) for g in (a-g0)])

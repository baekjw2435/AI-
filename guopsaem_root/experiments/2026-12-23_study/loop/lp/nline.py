"""line.py 이름 바탕 자리들 : 길목 아래 나무에서 '뉘우춤 춤가락 낙타사슴 슴뻑 (뻑하면|뻑뻑 뻑하면)' 외길을 따라가 자리가 있는지, 산 자리 수·물은 시간·승패를 적는다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,XS=sys.argv[1:4]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); nm=lambda g:e.g[g][0]
def under(x):
    s=[x]; sn={x}
    while s:
        for z in kid(s.pop()):
            if V[z]<0 and z not in sn: sn.add(z); s.append(z)
    return len(sn)
def lab(p,z): a=collections.Counter(int(t) for t in path(z)); a.subtract(int(t) for t in path(p)); return [nm(g) for g,c in a.items() if c>0]
Q=[x for x in range(n0) if Y[x]==e.ix['뉘'] and R[x]==1 and L[x] and V[x]<0] if XS=='all' else [int(t) for t in XS.split(',')]; C=collections.Counter()
for x in Q:
    c=x; ln=[]; stp=''
    for w in ('뉘우춤','춤가락','낙타사슴','슴뻑'):
        k={tuple(lab(c,z)):z for z in kid(c)}; g=[z for l,z in k.items() if w in l]
        if len(Q)<=4: print(x,'→'.join(ln) or '(길목)','산 자리',under(c),'답들',[(l[0] if l else '?',{0:'L',1:'W'}.get(int(V[z]),'?'),round(float(TR[z]),2),under(z) if V[z]<0 else 0) for l,z in k.items()][:14])
        if not g: stp=w+' 없음'; break
        c=g[0]; ln.append(w)
        if V[c]>=0: stp=w+' 뒤 답 '+'LW'[V[c]]; break
    if not stp: k=[(lab(c,z),{0:'L',1:'W'}.get(int(V[z]),'?'),round(float(TR[z]),2),under(z)) for z in kid(c)]; stp='뻑까지 있음 답 '+' '.join(sorted(l[0] for l,*_ in k)); len(Q)<=4 and print('  뻑:',k)
    C[stp]+=1
print(dict(C.most_common()))

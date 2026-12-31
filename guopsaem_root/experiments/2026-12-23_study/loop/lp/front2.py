"""front2.py 이름 바탕 : 버티는 이기는 쪽 자리에서 바탕의 답이 (깨짐 / 아직 모름)인지 센다. 바탕의 답만 따라 내려가면 닿는 깨진 자리가 진짜 앞줄이다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; nm=lambda g:e.g[g][0]; V0=V[:n0]
U=np.nonzero((L[:n0]>0)&(V0<0)&(R[:n0]==1))[0]; kid=lambda x:o.kn[o.ptr[x]:o.ptr[x+1]]
b=[int(kid(x)[0]) for x in U]; st=collections.Counter('깨짐' if V[z]==1 else '모름' if V[z]<0 else '맞음' for z in b); print('이기는 쪽 버팀',len(U),'바탕의 답',dict(st))
# 바탕의 답만 따라 뿌리에서 내려간다: 버티는 자리만
seen={o.root}; q=[o.root]; BR=[]; un=0
while q:
    x=q.pop()
    for z in kid(x).tolist():
        if V[z]<0 and z not in seen: seen.add(z); q.append(z)
        elif R[x]==1 and V[z]==1: BR.append(x)
print('바탕의 답만 따라가면 만나는 버티는 자리',len(seen),'이기는 쪽',sum(R[x]==1 for x in seen),'진짜 앞줄(답이 깨진 곳)',len(BR)); G=collections.Counter(); D=[]
cap=[len(g) for g in e.g]
for x in BR: G[S[int(Y[x])]+'에서 '+nm(path(int(kid(x)[0]))[-1])]+=1; D.append(len(path(x)))
print('깨진 답',G.most_common(16)); print('깊이',np.percentile(D,[0,25,50,75,100]) if D else ''); np.save('lp/front2.npy',np.array(BR))
# 앞줄 하나가 막고 있는 자리 수(위로 올라가며)
print('애쓴 시간(초) 분포',np.percentile(TR[BR],[10,50,90,100]).round(1) if BR else '')

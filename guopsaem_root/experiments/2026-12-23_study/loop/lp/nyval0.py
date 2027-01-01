"""nyval0.py 이름 바탕 : 풀린 자리의 승패를 배울 자료가 얼마나 있나"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); sv=V>=0; print('모두',len(Y),'풀림',int(sv.sum()))
t=np.round(TR,2)
for a in (0,1):
    for b in (0,1): m=sv&(R==a)&(V==b); print('우리' if a else '상대','이김' if b else '짐',int(m.sum()),'펼친 것',int((m&(KL>0)).sum()),'물은 시간',collections.Counter(t[m].tolist()).most_common(7))

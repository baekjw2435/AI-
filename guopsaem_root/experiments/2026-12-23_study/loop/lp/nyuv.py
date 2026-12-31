"""nyuv.py 이름 바탕 : 뉘뉘·뉘우춤·춤가락이 모두 남은 채 '뉘'를 받은 자리 가운데 답이 나온 것: 받은 쪽이 이겼나 졌나. 볕뉘로 왔나 멸뉘·앙뉘로 왔나. 뉘뉘를 쓴 뒤의 뉘, 뉘우춤 뒤의 락도 센다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); xs=set(int(x) for x in d['xs']); S=e.S; G=e.gi; ny,ch,lk=e.ix['뉘'],e.ix['춤'],e.ix['락']
T=collections.defaultdict(collections.Counter); ex=collections.defaultdict(list)
def rec(x,k):
    v={0:'짐',1:'이김'}.get(int(V[x]),'모름'); w='우리' if R[x] else '상대'; T[k][f'받은 쪽({w}) {v}']+=1
    if V[x]>=0 and len(ex[k,w,v])<4: ex[k,w,v].append(x)
for x in np.nonzero(Y==ny)[0].tolist():
    if x<n0 and not (L[x] or x in xs): continue
    p=path(x); s=set(p)
    if G['뉘우춤'] in s or G['춤가락'] in s: continue
    rec(x,('뉘뉘 남음, ' if G['뉘뉘'] not in s else '뉘뉘 씀, ')+('볕뉘로' if G['볕뉘'] in s else '멸뉘·앙뉘로'))
for x in np.nonzero(Y==lk)[0].tolist():
    if x<n0: continue
    p=path(x)
    if len(p)>=2 and G['춤가락'] in p[-2:] and G['뉘우춤'] in p: rec(x,'춤가락 바로 뒤의 락, 뉘뉘 '+('씀' if G['뉘뉘'] in p else '남음'))
for k,c in T.items(): print(k,dict(c.most_common()))
for k,q in list(ex.items())[:8]: print(k,[(x,'바탕' if x<n0 else '새',round(float(TR[x]),2),len(path(x))) for x in q])

"""key1.py 이름 바탕 : '우리가 뉘를 받은 자리를 모두 이긴다'고 치면 뿌리까지 풀리는가. 안 풀리면 남는 막힌 자리는 무엇인가. 그리고 그 뉘 자리로 들어가는 쟁볕 자리(열쇠 자리)를 모은다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; nm=lambda g:e.g[g][0]; nu=e.ix['뉘']; J=e.ix['쟁']; B_=e.ix['볕']
X=np.nonzero((L>0)&(V<0))[0].tolist(); XS=set(X); kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist()
print('버티는 자리',len(X),'바탕',sum(x<n0 for x in X)); q=[x for x in X if Y[x]==nu and R[x]==1]; print('우리가 뉘를 받은 자리',len(q),'바탕',sum(x<n0 for x in q))
def closure(assume):
    W=V.copy(); par=collections.defaultdict(list); cnt={}
    for x in X:
        k=kid(x); 
        for z in k: par[z].append(x)
        cnt[x]=sum(W[z]!=1 for z in k) if R[x]==0 else -1
    st=[]
    for x in assume: W[x]=R[x]; st.append(x)
    for x in X:      # 이미 자식이 다 풀린 것
        if W[x]<0:
            k=kid(x)
            if R[x]==1 and any(W[z]==0 for z in k) or R[x]==0 and k and all(W[z]==1 for z in k): W[x]=R[x]; st.append(x)
    while st:
        z=st.pop()
        for x in par[z]:
            if W[x]>=0: continue
            k=kid(x)
            if R[x]==1 and W[z]==0 or R[x]==0 and all(W[c]==1 for c in k): W[x]=R[x]; st.append(x)
    return W
W=closure(q); print('뉘를 모두 이긴다고 치면 뿌리:',int(W[o.root]),'남는 자리',sum(W[x]<0 for x in X),'바탕',sum(W[x]<0 for x in X if x<n0))
rest=[x for x in X if W[x]<0]; rs=set(rest)
# 바탕의 답만 따라갈 때 막는 자리: 남는 것 가운데 자식이 하나도 안 풀린 잎
lf=[x for x in rest if not any(W[z]<0 for z in kid(x))]; print('그래도 남는 잎',len(lf),collections.Counter((S[int(Y[x])],int(R[x]),'바탕' if x<n0 else '새') for x in lf).most_common(12))
par=collections.defaultdict(list); [par[z].append(x) for x in X for z in kid(x)]
key=set()
for x in q:
    for b in par[x]:
        for j in par[b]: key.add((j,S[int(Y[j])],int(R[j]),S[int(Y[b])]))
print('뉘 자리의 두 수 위(열쇠 자리)',len(key),collections.Counter((a[1],a[2],a[3]) for a in key).most_common(6)); K=[a[0] for a in key]; np.save('lp/key1.npy',np.array(K)); np.save('lp/key1q.npy',np.array(q))
print('열쇠 자리 애쓴 시간',np.percentile(TR[K],[0,25,50,75,100]).round(2),'뉘 자리 애쓴 시간',np.percentile(TR[q],[0,25,50,75,100]).round(2),'깊이',np.percentile([len(path(x)) for x in K],[0,25,50,75,100]))

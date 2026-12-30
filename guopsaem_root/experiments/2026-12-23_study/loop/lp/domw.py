"""domw.py 이름 바탕 : 지금 가장 싼 길에서 꼭 풀어야 하는 갈래가 어느 자리 밑에 몰려 있는지 본다. 안 나눈 이겨야 하는 자리(다른 답을 아직 안 펼친 곳)의 글자·바탕 답별 수와, 그 가운데 하나를 다른 답으로 풀면 함께 사라지는 산 자리 수"""
import sys,os,collections; import numpy as np; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
b=np.nonzero((L[:n0]==1)&(V[:n0]<0))[0].tolist(); lv=set(b); ch={}; pa=collections.defaultdict(list)
for x in b:
    q=[z for z in K(x) if z in lv]; ch[x]=q
    for z in q: pa[z].append(x)
# 지배 나무: 뿌리에서 x 를 거치지 않고는 갈 수 없는 산 자리
import heapq; dep=o.dep; order=[]; seen=set(); st=[(o.root,0)]
ind={x:len(pa[x]) for x in b}; qu=[o.root]; 
while qu:
    x=qu.pop(); order.append(x)
    for z in ch[x]:
        ind[z]-=1
        if ind[z]==0: qu.append(z)
ix={x:i for i,x in enumerate(order)}; idom={o.root:o.root}
def inter(a,c):
    while a!=c:
        while ix[a]>ix[c]: a=idom[a]
        while ix[c]>ix[a]: c=idom[c]
    return a
for x in order[1:]:
    d_=None
    for p in pa[x]:
        if p in idom: d_=p if d_ is None else inter(d_,p)
    idom[x]=d_
sz={x:1 for x in order}
for x in reversed(order[1:]): sz[idom[x]]+=sz[x]
print('산 바탕',len(b),'차례에 든 것',len(order)); W=[x for x in order if R[x]==1 and x not in spl]; print('안 나눈 이겨야 하는 자리',len(W),'나눈 것',sum(R[x]==1 and x in spl for x in order))
W.sort(key=lambda x:-sz[x]); wd=lambda x:'/'.join(e.g[int(o.kg[j])][0] for j in range(o.ptr[x],o.ptr[x+1]) if o.kn[j]>=0)[:20]
for x in W[:25]: print('  ',e.S[Y[x]],'답',wd(x),'함께 사라지는 산 자리',sz[x],'깊이',len(path(x)),' '.join(e.g[g][0] for g in path(x))[-60:])
c=collections.Counter(); 
for x in W: c[(e.S[Y[x]],wd(x))]+=sz[x]
print('글자·답별 합',c.most_common(20))
sp=[x for x in order if R[x]==1 and x in spl]; sp.sort(key=lambda x:-sz[x]); print('나눈 이겨야 하는 자리 가운데 큰 것',[(e.S[Y[x]],sz[x],len(path(x))) for x in sp[:15]])

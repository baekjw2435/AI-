"""flip.py 이름 바탕 : 버티는 뿌리를 글자·주장·뒤집힐지로 세고, 바로 위 자리와 거기로 온 단어를 모은다"""
import sys,os,collections; import numpy as np; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
rt=[x for x in spl if x<n0 and V[x]<0 and L[x]]; b=np.nonzero((L[:n0]==1)&(V[:n0]<0))[0]; print('산 바탕',len(b),'이김',int((R[b]==1).sum()),'나눈 뿌리',len(rt)); lv=set(b.tolist()); pa=collections.defaultdict(list)
for p in b.tolist():
    for j in range(KS[p],KS[p]+KL[p]):
        z=int(KN[j])
        if z in lv: pa[z].append(p)
c=collections.Counter(); w=collections.Counter(); up=collections.Counter(); co=[]
for x in rt:
    a,b_=two(x); f=(a<b_)==(R[x]==1); c[(e.S[Y[x]],'LW'[R[x]],'뒤집' if f else '그대로')]+=1; co.append((min(a,b_),max(a,b_),f,sub(x))); 
    for p in pa[x]: w[e.g[int(PGb(p,x))][0] if 0 else e.S[Y[p]]+'→'+e.S[Y[x]]]+=1; up[p]+=1
print('뿌리',c.most_common(16)); print('위 자리→뿌리',w.most_common(16)); print('위 자리 수',len(up),'위 자리 답',collections.Counter('LW'[R[p]] for p in up)); a=np.array(co,float); print('뒤집힐 뿌리 싼 값 분포',np.percentile(a[a[:,2]==1,0],[10,50,90]).round(1),'반대 값',np.percentile(a[a[:,2]==1,1],[10,50,90]).round(1),'나눈 수',np.percentile(a[:,3],[10,50,90]))
lf=[x for x in lv if not any(int(KN[j]) in lv for j in range(KS[x],KS[x]+KL[x]))]; print('아래가 없는 산 자리',len(lf),collections.Counter((e.S[Y[x]],'LW'[R[x]]) for x in lf).most_common(8))

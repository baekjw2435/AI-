"""nwi.py 이름 바탕 글자 : 그 글자의 이겨야 하는 나눈 뿌리에서 푼 것은 어느 답으로 풀렸는지, 안 푼 것은 답마다 값이 얼마인지 센다"""
import sys,os,collections; import numpy as np; G_=sys.argv[3]; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
c=collections.Counter(); C=collections.defaultdict(list); n=0; m=0; up=collections.Counter()
pa=collections.defaultdict(list)
for p in np.nonzero(L[:n0]==1)[0].tolist():
    for j in range(KS[p],KS[p]+KL[p]): pa[int(KN[j])].append(p)
wd=lambda x,z: e.g[int(D[z-n0])][0] if z>=n0 else '(바탕)'+e.S[Y[z]]
for x in spl:
    if x>=n0 or e.S[Y[x]]!=G_ or R[x]!=1: continue
    if V[x]>=0:
        m+=1; w=[wd(x,z) for z in K(x) if V[z]==0]; c[tuple(w[:3]) or ('?',int(V[x]))]+=1
    elif L[x]:
        n+=1
        for z in K(x):
            if V[z]==1: C[wd(x,z)].append((99,0))
            elif V[z]<0: C[wd(x,z)].append((two(z)[0],sub(z)))
        for p in pa[x]: up[p]+=1
print('푼 것',m,c.most_common(8)); print('안 푼 것',n)
for w,q in sorted(C.items(),key=lambda t:-len(t[1])):
    a=np.array(q,float); k=a[:,0]<99; print(w,'이미 실패',int((~k).sum()),'남은',int(k.sum()),'짐을 보이는 값',np.percentile(a[k,0],[10,50,90]).round(1) if k.any() else '','나눈 수',np.percentile(a[k,1],[50,90,99]).astype(int) if k.any() else '')
print('바로 위 자리',len(up),'위의 위 글자',collections.Counter(e.S[Y[q]] for p in up for q in pa[p]).most_common(12))

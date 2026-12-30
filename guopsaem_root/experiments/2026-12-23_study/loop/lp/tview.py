"""tview.py 이름 바탕 글자 깊이 : 나눔나무를 위에서부터 몇 층 보여 준다(자리마다 짐 값·이김 값·나눈 수)"""
import sys,os; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl; from math import log1p,exp
sys.setrecursionlimit(10000)
A,BN,G,DP=sys.argv[1:5]; DP=int(DP); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); P=dict(zip(d['pvk'].tolist(),map(tuple,d['pvv'].tolist())))
K=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); T={}
def two(x):
    if x in T: return T[x]
    if x not in spl: r=P.get(x,(3.1,1.4) if R[x] else (1.4,3.1))
    else: q=[two(z) for z in K(x) if V[z]<0]; r=(sum(b for a,b in q),min(a for a,b in q)) if q else (0,0)
    T[x]=r; return r
S={}
def sub(x):
    s=set(); st=[x]
    while st:
        y=st.pop()
        if y in s or y not in spl: continue
        s.add(y); st+=[z for z in K(y) if V[z]<0]
    return len(s)
D=d['xpg']
def word(p,z):      # 부모 p 에서 z 로 가는 단어
    y=e.S[Y[p]]; t=e.S[Y[z]]
    return e.g[int(D[z-n0])][0] if z>=n0 else t
def show(x,dep,mx,ind):
    q=[(two(z),z) for z in K(x)]; ls=[e.g[int(D[z-n0])][0] for t,z in q if V[z]==0]; ws=sum(V[z]==1 for t,z in q); un=sorted((t[0] if mx else -t[1],z,t) for t,z in q if V[z]<0)
    if ls: print(ind,'이미 이기는 답',ls); return
    print(ind,f"[{e.S[Y[x]]} {'이김을 보이기' if mx else '짐을 보이기'}] 이미 실패한 답(상대 이김)" if mx else f"[{e.S[Y[x]]} 짐을 보이기] 이미 막은 답",ws,'남은',len(un))
    for _,z,t in un[:int(os.environ.get('B','4')) if mx else 9]:
        print(ind,'  ',word(x,z),f'짐 {t[0]:.1f} 이김 {t[1]:.1f}',f'나눔 {sub(z)}' if z in spl else '갈래')
        if dep>1 and z in spl: show(z,dep-1,1-mx,ind+'      ')
if __name__=='__main__':
    xs=sorted((two(x)[int(R[x])],x) for x in spl if x<n0 and V[x]<0 and L[x] and e.S[Y[x]] in G)[:int(os.environ.get('N','2'))]
    for v,x in xs: print('■',e.S[Y[x]],'LW'[R[x]],'짐 %.1f 이김 %.1f'%two(x),'나눔',sub(x),'|',' '.join(e.g[g][0] for g in path(x))[-100:]); show(x,DP,int(R[x]),'  ')

"""sccs.py 바탕 살릴단어 "쓴 단어" : 닫힘 뒤 남은 글자 그래프의 강한 덩어리(나갈 곳 없는 작은 덩어리가 있는지)"""
import sys; exec(open('lp/stmod.py').read()); u=set(used0)|set(blk)|(set() if w0 else W0); M,out,how=marks(u); U=[y for y in out if y not in M]
adj={y:{w[-1] for w in out[y] if w[-1] not in M} for y in U}; sys.setrecursionlimit(10000); idx={}; low={}; st=[]; on=set(); C=[]
def go(v):
    idx[v]=low[v]=len(idx); st.append(v); on.add(v)
    for z in adj.get(v,()):
        if z not in idx: go(z); low[v]=min(low[v],low[z])
        elif z in on: low[v]=min(low[v],idx[z])
    if low[v]==idx[v]:
        c=[]
        while True:
            x=st.pop(); on.discard(x); c.append(x)
            if x==v: break
        C.append(c)
for y in U:
    if y not in idx: go(y)
C.sort(key=len,reverse=True); print('안 정해진',len(U),'덩어리 크기',[len(c) for c in C][:20]); big=set(C[0])
print('나갈 곳 없는 작은 덩어리',[''.join(c) for c in C[1:] if all(z in c for y in c for z in adj[y])][:20]); print('큰 덩어리',''.join(C[0])); print('낱말 수',sum(len([w for w in out[y] if w[-1] in big]) for y in big))

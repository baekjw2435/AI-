"""altup.py 이름 바탕 : 버티는 뿌리마다 위로 올라가며, 이겨야 하는 쪽 차례에서 바탕과 다른 수가 얼마나 싸게 짐을 보일 수 있는지 잰다"""
import sys,os,math; exec(open('lp/unf2.py').read().split("def unfold")[0])
ZE=np.load(f'lp/{A}.ze.npy').tolist(); LIM=float(os.environ.get('LIM','0.03')); UP=int(os.environ.get('UP','9'))
def cost(a,w,o_,y_):      # 짐을 보이는 값
    f=0.6*max(0,min(w,30)-6); c=ZE[0]; z=c[0]+c[1]*math.log1p(min(a,1e3))+c[2]*min(w,6)+c[3]*min(o_,6)+c[4+y_]; return f+math.log1p(math.exp(-z))
memo={}; BST=collections.defaultdict(list)
def ask(y,u,want):
    k=(y,tuple(sorted(u)))
    if k in memo: return memo[k]
    p=pre+list(u); w.write(f"-60 {y} {len(p)} {' '.join(map(str,p))} 0 {LIM} {20000+want}\n"); w.flush(); q=r.readline().split()
    if q[0] in ('W','L'): v=(q[0],0.0 if q[0]=='L' else 99.0)
    else:
        i=q.index('N')+1; v=('?',cost(float(q[i]),float(q[i+2]),float(q[i+3]),y))
    memo[k]=v; return v
xs=sorted((x for x in spl if x<n0 and V[x]<0 and L[x]),key=lambda x:(e.S[Y[x]],x))
for x in xs:
    u=[int(g) for g in path(x)]; print('■',e.S[Y[x]],'LW'[R[x]],' '.join(e.g[g][0] for g in u[-8:]),flush=True)
    k=len(u)-(1 if R[x]==0 else 2); t=0
    while k>=0 and t<UP:
        v=u[:k]; y=e.S[Y[x]] if not v else None; y=e.g[u[k-1]][0][-1] if k else e.S[Y[o.root]]; cu=collections.Counter(v); a=[]
        for g in OUT.get(y,()):
            if cu[g]>=av[g] or g==u[k]: continue
            a.append((*ask(e.ix[e.g[g][0][-1]],v+[g],0)[::-1],e.g[g][0]))
        a.sort(); s=' '.join(f'{m}{"=짐!" if q=="L" else ""}({c:.1f})' for c,q,m in a[:5] if c<90); print('   ',f'{t*2+1:2d}수 위',y,'바탕 수',e.g[u[k]][0],'| 다른 수',len(a),'모두 짐 아님' if a and a[0][0]>=90 else s,flush=True); k-=2; t+=1

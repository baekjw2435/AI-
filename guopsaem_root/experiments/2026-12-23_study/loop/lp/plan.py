"""plan.py 이름 바탕 : 지금 가장 싼 전체 증명에 남은 일을 겹치지 않게 센다. 바탕의 이겨야 하는 자리는 (다른 수의 값)과 (바탕 수 아래에 남은 일)을 견준다"""
import sys,os; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
b=[x for x in range(n0) if L[x] and V[x]<0]; tp=np.zeros(n0,np.int64); t_=o.topo[o.topo>=0]; tp[t_]=np.arange(len(t_)); b.sort(key=lambda x:tp[x]); S={}; C={}; cb=set(b)
def alt(x):      # 바탕 아닌 답으로 짐을 보이는 가장 싼 값
    q=[(two2(z)[0],z) for z in K(x) if V[z]<0 and z>=n0]; return min(q) if q else (99,None)
M2={}
def two2(x):      # 바탕 자리로는 내려가지 않는다
    if x in M2: return M2[x]
    if x<n0: r=(40.0,40.0) if x in cb else (0,0)
    elif x not in spl: r=P.get(x,(3.1,1.4) if R[x] else (1.4,3.1))
    else: q=[two2(z) for z in K(x) if V[z]<0]; r=(sum(b_ for a,b_ in q),min(a for a,b_ in q)) if q else (0,0)
    M2[x]=r; return r
for x in b:
    if R[x]==0:
        if x in spl and all(z>=n0 for z in K(x) if V[z]<0): S[x]={x:two2(x)[0]}; continue
        s={}
        for z in K(x):
            if V[z]<0: s.update(S.get(z,{z:3.0}))
        S[x]=s
    else:
        kb=[z for z in K(x) if V[z]<0 and z<n0]; s=S.get(kb[0],{}) if kb else None; c,z=alt(x)
        S[x]=dict(s) if s is not None and (x not in spl or sum(s.values())<=c) else {x:c}
r=S[int(o.root)]; print('남은 바탕',len(b),'가장 싼 전체 증명에 남은 묶음',len(r),'값의 합',round(sum(r.values()),1))
for x,c in sorted(r.items(),key=lambda q:-q[1])[:int(os.environ.get('N','30'))]:
    u=path(x); print('  ',e.S[Y[x]],'LW'[R[x]],round(c,1),'나눔',sub(x) if x in spl else '-','깊이',len(u),' '.join(e.g[g][0] for g in u[-5:]),('→ '+word(x,alt(x)[1]) if R[x] and x in spl and alt(x)[1] else ''))

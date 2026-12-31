"""nar.py 이름 바탕 길목들 초 : 좁은 길 파기. 길목 하나를 뿌리로 증명수 탐색을 하되, 자리마다 계산기에 짧게(LM초) 물어 바로 풀리는 답은 지운다. 풀린 자리는 다시 물어(RA초) 상자로 남긴다. 환경 LN(길목 뒤에 이어 붙일 말) PT(길목마다 초) RA"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','50')); RA=float(os.environ.get('RA','1')); INF=10**9; sys.setrecursionlimit(10**5)
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
class Nd: __slots__=('y','b','p','d','k','me','dep')     # p: 받은 쪽이 이김을 보이는 품, d: 짐을 보이는 품
def run(x,LN):
    L_=[e.gi[t] for t in LN.split(',') if t]; b=pre+[int(t) for t in path(x)]+L_; y=to[L_[-1]] if L_ else int(Y[x]); T0=time.time(); TT={}; st=collections.Counter(); 
    def mk(y,b,dep):
        k=(y,tuple(sorted(b)))
        if k in TT: return TT[k]
        n=Nd(); n.y=y; n.b=b; n.k=None; n.dep=dep; q=ask(y,b,LM,1)[0]; st['물음']+=1; n.p,n.d=(0,INF) if q=='W' else (INF,0) if q=='L' else (1,1); TT[k]=n; return n
    def upd(n):
        if n.k is None: return
        op,od=n.p,n.d; n.p=min((c.d for g,c in n.k),default=INF); s=sum(c.p for g,c in n.k if c.p<INF); n.d=INF if any(c.d==0 for g,c in n.k) else (0 if all(c.p==0 for g,c in n.k) else max(1,s)); 
        if n.p==0: n.d=INF
        if n.d==0: n.p=INF
        if (n.p==0 or n.d==0) and op and od:
            st['풀린 마디']+=1; q=ask(n.y,n.b,RA,1)[0]; st['다시 물어 상자' if q in 'LW' else '상자 못 만듦']+=1
    r0=mk(y,b,0); it=0; mx=0; nx=60
    while r0.p and r0.d and time.time()-T0<PT:
        n=r0; tr=[r0]
        while n.k is not None: n=min((c for g,c in n.k if c.p and c.d),key=lambda c:(c.d if n.p<=n.d or True else c.p,c.p)); tr.append(n)
        K=kids(n.y,n.b); n.k=[]; it+=1; mx=max(mx,n.dep)
        for g in K:
            c=mk(to[g],n.b+[g],n.dep+1); n.k.append((g,c))
            if c.d==0: break
        for m in reversed(tr): upd(m)
        if time.time()-T0>nx: nx+=60; print(f'  {time.time()-T0:.0f}초 이김품 {r0.p} 짐품 {r0.d} 펼침 {it} 깊이 {mx}',dict(st),'첫 답',[(nm(g),c.p if c.p<INF else '-',c.d if c.d<INF else '-') for g,c in r0.k],flush=True)
    pv=[]; n=r0
    while n.k and len(pv)<40:
        c=[(c.d,c.p,g,c) for g,c in n.k if c.p and c.d] or [(c.d,c.p,g,c) for g,c in n.k if (c.d==0)==(n.p==0)]
        g,n=min(c,key=lambda t:t[:3])[2:]; pv.append(nm(g))
    print(x,LN.split(',')[-1],'받은 쪽','이김(W)' if r0.p==0 else '짐(L)' if r0.d==0 else f'모름 이김품 {r0.p} 짐품 {r0.d}','펼침',it,'깊이',mx,dict(st),f'{time.time()-T0:.0f}초 | 지금 길',' '.join(pv),flush=True); return r0
if __name__=='__main__':
    for x in [int(t) for t in NM.split(',')]:
        for ln in os.environ.get('LN','').split('/'): run(x,ln)
    w.close()

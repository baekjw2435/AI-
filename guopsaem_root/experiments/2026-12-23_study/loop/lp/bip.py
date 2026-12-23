"""짝수 판 정리의 쓸모: N판 a형에서 무작위로 둔 줄의 국면을 닫힘만 / 닫힘+짝수 판 정리로 얼마나 정하는가"""
import sys,random,time; sys.path[:0]=['lp','cross']; from naive import *
sys.setrecursionlimit(10000); SRC={w:acc[w] for w in W}
def closure(ex,val):
    ch=True
    while ch:
        ch=False
        for s in ex:
            if s in val: continue
            o=[val.get(w[-1]) for w in ex[s]]
            if 'L' in o: val[s]='W'; ch=True
            elif all(x=='W' for x in o): val[s]='L'; ch=True
def region(ex,val,y):
    R=[y]; S={y}
    for s in R:
        for w in ex[s]:
            t=w[-1]
            if t not in val and t not in S: S.add(t); R.append(t)
    return R
def scc(R,adj):
    ix={};lo={};st=[];on=set();out=[]
    def go(v):
        ix[v]=lo[v]=len(ix); st.append(v); on.add(v)
        for t in adj[v]:
            if t not in ix: go(t); lo[v]=min(lo[v],lo[t])
            elif t in on: lo[v]=min(lo[v],ix[t])
        if lo[v]==ix[v]:
            c=[]
            while True:
                x=st.pop(); on.discard(x); c.append(x)
                if x==v: break
            out.append(c)
    for v in R:
        if v not in ix: go(v)
    return out  # 끝쪽(sink)부터
def lemma(ex,val,y):
    """새로 승으로 정해지는 산 고리 글자를 val에 넣는다. 돌려줌: 넣은 수"""
    R=region(ex,val,y); RS=set(R); adj={s:{w[-1] for w in ex[s] if w[-1] in RS} for s in R}; live=set(); selfodd=set()
    for s in R:
        lp=[w for w in ex[s] if w[-1]==s]
        if lp:
            pr=[w for w in lp if [x for x in SRC[w] if x in RS]==[s]]
            if len(pr)==len(lp) and len(lp)==1: live.add(s)
            else: selfodd.add(s)
    n=0; bad={}  # bad[c]: 이 덩어리에서 닿는 곳에 '홀수 덩어리의 산 고리'가 있음
    cid={}; comps=scc(R,adj)
    for i,c in enumerate(comps):
        for s in c: cid[s]=i
    for i,c in enumerate(comps):
        cs=set(c); col={c[0]:0}; q=[c[0]]; odd=any(s in selfodd for s in c)
        for s in q:
            for t in adj[s]:
                if t in cs and t!=s:
                    if t not in col: col[t]=1-col[s]; q.append(t)
                    elif col[t]==col[s]: odd=True
        b=any(bad[cid[t]] for s in c for t in adj[s] if t not in cs)
        lv=[s for s in c if s in live]; bad[i]=b or (odd and bool(lv))
        if not bad[i]:
            for s in lv: val[s]='W'; n+=1
    return n
def decide(used,y,lem):
    us=set(used); ex={s:[w for w in W if w not in us and s in SRC[w]] for s in Sy}; val={}
    closure(ex,val)
    while lem and y not in val:
        if not lemma(ex,val,y): break
        closure(ex,val)
    return val.get(y),ex,val
if __name__=='__main__':
    rnd=random.Random(int(sys.argv[1])); end=time.time()+float(sys.argv[2]); B0=NM+G; tab=collections.defaultdict(collections.Counter); EX={s:[w for w in W if s in SRC[w]] for s in Sy}; wl=0
    while time.time()<end:
        y=rnd.choice([s for s in Sy]); us=set(B0); n=0; L=rnd.choice([30,60,90,120,150,200])
        while n<L:
            o=[w for w in EX[y] if w not in us and w[-1] not in '꾼'] 
            o=[w for w in o if any(x not in us and x!=w and x[-1]!='꾼' for x in EX[w[-1]])]
            if not o: break
            w=rnd.choice(o); us.add(w); y=w[-1]; n+=1
        if n<20: continue
        a,ex,v=decide(us,y,0)
        if a: tab[n//30*30]['닫힘']+=1; continue
        b,_,v2=decide(us,y,1); tab[n//30*30]['새 정리' if b else '못 정함']+=1; tab[n//30*30]['영역']+=len(region(ex,v,y))
    for k in sorted(tab): t=tab[k]; print(k,'수쯤',{x:t[x] for x in t if x!='영역'},'닫힘 뒤 남은 글자 평균 %.0f'%(t['영역']/max(1,t['새 정리']+t['못 정함'])))

"""dag.py : 되돌아가는 단어를 모두 뺀 판(회문은 남김). 글자를 한 줄로 세우고 거꾸로 가는 단어를 뺀다. 뺄 단어가 적어지게 국소 탐색으로 순서를 고른다"""
import random,collections,sys,time
me='/tmp/claude-0/s/277957607726/scratchpad/indep/me/'; W=[w.split()[0] for w in open(me+'dict.txt') if w.strip()]
def conv(c):
    k=ord(c)-0xAC00
    if not 0<=k<11172: return c
    a,b,t=k//588,k%588//28,k%28
    if a==5: a=2 if b in(0,1,8,11,13,18) else 11 if b in(2,6,7,12,17,20) else a
    elif a==2 and b in(6,12,17,20): a=11
    return chr(0xAC00+a*588+b*28+t)
def board(rem):
    w=[x for x in W if x not in rem]; L=sorted({x[0] for x in w}|{x[-1] for x in w}); src=collections.defaultdict(list)
    for l in L:
        for s in {l,conv(l)}: src[s].append(l)
    return w,L,src
def scc(n,A):
    sys.setrecursionlimit(10000); idx={};low={};st=[];on=set();R=[]
    def go(v):
        idx[v]=low[v]=len(idx); st.append(v); on.add(v)
        for u in A[v]:
            if u not in idx: go(u); low[v]=min(low[v],low[u])
            elif u in on: low[v]=min(low[v],idx[u])
        if low[v]==idx[v]:
            c=[]
            while True:
                u=st.pop(); on.discard(u); c.append(u)
                if u==v: break
            R.append(c)
    for v in range(n):
        if v not in idx: go(v)
    return sorted(R,key=len,reverse=True)
def run(rem,secs,seed,known=None,name=''):
    w,L,src=board(rem); ix={l:i for i,l in enumerate(L)}; n=len(L); E=[]; M=[[0]*n for _ in L]
    for x in w:
        e=ix[x[-1]]; ss=[ix[l] for l in src[x[0]] if ix[l]!=e]; E.append((ss,e))
        for s in ss: M[s][e]+=1
    A=[[j for j in range(n) if M[i][j]] for i in range(n)]; C=scc(n,A); rnd=random.Random(seed); t=time.time(); best=None; res=[]
    while time.time()-t<secs:
        o=list(range(n)); rnd.shuffle(o); imp=True
        while imp:
            imp=False; q=list(range(n)); rnd.shuffle(q)
            for v in q:
                p=o.index(v); o.pop(p); Mv=M[v]; d=sum(M[u][v]*0 for u in o); cur=sum(M[u][v] for u in o); b=cur; bp=[0]       # 맨 앞: 들어오는 것이 모두 거꾸로
                for k,u in enumerate(o):
                    cur+=Mv[u]-M[u][v]
                    if cur<b: b=cur; bp=[k+1]
                    elif cur==b: bp.append(k+1)
                old=sum(M[u][v] for u in o[p:])+sum(Mv[u] for u in o[:p])
                np_=rnd.choice(bp) if b<old or rnd.random()<.3 else p
                if b<old: imp=True
                o.insert(np_,v)
        pos={v:i for i,v in enumerate(o)}; cut=[x for x,(ss,e) in zip(w,E) if any(pos[s]>pos[e] for s in ss)]; cs=set(cut); val=[None]*n; out=collections.defaultdict(set); sl=collections.Counter()
        for x,(ss,e) in zip(w,E):
            if x in cs: continue
            for s in ss: out[s].add(e)
            if e in [ix[l] for l in src[x[0]]]: sl[e]+=1
        for v in reversed(o): val[v]= any(val[u] is False for u in out[v]) or sl[v]%2==1
        r=dict(cut=len(cut),words=cut,val={L[v]:val[v] for v in range(n)}); res.append(r)
        if best is None or r['cut']<best['cut']: best=r
    print('==',name,'단어',len(w),'글자',n,'서로 오가는 가장 큰 덩어리',[len(c) for c in C[:3]],'시도',len(res)); res.sort(key=lambda r:r['cut']); print('뺀 단어 수 가장 적은 것',[r['cut'] for r in res[:6]])
    c=collections.Counter(x[-1] for x in best['words']); print('뺀 단어의 끝 글자',c.most_common(14))
    if known:
        g=[sum(r['val'][k]==v for k,v in known.items() if k in r['val']) for r in res]; m=sum(k in best['val'] for k in known); print('확인된 답과 같은 글자: 가장 적게 뺀 것',g[0],'/',m,'위 20개 평균',sum(g[:20])/len(g[:20]),'최고',max(g),'많은 쪽으로 찍기',max(sum(known.values()),len(known)-sum(known.values())))
        maj=collections.Counter(); 
        for r in res[:21]:
            for k in known: maj[k]+=r['val'].get(k,False)
        q=min(21,len(res)); print('21개가 모두 같은 답을 낸 글자',sum(maj[k] in(0,q) for k in known),'그중 맞은 것',sum((maj[k]==q)==known[k] for k in known if maj[k] in(0,q)))
    if '면' in L: print('면을 받은 쪽(위 30개 판에서 승)',sum(r['val']['면'] for r in res[:30]),'/',len(res[:30]))
    return res
if __name__=='__main__':
    Q=[l.split() for l in open('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-23_study/loop/certs/nx_e.q')]; base=set.intersection(*[set(q[2:]) for q in Q]); kn={q[0]:q[1]=='W' for q in Q}; print('E판에서 뺀 단어',len(base),'답',len(kn),sum(kn.values()),{len(q)-2 for q in Q})
    if sys.argv[1]=='E': run(base,35,1,kn,'E판')
    else: run(set(),35,1,None,'온전한 구없샘')

import random
class Walk:
    """두 겹 풀기: 위층은 자리 나무(아랫단 S의 답을 길잡이로), 잎은 풀이기가 leafT초씩. 이기려는 쪽 B가 정말 이기는지만 증명한다. 위층에서 '증명됨'은 잎의 풀이기 답을 규칙대로 모은 것."""
    INF=10**9
    def __init__(s,S,T,used,y,want,leaf):
        s.T=u0+T; s.S=[w for w in S if w not in T]; s.leaf=leaf; s.D={}; s.lk=threading.RLock(); s.conf=[]; s.rng=random.Random(1); s.nq=0; s.root=s.node(frozenset(used),y,want=='W'); s.by=collections.defaultdict(list)
        for g in B.g:
            for x in acc[g[0]]: s.by[x].append(g)
    def node(s,X,y,b):
        k=(X,y)
        if k not in s.D: s.D[k]=dict(X=X,y=y,b=b,pn=1 if b else 2,kids=None,par=set(),busy=0,tries=0,how='')
        return k
    def ask(s,j,X,y,t,S=False): s.nq+=1; return one(j,s.T+[w for w in s.S if S and w not in X]+sorted(X),y,t)
    def val(s,k,r,how):
        d=s.D[k]
        if r=='?': return
        d['how']=how; s.setpn(k,0 if (r=='W')==d['b'] else s.INF)
    def calc(s,d):
        if d['b']: return min([0 if s.D[c]['pn']==0 else min(s.INF,s.D[c]['pn']+p) for c,p in d['kids']] or [s.INF])
        t=sum(s.D[c]['pn'] for c,p in d['kids']); return min(t,s.INF)
    def setpn(s,k,v):
        d=s.D[k]
        if d['pn']==v or d['pn'] in (0,s.INF): return
        d['pn']=v
        for q in list(d['par']):
            e=s.D[q]
            if e['kids'] is not None and e['pn'] not in (0,s.INF):
                n=s.calc(e)
                if n!=e['pn']:
                    if n in (0,s.INF): e['how']='모음'; s.conf.append(q)
                    s.setpn(q,n)
    def expand(s,j,k):
        d=s.D[k]; X,y=d['X'],d['y']; ch=[]
        for g in s.by[y]:
            w=[x for x in g if x not in X and x not in s.T]
            if not w: continue
            V=X|{w[0]}; z=w[0][-1]
            if d['b']:
                r=s.ask(j,V,z,.15,True); p={'L':0,'?':6,'W':200}[r]; q='?' if p==200 else s.ask(j,V,z,.05)
            else: p=0; q=s.ask(j,V,z,.05)
            ch.append((V,z,p,q))
            if q=='L': # 바로 이김
                with s.lk: s.val(k,'W','수 '+w[0])
                return
        with s.lk:
            ks=[]
            for V,z,p,q in ch:
                if q=='W': continue
                c=s.node(V,z,not d['b']); s.D[c]['par'].add(k); ks.append((c,p))
            d['kids']=ks; n=s.calc(d)
            if n in (0,s.INF): d['how']='모음'; s.conf.append(k)
            s.setpn(k,n)
    def pick(s,j):
        k=s.root; path=[k]
        while s.D[k]['kids'] is not None:
            L=[(c,p) for c,p in s.D[k]['kids'] if s.D[c]['pn'] not in (0,s.INF)]
            if not L: return None
            if s.D[k]['b']: k=min(L,key=lambda c:(s.D[c[0]]['pn']+c[1]+4*s.D[c[0]]['busy'],s.rng.random()))[0]
            else:
                F=[c for c in L if not s.D[c[0]]['busy']] or L; f=lambda c:(s.D[c[0]]['pn'],s.rng.random()); k=(max(F,key=f) if j%3==0 else min(F,key=f) if j%3==1 else s.rng.choice(F))[0]
            path.append(k)
        return None if s.D[k]['busy'] else path
    def run(s,TT):
        end=time.time()+TT; t0=time.time()
        def work(j):
            while time.time()<end and s.D[s.root]['pn'] not in (0,s.INF):
                with s.lk:
                    q=s.conf.pop() if s.conf else None; path=None if q else s.pick(j)
                    if path: 
                        for c in path: s.D[c]['busy']+=1
                if q: s.ask(j,q[0],q[1],1.0); continue
                if not path: time.sleep(.05); continue
                k=path[-1]; d=s.D[k]; r=s.ask(j,d['X'],d['y'],min(s.leaf,max(.1,end-time.time())))
                if r!='?':
                    with s.lk: s.val(k,r,'풀이')
                else: s.expand(j,k)
                with s.lk:
                    for c in path: s.D[c]['busy']-=1
        th=[threading.Thread(target=work,args=(j,)) for j in range(N)]; [t.start() for t in th]; nx=t0+20
        while any(t.is_alive() for t in th):
            time.sleep(.5)
            if time.time()>nx: nx+=max(20,TT/30); s.show(t0)
        s.show(t0); return s.D[s.root]['pn']
    def show(s,t0):
        with s.lk:
            v=[d['pn'] for d in s.D.values()]; lf=collections.Counter(d['y'] for d in s.D.values() if d['kids'] is None and d['pn'] not in (0,s.INF)); k=s.root; l=[]
            while s.D[k]['kids']:
                L=[(c,p) for c,p in s.D[k]['kids'] if s.D[c]['pn'] not in (0,s.INF)]
                if not L: break
                c=(min if s.D[k]['b'] else max)(L,key=lambda c:s.D[c[0]]['pn']+c[1])[0]; l.append(f"{next(iter(c[0]-k[0]))}{s.D[c]['pn']}"); k=c
            P('   걷기 %.0f초'%(time.time()-t0),'자리',len(v),'증명',v.count(0),'반대',v.count(s.INF),'남은 잎',sum(lf.values()),' '.join(f'{a}{b}' for a,b in lf.most_common(12)),'뿌리수',s.D[s.root]['pn'],'물음',s.nq,'줄',' '.join(l[:14]),'메모리 %.1fG'%mem())

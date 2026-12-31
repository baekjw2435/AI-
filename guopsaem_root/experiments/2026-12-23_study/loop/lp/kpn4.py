"""kpn.py 이름 바탕 길목 초 : 열쇠 말 사다리를 증명수 탐색으로 돌린다(일꾼 여럿). 마디는 '이 자리의 답이 want 인가'. 마디를 펼치면 열쇠 말(또는 말 묶음) G 를 뺀 판의 증명을 온전한 판에 옮겨 걸어, G 의 말이 쓰이는 곳만 숙제로 단다.
마디의 값 = 갈래(열쇠)마다 숙제 값의 합 가운데 가장 작은 것. 값이 가장 작은 쪽의 잎부터 펼친다. 열쇠가 하나도 없으면 답을 하나씩 펼친다. 반대 답이 나온 숙제가 있는 갈래는 버린다.
환경 LN PT W(일꾼 수) RA KM LG(중간 보고 초)"""
import sys,threading; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; src_=open('lp/amp3.py').read(); exec(src_[:src_.index("if __name__=='__main__':")])
E_=os.environ.get; LM=float(LM); PT=float(E_('PT','50')); NW=int(E_('W','3')); KM=int(E_('KM','9')); RA=float(E_('RA','1')); LG=float(E_('LG','60')); sys.setrecursionlimit(10**5); threading.stack_size(64<<20); INF=10**9
NRO='PNS 0;NEAR 1'; NRZ='NEAR 0;PNS 1;DN 100000000;NDN 100000000;MOB 2;EPS 1.6'
hub={ix[c] for c in '면쟁락틀객급탁첩름억겅칭벚긍휼균궤뻑웅형팡' if c in ix}; GL=[e.gi[t] for t in E_('KW','뻑하면,첩첩,첩혈쌍웅,늠균,겅겅,쟁첩,면쟁,면긍,휼방지쟁,틀기름,형성면,궤팡,톤팡질팡,팡청현,면역첩,형애긍,급등락,첩섭,탁자볼락,균탁,긍휼,쟁형,웅기탁,현벽,락톤').split(',')][:26 if int(E_('GLX','0')) else 11]; KC=collections.Counter(); PEEK=int(E_('PEEK','0')); ORD=E_('ORD','max'); P2=[g for g in range(N) if to[g] in hub and any(m in hub for m in src[g])]
st=collections.Counter(); TT={}; T0=time.time(); lk=threading.RLock(); learn=[]; key=lambda y,b:(y,tuple(sorted(b))); over=lambda: time.time()-T0>PT or done[0]; done=[0]
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
class Ses:
    def __init__(s,i):
        s.i=i; s.nl=0; D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}_{i}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg'); s.w=open(D+'i','w'); s.r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); s.r.readline(); time.sleep(.3); s.base=[l.split()[-1] for l in open(f'lp/{A}.hlog').read()[-200000:].split('\n') if '살펴보기 K' in l][-1]
    def raw(s,y,v,sec,near=1):
        for q in (NRO if near else NRZ).split(';'): s.w.write('-20 '+q+'\n')
        s.w.write(f"-60 {y} {len(v)} {' '.join(map(str,v))} 0 {sec} 20000\n"); s.w.flush(); q=s.r.readline().split(); s.last=q; st['물음']+=1; return q[0] if q else '!'
    def export(s,f):      # 방금 답한 상자와 그 증명을 적어 낸다
        s.w.write(f'-71 {f} {s.base} 1 {s.last[2]}\n'); s.w.flush(); return s.r.readline().strip()
    def ak(s,y,b,l=None):
        k=key(y,b); v=TT.get(k)
        if v: return v
        q=s.raw(y,b,l or LM)
        if q in 'LW': TT[k]=q
        return q
    def catch(s):      # 다른 일꾼이 푼 마디를 내 상자로도 만들어 둔다
        m=0
        while s.nl<len(learn) and m<4: i,y,b=learn[s.nl]; s.nl+=1; i!=s.i and s.raw(y,b,.3); m+=1
    def peek(s,y,b,want):
        a=np.array(cap); np.subtract.at(a,b,1); p=c=0
        for h in GL[:14]:
            if a[h]<=0: continue
            q=s.ak(y,b+[h]*int(a[h]),.04)
            if q==want: p+=1
            elif q in 'LW': c+=1
        return 1.+4.*c/(p+c+.5)+2.*(p==0)
    def walk(s,y,b,want,G,lim=12,tm=5):
        memo={}; t0=time.time(); a=np.array(cap); np.subtract.at(a,b,1); GG=[g for g in G for _ in range(int(a[g]))]; GS=set(G)
        def rest(b2):      # b2 를 쓰고 남은 G 의 말
            c=collections.Counter(b2); c.subtract(b); return [g for g in GS for _ in range(int(a[g])-c.get(g,0))]
        def f(y,b,want):
            k=key(y,b)
            if k in memo: return memo[k]
            q=s.ak(y,b)
            if q in 'LW': memo[k]={} if q==want else None; return memo[k]
            if time.time()-t0>tm: return {k:(y,b,want)}
            K=kids(y,b); memo[k]={k:(y,b,want)}
            if want=='W':
                best=None; c=[h for h in K if h not in GS and s.ak(to[h],b+[h]+GG)=='L']; c.sort(key=lambda h:len(kids(to[h],b+[h])))
                for g in K:
                    if g in GS:
                        q=s.ak(to[g],b+[g])
                        if q=='L': memo[k]={}; return memo[k]
                        if q!='W': best={key(to[g],b+[g]):(to[g],b+[g],'L')}
                for h in c[:3]:
                    r_=f(to[h],b+[h],'L')
                    if r_ is not None and (best is None or len(r_)<len(best)): best=r_
                    if best is not None and not best: break
                if best is None and not c: best={k:(y,b,want)}
                memo[k]=best; return best
            t_={}
            for h in K:
                if h in GS:
                    q=s.ak(to[h],b+[h])
                    if q=='L': memo[k]=None; return None
                    if q!='W': t_[key(to[h],b+[h])]=(to[h],b+[h],'W')
                    continue
                r_=f(to[h],b+[h],'W')
                if r_ is None: memo[k]=None; return None
                t_.update(r_)
                if len(t_)>lim: break
            memo[k]=t_; return t_
        return f(y,b,want)
    def keysets(s,y,b,want,hint):
        a=np.array(cap); np.subtract.at(a,b,1); full=lambda G:b+[g for g in G for _ in range(int(a[g]))]; P=[h for h in dict.fromkeys(hint+GL) if a[h]>0]; r_=[(h,) for h in P if s.ak(y,full([h]),.06)==want]
        r_.sort(key=lambda G:-KC[G[0]])
        if r_: return r_
        for pool in (P,[g for g in P2 if a[g]>0]):      # 하나로 안 되면 묶음: 모두 뺀 판이 풀리면 하나씩 되돌려 꼭 필요한 것만 남긴다
            if not pool or s.ak(y,full(pool),.4)!=want: continue
            for rev in (0,1):
                G=list(pool); i=0; od=list(G) if rev else list(reversed(G))
                for h in od:
                    if over(): break
                    q=[z for z in G if z!=h]
                    if q and s.ak(y,full(q),.06)==want: G=q
                if len(G)<len(pool) or len(G)<=4: r_.append(tuple(sorted(G)))
            if r_: return list(dict.fromkeys(r_))
        return r_
class Nd: __slots__=('y','b','want','alt','par','v','dep','busy','c','nm','hint','sub','ff')   # c: 값(풀림 0, 안 됨 INF), v: 1 풀림 0 반대 None
import pickle; TF=E_('TT',f'lp/{A}.kpntt')
def load():
    if os.path.exists(TF): TT.update(pickle.load(open(TF,'rb'))); print('이어 쓰는 답',len(TT),flush=True)
    if os.path.exists(TF+'.l'): learn.extend((-1,y,b) for y,b in pickle.load(open(TF+'.l','rb'))); print('다시 만들 상자',len(learn),flush=True)
def save():      # 다른 실행이 그동안 적어 둔 답과 합쳐 적는다
    with lk: d=dict(TT)
    if os.path.exists(TF): q=pickle.load(open(TF,'rb')); q.update(d); d=q
    pickle.dump(d,open(f'{TF}.{os.getpid()}','wb'),4); os.replace(f'{TF}.{os.getpid()}',TF)
    o_=pickle.load(open(TF+'.l','rb')) if os.path.exists(TF+'.l') else []; sn={key(y,b) for y,b in o_}; o_+=[(y,b) for i,y,b in learn if key(y,b) not in sn and not sn.add(key(y,b))]; pickle.dump(o_,open(f'{TF}.l{os.getpid()}','wb'),4); os.replace(f'{TF}.l{os.getpid()}',TF+'.l')
DC=float(E_('DC','5')); LP=len(pre)
def lc(b): return max(.15,2.**((66-(len(b)-LP))/DC)) if DC else 1.      # 깊은 숙제일수록 싸다: 쓴 말이 DC 개 늘 때마다 값이 절반
ND={}
def nd(y,b,want,dep,par,nmz,hint):
    k=(key(y,b),want); n=ND.get(k)
    if n is None: n=Nd(); n.y=y; n.b=b; n.want=want; n.alt=None; n.par=[]; n.v=None; n.dep=dep; n.busy=False; n.c=lc(b); n.nm=nmz; n.hint=hint; n.ff=False; ND[k]=n; q=TT.get(k[0]); q and setv(n,q==want)
    if par is not None and par not in n.par: n.par.append(par)
    return n
def setv(n,ok): n.v=1 if ok else 0; n.c=0. if ok else INF
def up(n,s=None):
    """값을 다시 셈하고 위로 올린다"""
    q=[n]
    while q:
        n=q.pop()
        if n.alt is None or n.v is not None: pass
        else:
            n.alt=[(G,ch) for G,ch in n.alt if all(c.v!=0 for c in ch)]; o_=n.c
            if any(all(c.v==1 for c in ch) for G,ch in n.alt): setv(n,True); TT[key(n.y,n.b)]=n.want; st['풀린 마디']+=1; learn.append((-1,n.y,n.b)); n.dep<=6 and print('  '*n.dep+'!!',n.nm,Sy[n.y],'=',n.want,f'{time.time()-T0:.0f}초',flush=True)
            elif n.alt: n.c=min(sum(c.c for c in ch)+(.05*(len(ch)-1)+.02*len(G)) for G,ch in n.alt)
            elif not n.ff: n.alt=None; n.ff=True; n.c=3.*lc(n.b)      # 열쇠가 다 막혔다: 다음에는 답을 하나씩 펼친다
            else: setv(n,False); TT[key(n.y,n.b)]='L' if n.want=='W' else 'W'; st['반대로 정해진 마디']+=1
            if n.c==o_ and n.v is None: continue
        for p in n.par: q.append(p)
def pick(root):
    n=root
    while True:
        if n.alt is None: return None if n.busy or n.v is not None else n
        best=None
        for G,ch in n.alt:
            o_=[c for c in ch if c.v is None]; v=sum(c.c for c in ch)*(1+.5*sum(bool(c.busy) for c in o_))
            if o_ and (best is None or v<best[0]): best=(v,o_)
        if best is None: return None
        o_=[c for c in best[1] if not (c.alt is None and c.busy)]
        if not o_: return None
        n=(max if ORD=='max' else min)(o_,key=lambda c:(c.c*(1+random.random()*.2)))      # 숙제는 모두 풀어야 하므로 비싼 것부터(안 되면 빨리 안다)
import random
def expand(s,n):
    b,y,want=n.b,n.y,n.want; q=s.ak(y,b,RA)
    if q in 'LW':
        with lk: setv(n,q==want); st['바로 풀린 숙제' if q==want else '반대인 숙제']+=1; q==want and learn.append((s.i,y,b))
        return
    al=[]; h_=n.hint
    if not n.ff:
        K=s.keysets(y,b,want,n.hint); h_=list(dict.fromkeys([g for G in K for g in G]+n.hint))[:16]
        for G in K[:KM]:
            if over(): return
            o_=s.walk(y,b,want,G)
            if o_ is None: st['안 되는 열쇠']+=1; KC[G[0]]-=.25; continue
            if key(y,b) in o_: st['제자리 열쇠']+=1; continue
            al.append((G,o_)); KC[G[0]]+=1
            if len(o_)<=1: break
        st['열쇠로 펼침' if al else '열쇠 없음']+=1
    if not al:      # 답을 하나씩: 이겨야 하면 답마다 갈래 하나, 져야 하면 모든 답이 한 갈래의 숙제
        o_={h:s.ak(to[h],b+[h],.3) for h in kids(y,b)}; st['답으로 펼침']+=1
        if want=='W': al=[((),{key(to[h],b+[h]):(to[h],b+[h],'L')}) for h,q in o_.items() if q!='W']
        else: al=[] if any(q=='L' for q in o_.values()) else [((),{key(to[h],b+[h]):(to[h],b+[h],'W') for h,q in o_.items() if q!='W'})]
        n.ff=True
    pk={}
    for G,o_ in al:
        for k2,(y2,b2,w2) in o_.items():
            if PEEK and (k2,w2) not in pk and (k2,w2) not in ND and not over(): pk[k2,w2]=s.peek(y2,b2,w2)
    with lk:
        new=[k2 for k2 in pk if k2 not in ND]
        n.alt=[(G,[nd(y2,b2,w2,n.dep+1,n,' '.join(nm(h) for h in b2[len(b):]),h_) for y2,b2,w2 in o_.values()]) for G,o_ in al]
        for k2 in new:
            if k2 in ND and ND[k2].v is None and ND[k2].alt is None: ND[k2].c=pk[k2]
        if n.dep<=int(E_('SH','5')): print('  '*n.dep+f"{n.nm} {Sy[y]} {want}?",'| 갈래',[('+'.join(nm(g) for g in G) or '답',len(ch)) for G,ch in n.alt][:6],f'{time.time()-T0:.0f}초',flush=True)
def work(i):
    s=Ses2[i]
    while not over() and root.v is None:
        with lk:
            n=pick(root)
            if n is not None: n.busy=True
        if n is None: time.sleep(.05); st['빈손']+=1; continue
        s.catch(); expand(s,n)
        with lk: n.busy=False; up(n); 
        if root.v is not None: done[0]=1
if __name__=='__main__':
    x=int(NM); L_=[e.gi[t] for t in E_('LN','').split(',') if t]; b=pre+[int(t) for t in path(x)]+L_; y=to[L_[-1]] if L_ else int(Y[x]); want='W' if bool(R[x])==(len(L_)%2==0) else 'L'
    Ses2=[]
    for i in range(NW): Ses2.append(Ses(i)); i<NW-1 and time.sleep(6)
    load(); T0=time.time(); root=nd(y,b,want,0,None,'',[]); print(x,'깊이',len(b)-len(pre),'일꾼',NW,flush=True); th=[threading.Thread(target=work,args=(i,),daemon=True) for i in range(NW)]; [t.start() for t in th]; nx=LG
    while any(t.is_alive() for t in th):
        time.sleep(.5)
        if time.time()-T0>nx: nx+=LG; save(); print(f'--- {time.time()-T0:.0f}초 뿌리 값 {root.c:.1f} 마디 {len(ND)} 산 잎 {sum(n.alt is None and n.v is None for n in ND.values())} 가장 깊은 {max(n.dep for n in ND.values())}',dict(st),flush=True)
        if time.time()-T0>PT+30: break
    print(x,'답',{1:want,0:'반대',None:'모름'}[root.v],f'값 {root.c:.1f} 마디 {len(ND)}',dict(st),f'{time.time()-T0:.0f}초',flush=True)
    save(); pickle.dump([(n.y,n.b,n.want,n.dep,n.nm) for n in ND.values() if n.alt is None and n.v is None],open(f'{TF}.leaf','wb'),4)
    if root.v==1:
        for s in Ses2:
            while s.nl<len(learn): s.catch()
            q=s.raw(y,b,20); print('  다시 물어 상자로:',q,s.last[:4],flush=True)
            if q in 'LW': f=os.path.abspath(f'lp/{A}.kpnbox{x}'); print('  상자 내보내기',f,s.base,s.export(f),flush=True); break
    for s in Ses2: s.w.close()

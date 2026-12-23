"""상주 계단(여럿이 나눠 풀기): 풀이기 N개가 배운 상자를 공유한다. 명령은 lp/이름.cmd
 st 뺀단어,..|- 총초 목표비율 [저장이름]  : 짧은 바퀴 두 번 → 목표 셋을 다 같이 집중 → 나머지
 q 초 쓴단어,..>글자 ...                 : 한 물음씩 모두가 집중
 w 총초 잎초 아랫단뺀단어 이단뺀단어 쓴단어,..>글자 W|L : 두 겹 풀기(Walk)
 save 이름                              : 지금까지 q로 푼 것 증명서 저장
psrv3.py 이름 N LIVE tt 바탕(%첫단어꼴,단어..|-) [옵션]   줄인 판(eng.py) 사용"""
import sys,time,os,json,subprocess,threading,queue; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc
name,N,live,tt=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); xo=sys.argv[6] if len(sys.argv)>6 else ''; from eng import Eng
for j in range(8):
    try: os.remove(f'/dev/shm/{name}.{j}')
    except OSError: pass
def exp(a,u0=NM+G):
    L=[w for w in a.split(',') if w and w!='-']
    if L and L[0][0]=='%': keep={'면'+x for x in L[0][1:].split('.') if x}; assert all(w in FW for w in keep),keep; return [w for w in FW if w not in keep]+L[1:]
    return u0+L
u0=exp(sys.argv[5]); E=[]
class K: pass
for j in range(N):
    C=K(); C.nb=0; C.L=Eng(u0,os.environ.get('EXEP','./lp/coreP2'),tt=tt,opts=f'LIVE {live};NOISE {3+2*j};SEED {j+1};'+xo,env=dict(PARNAME=name,PARID=str(j),PARN=str(N+1),XMIN=os.environ.get('XMIN','8'))); E.append(C)
B=E[0].L; o=collections.Counter(y for w in WW if w not in set(u0) for y in acc[w]); T0=time.time(); TG=['늠름','첩첩','객객']; SOL={}  # (쓴단어집합,글자)->(결과,일꾼,id,쓴단어)
def P(*a): print('%6.0f'%(time.time()-T0),*a,flush=True)
def mem(): 
    t=0
    for C in E:
        try: t+=int([l for l in open(f'/proc/{C.L.p.pid}/status') if l.startswith('VmRSS')][0].split()[1])
        except Exception: pass
    return t/2**20
def one(j,U,y,t):
    C=E[j]; C.L.sett(t); r=C.L.ask2(U,y); k=(frozenset(U),y)
    if r!='?' and k not in SOL: SOL[k]=(r,j,C.L.id(),U)
    C.nb=C.L.nb
    return r
def team(U,y,T,slice_=6):
    k=(frozenset(U),y); end=time.time()+T; nd=[0]*N
    def run(j):
        while k not in SOL and time.time()<end: one(j,U,y,max(.1,min(slice_,end-time.time()))); nd[j]+=E[j].L.nodes
    th=[threading.Thread(target=run,args=(j,)) for j in range(N)]; [t.start() for t in th]; [t.join() for t in th]; return SOL[k][0] if k in SOL else '?',sum(nd)
def sweep(Qs,t,end):
    q=queue.Queue(); [q.put(x) for x in Qs]
    def run(j):
        while time.time()<end:
            try: U,y=q.get_nowait()
            except queue.Empty: return
            if (frozenset(U),y) not in SOL: one(j,U,y,t)
    th=[threading.Thread(target=run,args=(j,)) for j in range(N)]; [t_.start() for t_ in th]; [t_.join() for t_ in th]
def save(ks,p):
    need=[[] for _ in range(N+1)]; [need[SOL[k][1]].append(SOL[k][2]) for k in ks if SOL[k][2] is not None]; tmp=f'lp/{p}.cert.part'; SY,si,G2,add=B.frame(); ad=' '.join(add)
    if os.path.exists(tmp): os.remove(tmp)
    seen=[set() for _ in range(N+1)]; first=[True]*N; n=0; out=f'lp/{p}.cert.xz'; x=subprocess.Popen(f'xz -T1 -1 -c > {out}',shell=True,stdin=subprocess.PIPE,text=True); dead=0
    def put(gid,y,r,nn,c,kids): x.stdin.write(f"{gid} {si[y]} {r} {nn+len(add)} {c} {ad} |{kids}\n")
    for q,k in enumerate(ks):
        if SOL[k][2] is None: put(2000000000+q,k[1],int(SOL[k][0]=='W'),0,'',''); n+=1
    es=set()
    while any(need):
        if need[N]:
            st=need[N]; need[N]=[]
            while st:
                i=st.pop()
                if i in es: continue
                es.add(i); y,r,nn,c,kd=EXT[i]; put(i<<3|N,y,r,nn,c,''.join(f' {a_},{b_<<3|N}' for a_,b_ in kd)); n+=1; st+=[b_ for a_,b_ in kd]
            continue
        j=max(range(N),key=lambda i:len(need[i])); ids=[i for i in dict.fromkeys(need[j]) if i not in seen[j]]; need[j]=[]
        if not ids: continue
        seen[j].update(ids); p_=E[j].L.p; p_.stdin.write(f"-33 {tmp} {-len(ids)-1 if first[j] else len(ids)} {' '.join(map(str,ids))}\n"); p_.stdin.flush(); assert p_.stdout.readline().strip()=='D'; first[j]=False
        for l in open(tmp):
            if l.startswith('DEAD'): dead+=1; continue
            if l.startswith('IMP'):
                g=int(l.split()[1]); need[g&7].append(g>>3); continue
            a,b=l.rstrip('\n').split('|'); h=a.split(' ',4); n+=1; put(h[0],B.S[int(h[1])],h[2],int(h[3]),h[4] if len(h)>4 else '',b)
            for t in b.split():
                g=int(t.split(',')[1]); i,b_=g&7,g>>3
                if i!=j and b_ not in seen[i]: need[i].append(b_)
        os.remove(tmp)
    x.stdin.close(); x.wait(); open(f'lp/{p}.grp','w').write('\n'.join(' '.join(ws) for ws in G2)+'\n'); open(f'lp/{p}.syl','w').write(' '.join(SY)+'\n'); open(f'lp/{p}.q','w').write('\n'.join(f"{k[1]} {SOL[k][0]} {' '.join(SOL[k][3])}" for k in ks)+'\n'); P('저장',p,'상자',n,'끊긴 것',dead,'크기 %dM'%(os.path.getsize(out)>>20))
import mmap,struct,lzma
EXT={}; EO=[0]; EM=[None]  # 불러온 상자: 번호 -> (글자,결과,조건 수,조건,[(묶음,번호)])
def load(nm):
    """저장된 증명서의 상자를 N번 일꾼이 나눠 준 것처럼 모두에게 준다. 증명서의 바탕(이미 쓴 단어)이 이 서버의 바탕에 들어 있어야 한다."""
    if EM[0] is None:
        f=f'/dev/shm/{name}.{N}'
        while not os.path.exists(f) or os.path.getsize(f)<64: time.sleep(.1)
        EM[0]=mmap.mmap(os.open(f,os.O_RDWR),0)
    m=EM[0]; e=B; Gp=[l.split() for l in open(f'lp/{nm}.grp')]; SYp=open(f'lp/{nm}.syl').read().split(); supg={(tuple(acc[w]),w[-1]) for w in e.sup.values()}; T=[]
    for ws in Gp:
        al=[w for w in ws if w not in e.b]; k=(tuple(acc[ws[0]]),ws[0][-1])
        if not al: T.append(('0',0,0))                                  # 이 판에는 남은 것이 없다
        elif al[0] in e.gi and sorted(e.g[e.gi[al[0]]])==sorted(al): T.append(('g',e.gi[al[0]],len(al)))
        elif al[0] not in e.gi: T.append(('s',k in supg,len(al)))       # 닫힘으로 정해진 쪽 단어
        else: T.append(('x',0,0))
    idm={}; rows=[]; bad=0; off=max(EXT,default=0)+1
    for l in lzma.open(f'lp/{nm}.cert.xz','rt'):
        h,kd=l.rstrip('\n').split('|',1); f=h.split(); y=SYp[int(f[1])]; cs=[]; ok=y in e.ix and int(f[0])<2000000000
        for c in f[4:] if ok else ():
            g,lb,ub=map(int,c.split(',')); t,i,n=T[g]
            if t=='0': ok=lb==0
            elif t=='g':
                if lb>n: ok=False
                elif lb or 0<=ub<n: cs.append((i,lb,-1 if ub<0 or ub>=n else ub))
            elif t=='s': ok=ub<0 and (lb==0 or (i and lb==1))
            else: ok=False
            if not ok: break
        if not ok: bad+=1; continue
        idm[int(f[0])]=off+len(rows); rows.append((y,int(f[2]),cs,[tuple(map(int,t.split(','))) for t in kd.split()]))
    # 근거가 빠진 상자는 쓰지 않는다(되풀이해서 지운다). 이 판에 없는 단어로 가는 근거는 필요 없다
    keep=[True]*len(rows); kid=[]
    for y,r,cs,k in rows: kid.append([(T[a][1],idm.get(b)) for a,b in k if T[a][0]=='g'] if all(T[a][0] in 'g0' for a,b in k) else None)
    ch=True
    while ch:
        ch=False
        for i,k in enumerate(kid):
            if keep[i] and (k is None or any(b is None or not keep[b-off] for a,b in k) or (rows[i][1]==1 and not k and rows[i][3])): keep[i]=False; ch=True
    o=EO[0]; buf=[]; n=0
    for i,(y,r,cs,_) in enumerate(rows):
        if not keep[i]: continue
        EXT[off+i]=(y,r,len(cs),' '.join('%d,%d,%d'%c for c in cs),kid[i]); buf+=[off+i,e.ix[y]|r<<16,len(cs)]+[g|lb<<16|(255 if ub<0 else ub)<<24 for g,lb,ub in cs]; n+=1
    b=struct.pack('<%dI'%len(buf),*buf); m[64+4*o:64+4*o+len(b)]=b; EO[0]=o+len(buf); m[0:8]=struct.pack('<Q',EO[0]); return n,bad+keep.count(False)
def trim(ks,tg):
    """푼 물음 ks의 증명에 쓰인 상자를 우선 남기고, 나머지는 자주 쓰인 순으로 tg개까지만 둔다(모든 일꾼)"""
    need=[[] for _ in range(N+1)]; [need[SOL[k][1]].append(SOL[k][2]) for k in ks if SOL[k][2] is not None]; tmp=f'/dev/shm/{name}.trim'; seen=[set() for _ in range(N+1)]; first=[True]*N; nb=0
    while any(need):
        need[N]=[]
        j=max(range(N),key=lambda i:len(need[i])); ids=[i for i in dict.fromkeys(need[j]) if i not in seen[j]]; need[j]=[]
        if not ids: continue
        if os.path.exists(tmp): os.remove(tmp)
        seen[j].update(ids); p_=E[j].L.p; p_.stdin.write(f"-33 {tmp} {-len(ids)-1 if first[j] else len(ids)} {' '.join(map(str,ids))}\n"); p_.stdin.flush(); assert p_.stdout.readline().strip()=='D'; first[j]=False
        for l in open(tmp):
            if l[0]=='D': continue
            if l[0]=='I': g=int(l.split()[1]); need[g&7].append(g>>3); continue
            nb+=1
            for t in l.rstrip('\n').split('|')[1].split():
                g=int(t.split(',')[1]); i,b_=g&7,g>>3
                if i!=j and b_ not in seen[i]: need[i].append(b_)
    r=[]
    for j in range(N):
        p_=E[j].L.p
        if first[j]: p_.stdin.write(f'-33 {tmp} -1\n'); p_.stdin.flush(); assert p_.stdout.readline().strip()=='D'
        p_.stdin.write(f'-35 {tg}\n'); p_.stdin.flush(); r.append(p_.stdout.readline().strip())
    if os.path.exists(tmp): os.remove(tmp)
    return nb,r
def stat(U,Qs,t0,tag):
    r=[SOL.get((frozenset(U),y),'?')[0] for U,y in Qs]; tg=''.join(SOL.get((frozenset(U+[w]),w[-1]),'?')[0] for w in TG); P(tag,'%.0f초'%(time.time()-t0),'풀림 %d/%d'%(sum(x!='?' for x in r),len(r)),'승',r.count('W'),'목표(늠름 첩첩 객객)',tg,'메모리 %.1fG'%mem())
def stage(cut,T,go,nm):
    U=u0+cut; Sy=sorted({w[-1] for w in WW if w not in set(U)}&(set(B.ix)|set(B.val)),key=lambda s:(o[s],s)); Q=[(U+[w],w[-1]) for w in TG]+[(U,s) for s in Sy]; t0=time.time(); end=t0+T; un=lambda: [q for q in Q if (frozenset(q[0]),q[1]) not in SOL]; P('뺀',len(cut),','.join(cut) or '없음')
    for t in (.05,.2): sweep(un(),t,end); stat(U,Q,t0,'  바퀴 %.2f'%t)
    for w in TG:
        k=(frozenset(U+[w]),w[-1])
        if k in SOL: continue
        r,nd=team(U+[w],w[-1],min(T*.25,end-time.time())); P('  집중',w,'받는 쪽',{'W':'승','L':'패','?':'?'}[r],'노드 %dk'%(nd//1000)); 
    t=.4
    while time.time()<end and len(un())>len(Q)*(1-go): sweep(un(),t,end); stat(U,Q,t0,'  바퀴 %.2f'%t); t*=2
    P('== 뺀',','.join(cut) or '없음','| 모름',' '.join(q[1]+('*' if len(q[0])>len(U) else '') for q in un())[:300])
    if nm: json.dump({y+('*' if len(u)>len(U) else ''):SOL[frozenset(u),y][0] for u,y in Q if (frozenset(u),y) in SOL},open(f'lp/{nm}.json','w'),ensure_ascii=False); save([(frozenset(u),y) for u,y in Q if (frozenset(u),y) in SOL],nm)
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
cf=f'lp/{name}.cmd'; open(cf,'a').close(); pos=0; asked=[]
while True:
    L=open(cf).read().split('\n')[:-1]
    if pos>=len(L): time.sleep(1); continue
    c=L[pos].split(); pos+=1
    if not c: continue
    if c[0]=='quit': break
    P('>>',' '.join(c)[:200])
    if c[0]=='opt': [C.L.p.stdin.write(f'-20 {c[1]} {c[2]}\n') for C in E]
    if c[0]=='st': stage([w for w in c[1].split(',') if w and w!='-'],float(c[2]),float(c[3]),c[4] if len(c)>4 else '')
    if c[0]=='load': P('불러옴',c[1],'쓸 수 있는 상자 %d 버린 것 %d'%load(c[1]))  # load 증명서이름
    if c[0]=='trim': P('정리 증명 상자 %d 남은 것 %s'%trim(list(dict.fromkeys(asked[-int(c[1]):])),int(c[2])))  # trim 마지막몇물음 남길수
    if c[0]=='save': save(list(dict.fromkeys(asked[-int(c[2]):] if len(c)>2 else asked)),c[1])  # save 이름 [마지막 몇 물음만]
    if c[0]=='w':  # w 총초 잎초 아랫단뺀단어 이단뺀단어 쓴단어,..>글자 W|L
        a,y=c[5].split('>'); X=[w for w in a.split(',') if w]; f=lambda q:[w for w in q.split(',') if w and w!='-']; W_=Walk(f(c[3]),f(c[4]),X,y,c[6],float(c[2])); r=W_.run(float(c[1])); P('== 걷기',c[4],c[5],{0:'증명됨 '+c[6],Walk.INF:'반대로 나옴'}.get(r,'?'))
        if r==0: asked.append((frozenset(W_.T+X),y)) if (frozenset(W_.T+X),y) in SOL else P('   풀이기 상자는 아직 없음')
        json.dump([[sorted(d['X']),d['y'],int(d['b']),d['pn'],d['how'],d['tries']] for d in W_.D.values()],open(f'lp/{name}_walk.json','w'),ensure_ascii=False)
    if c[0]=='s':  # s 초 이름=쓴단어,..>글자 ... : 서로 다른 물음을 일꾼들이 나눠 한 번씩
        Q=[]; 
        for q in c[2:]: nm,z=q.split('=',1); a,y=z.split('>'); Q.append((nm,exp(a,u0),y))
        t1=time.time(); sweep([(U,y) for _,U,y in Q],float(c[1]),time.time()+1e9); P('훑기 %.0f초'%(time.time()-t1),' '.join(nm+SOL.get((frozenset(U),y),'?')[0] for nm,U,y in Q),'메모리 %.1fG'%mem()); asked+=[(frozenset(U),y) for nm,U,y in Q if (frozenset(U),y) in SOL]
    if c[0]=='cl':  # cl 총초 짧은초 걷기초 시작모임(.로 이음) : 처음 판 첫 단어 사다리. 쉬운 것부터 하나씩 더한다
        AL=[w[1:] for w in FW]; A=c[4].split('.'); t9=time.time()+float(c[1]); RM=lambda al: ['면'+x for x in AL if x not in al]; sec=float(c[2])
        while len(A)<len(AL) and time.time()<t9:
            C_=[x for x in AL if x not in A]; tm={}
            def try_(x):
                U=u0+RM(A+[x]); k=(frozenset(U),'면')
                return SOL.get(k,'?')[0]
            sweep([(u0+RM(A+[x]),'면') for x in C_],sec,t9); ok=[x for x in C_ if try_(x)!='?']; P('훑기 사다리',len(A),'개 + 하나:',' '.join(x+try_(x) for x in C_),'메모리 %.1fG'%mem())
            if not ok:
                for x in C_:
                    if time.time()>t9: break
                    W_=Walk(RM(A),RM(A+[x]),[],'면','L',1.5); r=W_.run(min(float(c[3]),max(1,t9-time.time())))
                    if r==0: r2,_=team(u0+RM(A+[x]),'면',20); P('== 걷기',len(A)+1,'개','+'+x,'증명됨 L','상자',r2); ok=[x]; break
                    P('== 걷기',len(A)+1,'개','+'+x,'?')
                if not ok: sec*=2; 
            for x in ok[:1]:
                if try_(x)=='W': P('== 반대로 나옴! 받는 쪽 승:',A+[x]); C_=[]; t9=0; break
                A=A+[x]; asked.append((frozenset(u0+RM(A)),'면')); P('== 사다리',len(A),'개 풀림:','.'.join(A))
        P('== 사다리 끝',len(A),'개','.'.join(A))
    if c[0]=='q':
        for q in c[2:]:
            a,y=q.split('>'); U=(exp(a,u0) if not a.startswith('%') else exp(a)); t1=time.time(); r,nd=team(U,y,float(c[1])); P(q,'받는 쪽',{'W':'승','L':'패','?':'?'}[r],'%.1f초 노드 %dk'%(time.time()-t1,nd//1000),'상자',[C.nb for C in E],'메모리 %.1fG'%mem())
            if r!='?': asked.append((frozenset(U),y))
P('끝'); [C.L.p.kill() for C in E]
for j in range(8):
    try: os.remove(f'/dev/shm/{name}.{j}')
    except OSError: pass

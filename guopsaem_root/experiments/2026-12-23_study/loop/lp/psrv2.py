"""상주 계단(여럿이 나눠 풀기): 풀이기 N개가 배운 상자를 공유한다. 명령은 lp/이름.cmd
 st 뺀단어,..|- 총초 목표비율 [저장이름]  : 짧은 바퀴 두 번 → 목표 셋을 다 같이 집중 → 나머지
 q 초 쓴단어,..>글자 ...                 : 한 물음씩 모두가 집중
 save 이름                              : 지금까지 q로 푼 것 증명서 저장
psrv2.py 이름 N LIVE tt 바탕(%첫단어꼴,단어..|-) [옵션]   줄인 판(eng.py) 사용"""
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
    C=K(); C.L=Eng(u0,os.environ.get('EXEP','./lp/coreP2'),tt=tt,opts=f'LIVE {live};NOISE {3+2*j};SEED {j+1};'+xo,env=dict(PARNAME=name,PARID=str(j),PARN=str(N),XMIN=os.environ.get('XMIN','8'))); E.append(C)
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
    need=[[] for _ in E]; [need[SOL[k][1]].append(SOL[k][2]) for k in ks if SOL[k][2] is not None]; tmp=f'lp/{p}.cert.part'; SY,si,G2,add=B.frame(); ad=' '.join(add)
    if os.path.exists(tmp): os.remove(tmp)
    seen=[set() for _ in E]; first=[True]*N; n=0; out=f'lp/{p}.cert.xz'; x=subprocess.Popen(f'xz -T1 -1 -c > {out}',shell=True,stdin=subprocess.PIPE,text=True); dead=0
    def put(gid,y,r,nn,c,kids): x.stdin.write(f"{gid} {si[y]} {r} {nn+len(add)} {c} {ad} |{kids}\n")
    for q,k in enumerate(ks):
        if SOL[k][2] is None: put(2000000000+q,k[1],int(SOL[k][0]=='W'),0,'',''); n+=1
    while any(need):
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
    if c[0]=='save': save(asked,c[1])
    if c[0]=='q':
        for q in c[2:]:
            a,y=q.split('>'); U=(exp(a,u0) if not a.startswith('%') else exp(a)); t1=time.time(); r,nd=team(U,y,float(c[1])); P(q,'받는 쪽',{'W':'승','L':'패','?':'?'}[r],'%.1f초 노드 %dk'%(time.time()-t1,nd//1000),'상자',[C.nb for C in E],'메모리 %.1fG'%mem())
            if r!='?': asked.append((frozenset(U),y))
P('끝'); [C.L.p.kill() for C in E]
for j in range(8):
    try: os.remove(f'/dev/shm/{name}.{j}')
    except OSError: pass

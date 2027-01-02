"""nylite.py 이름 바탕 초 끝시각 번호 : nyleaf.py 를 가볍게 다시 쓴 것. 본 계산기의 기록을 통째로 읽지 않고(600MB, 40초 절약) 글자와 앞수만 lp/nylite.json 에서 읽는다.
갈래의 제 메모리가 차거나 끊기면 프로그램은 그대로 두고 갈래만 새로 받는다. 한 번 묻는 시간은 많아야 80초. 뉘 밑의 '마지막 한 곳' 잎(nyone.py 의 lp/이름.one)을 예상 몫·거리 비·길 성적 순서로 묻는다.
바라던 답이면 주인 뉘를 곧바로 묻고 상자를 본 계산기에 넘긴다(impk.sh). 반대 답은 작은 상자만 모아 넘긴다. 번호 1 이 25분마다 잎 목록을 새로 뽑는다"""
import sys,os,time,json,random,signal,subprocess,collections,glob
A,BN=sys.argv[1:3]; SEC=float(sys.argv[3]); END=float(sys.argv[4]); ID_=sys.argv[5]; J=json.load(open('lp/nylite.json')); Sy,pre=J['Sy'],J['pre']; rd_=random.Random(int(time.time())); CAP=float(os.environ.get('CAP','80')); M_='/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/'
for f in 'try no st pn ch'.split(): open('lp/nyleaf.'+f,'a').close()
now=lambda: time.strftime('%H:%M:%S',time.gmtime(time.time()+32400)); out=lambda *q:print(now(),*q,flush=True); w=r=None; pid=gen=base=0; BF=[]; bt=time.time()
class Cut(Exception): pass
def boom(*_): raise Cut('너무 오래')
signal.signal(signal.SIGALRM,boom)
avail=lambda: next(int(l.split()[1])//1024 for l in open('/proc/meminfo') if l.startswith('MemAvailable'))
def shut():
    global w,r
    for f in (w,r):
        try: f and f.close()
        except OSError: pass
    w=r=None
def opn():
    """본 계산기에게 갈래를 하나 받는다. 본 계산기가 정리 중이면 될 때까지 기다린다"""
    global w,r,pid,gen,base,BF
    shut(); BF=[]
    while time.time()<END and not os.path.exists('lp/nyleaf.stop'):
        if avail()<4000 or os.path.exists(f'lp/{A}.dbg') or not subprocess.run(['pgrep','-f','^python3 lp/[h]ub6.py '+A],capture_output=True).stdout: time.sleep(3); continue
        D=f'{M_}dbg_{os.getpid()}'
        for c in 'io':
            if os.path.exists(D+c): os.unlink(D+c)
            os.mkfifo(D+c)
        try:
            signal.alarm(300); t_=f'lp/{A}.dbg.{os.getpid()}'; open(t_,'w').write(f'{D}i {D}o\n'); os.replace(t_,f'lp/{A}.dbg'); w=open(D+'i','w'); r=open(D+'o'); k=r.readline().split(); signal.alarm(0)
            if len(k)<3: raise Cut('빈 갈래')
            pid=int(k[1]); base=int(k[2]); open(f'/proc/{pid}/oom_score_adj','w').write('600'); gen=int(open(f'/proc/{pid}/stat').read().rsplit(')',1)[1].split()[1]); out('갈래',pid,'본',gen,'상자',base); return True
        except (Cut,OSError,ValueError) as e: signal.alarm(0); out('갈래 못 받음',repr(e)[:60]); shut(); q_=f'lp/{A}.dbg'; (os.path.exists(q_) and D in open(q_).read() and os.unlink(q_)); time.sleep(5)
        finally:
            for c in 'io':
                if os.path.exists(D+c): os.unlink(D+c)
    return False
def say(m,lim=300):
    signal.alarm(int(lim))
    try: w.write(m+'\n'); w.flush(); q=r.readline().split()
    except OSError: q=[]
    finally: signal.alarm(0)
    if not q: raise Cut('끊김')
    return q
dirty=lambda: next(int(l.split()[1])//1024 for l in open(f'/proc/{pid}/smaps_rollup') if l.startswith('Private_Dirty'))
ask=lambda y,want,p,t: say(f"-83 {y} {want} {len(p)} {' '.join(map(str,p))} {t} 20000 100 300 0 1 0 2 0",t*2+60)
def wadd(n=40):
    for _ in range(n):
        if not os.path.exists(f'lp/{A}.add'): return True
        time.sleep(2)
    return False
def flush(force=False):
    global BF,bt
    if not BF or not (force or len(BF)>=12 or time.time()-bt>240) or not wadd(15): return
    l=[]
    for x,key,g in BF:
        f=f'{M_}{A}.nybox/kpnbox{x}'; say(f'-71 {f} {base} 1 {key}')
        if g>0 or os.path.getsize(f)<1000000: l.append(f'{f} {base}')
    BF=[]; bt=time.time()
    if l and os.path.exists(f'/proc/{gen}') and wadd(5): t_=f'lp/{A}.add.{os.getpid()}'; open(t_,'w').write('\n'.join(l)+'\n'); os.replace(t_,f'lp/{A}.add'); out('잎 넘김',len(l))
def give(x,key):
    f=f'{M_}{A}.kpnbox{x}'; z=say(f'-71 {f} {base} 1 {key}'); open(f'lp/wkx.{x}','w').write(f'상자 내보내기 {f} {base} {gen} {z} {os.path.getsize(f)//1024} KB\n'); wadd()
    return subprocess.run(['bash','lp/impk.sh',str(x),f'lp/wkx.{x}'],capture_output=True,text=True).stdout.strip()[:12]
def pick0():
    tr=collections.Counter(open('lp/nyleaf.try').read().split()); no=set(open('lp/nyleaf.no').read().split()); ok_=set(open('lp/n2.ok').read().split()); cr={l.split()[0] for l in open(f'lp/{A}.crits')}; LF=[json.loads(l) for l in open(f'lp/{A}.one')]
    PN={l.split()[0]:l.split() for l in open('lp/nyleaf.pn')}; CW=collections.Counter(); CF=collections.Counter(); PR={}; bs=set().union(*[open(f).read().split() for f in glob.glob('lp/nyleaf.busy*') if not f.endswith('busy'+ID_)])
    for l in open('lp/nyleaf.ch'): q=l.split(); CW[q[0]]+=q[1]=='1'; CF[q[0]]+=float(q[2]) if q[1]!='1' else 0
    for l in open(f'lp/{A}.nypr'): q=l.split(); PR[int(q[0])]=(int(q[1]),dict((z.split(':')[0],float(z.split(':')[1])) for z in q[2:]))
    FS={}
    if os.path.exists(f'lp/{A}.nyfs'):
        FS={l.split()[0]:float(l.split()[1]) for l in open(f'lp/{A}.nyfs')}; md=sorted(FS.values())[len(FS)//2] if FS else 0
    NL=collections.Counter(q[0] for d in LF for q in d[5] if str(d[0]) not in no); ny=Sy.index('뉘'); CW_=sum(CW.values())
    bo={q[0] for d in LF if str(d[0]) in bs for q in d[5]}; FR=[]      # 다른 일꾼이 잡은 길목
    cn=collections.Counter((q[0],q[2]) for d in LF for q in d[5] if str(d[0]) not in no); Z=[]
    LR_=collections.defaultdict(list)      # 글자·바라는 답마다 지금까지 물은 잎의 가까움 비(가운데값): 아직 안 물은 잎의 첫 점수로 쓴다
    for d in LF:
        k=PN.get(str(d[0]))
        if k and str(d[0]) not in no: LR_[d[1],d[3]].append((int(k[2])+1)/(int(k[1])+1))
        elif str(d[0]) in no: LR_[d[1],d[3]].append(0.02)
    LR_={k:(sorted(v)[len(v)//2],len(v)) for k,v in LR_.items()}
    for d in LF:
        x=str(d[0]); o_=[q for q in d[5] if str(q[0]) in cr and str(q[0]) not in ok_]
        if x in no or x in bs or not o_ or all(q[0] in bo for q in o_): continue
        p=0
        for q in o_:
            if len(q)>4 and q[4]!=ny: p+=0.2/NL[q[0]]; continue      # 뉘가 아닌 길목: 이웃 표가 없으니 잎 수로만 나눈다
            m,v=PR.get(q[0],(30,{})); p+=(v.get(q[2],0.004)+0.004)/cn[q[0],q[2]]*2**(-(m-8)/5)
        k=PN.get(x)
        if not k and (d[1],d[3]) in LR_: m_,c0=LR_[d[1],d[3]]; p*=max(0.03,min(8,m_))**(c0/(c0+2))
        if k and CAP>100 and 79<float(k[3])<120 and int(k[2])+1>=8*(int(k[1])+1): FR.append(((int(k[1])+1)/(int(k[2])+1),x,d,o_))
        if k: nr,fr=int(k[1])+1,int(k[2])+1; p*=max(0.03,min(8,fr/nr))*max(0.3,min(3,(2500/nr)**0.5))
        if x in FS: p*=max(0.15,min(7,2.718**(0.8*(FS[x]-md))))
        cw=max((CW[q[3]],q[3]) for q in o_); p*=(1+10*cw[0])/(1+CF[cw[1]]/300/(1+cw[0])); n=tr[x]; t=SEC*(1,4,8,16,32)[min(4 if CAP>100 else 3,n)]; Z.append((t*(1 if n<4 else 3**(n-3))/p,rd_.random(),min(CAP,t),d,o_))
    if FR: f=min(FR,key=lambda q:q[:2]); return (CAP,f[2],f[3])      # 가까운데 80초까지만 물은 잎을 먼저 오래 묻는다
    return min(Z,key=lambda q:q[:2])[2:] if Z else None
def pick():
    """1월 2일 14:10 부터. nyadv.py 로 센 표(앞서 물은 한도와 가까움 비마다 한 번 푸는 데 든 초)대로, 초마다 풀릴 기대가 가장 큰 잎을 고른다. 비 = 반대 답까지/바라던 답까지"""
    no=set(open('lp/nyleaf.no').read().split()); ok_=set(open('lp/n2.ok').read().split()); cr={l.split()[0] for l in open(f'lp/{A}.crits')}; LF=[json.loads(l) for l in open(f'lp/{A}.one')]; now=time.time()
    PN={l.split()[0]:l.split() for l in open('lp/nyleaf.pn')}; T0=dict(l.split() for l in open('lp/nyleaf.t0')) if os.path.exists('lp/nyleaf.t0') else {}
    bs=set().union(*[open(f).read().split() for f in glob.glob('lp/nyleaf.busy*') if not f.endswith('busy'+ID_)]); bo={q[0] for d in LF if str(d[0]) in bs for q in d[5]}
    FS={l.split()[0]:float(l.split()[1]) for l in open(f'lp/{A}.nyfs')} if os.path.exists(f'lp/{A}.nyfs') else {}; md=sorted(FS.values())[len(FS)//2] if FS else 0
    rt=lambda k:(int(k[2])+1)/(int(k[1])+1); G=collections.Counter(); N=collections.Counter()      # 글자마다 물은 수와, 비가 5 이상이거나 풀린 수
    for l in open('lp/nyleaf.st'):
        q=l.split()
        if len(q)==2 and q[1]=='1': G[q[0]]+=1; N[q[0]]+=1
    for d in LF:
        x=str(d[0]); k=PN.get(x); y=f'{Sy[d[1]]}{d[3]}'
        if x in no: N[y]+=1
        elif k: N[y]+=1; G[y]+=rt(k)>=5
    if os.path.exists('lp/nyleaf.pri'):      # 먼저 물을 잎(번호 한도 적은시각): 적은 뒤로 아직 안 물은 것을 앞에서부터
        D_={str(d[0]):d for d in LF}
        for l in open('lp/nyleaf.pri'):
            x,t,e_=l.split(); d=D_.get(x); k=PN.get(x)
            if not d or x in no or x in bs or (k and len(k)>4 and float(k[4])>float(e_)): continue
            o_=[q for q in d[5] if str(q[0]) in cr and str(q[0]) not in ok_]
            if o_ and not all(q[0] in bo for q in o_): return (int(t),d,o_)
    g0=sum(G.values())/max(1,sum(N.values())); Z=[]
    for d in LF:
        x=str(d[0]); o_=[q for q in d[5] if str(q[0]) in cr and str(q[0]) not in ok_]
        if x in no or x in bs or not o_ or all(q[0] in bo for q in o_): continue
        k=PN.get(x); wt=sum(q[0] not in bo for q in o_)
        if not k:
            y=f'{Sy[d[1]]}{d[3]}'; pi=(G[y]+5*g0)/(N[y]+5); t=SEC; v=0.2*pi/(5+100*pi)*(max(0.3,min(3,2.718**(0.5*(FS[x]-md)))) if x in FS else 1)
        else:
            r=rt(k); L_=float(k[3]); age=(now-float(k[4] if len(k)>4 else T0.get(x,now-10800)))/3600
            if L_<15: t,v=(20,1/525) if r>=5 else (20,1/4000) if r>=1 else (20,1/20000) if r>=.3 else (20,1/1e5)
            elif L_<79: t,v=(CAP,1/340) if r>=8 else (80,1/900) if r>=5 else (80,1/1700) if r>=3 else (80 if L_>30 else 40,1/3500) if r>=1 else (40,1/30000)
            elif r>=8: t,v=CAP,1/750*max(.01,min(1,age/1.5))**2
            else: t,v=(20,1/3000*max(.01,min(1,age/4))**2) if r>=3 else (20,1/1e4*max(.01,min(1,age/12))**2)      # 오래되면 20초로 비를 다시 잰다
        Z.append((-v*wt,rd_.random(),min(CAP,t),d,o_))
    return min(Z,key=lambda q:q[:2])[2:] if Z else None
def crit():
    """번호 2 의 일꾼: 뉘 말고 다른 길목을 먼저 짧게 묻는다(30, 60, 120초. 적게 물은 것부터). lp/이름.cpt 는 nylog.py 가 적는다"""
    if ID_!='2' or not os.path.exists(f'lp/{A}.cpt'): return None
    tr=collections.Counter(open('lp/plain.try').read().split()); ok_=set(open('lp/n2.ok').read().split()); cr=[l.split()[0] for l in open(f'lp/{A}.crits')]; P={str(d[0]):d for d in map(json.loads,open(f'lp/{A}.cpt'))}; bz=subprocess.run(['pgrep','-af','^python3 lp/[k]pn'],capture_output=True,text=True).stdout.split()
    Z=[(tr[x],i,x) for i,x in enumerate(cr) if x in P and x not in ok_ and x not in bz and tr[x]<3]; return P[min(Z)[2]]+[30.*2**min(Z)[0]] if Z else None
def fresh():
    if ID_!='1' or time.time()-os.path.getmtime(f'lp/{A}.one')<1500: return
    for _ in range(40):
        if avail()>5000: break
        time.sleep(3)
    else: return
    for s in ('nyone','nyknn','nylog'): subprocess.run(f'timeout 300 bash lp/lim.sh python3 lp/{s}.py {A} {BN} > lp/{s}.out 2>&1',shell=True)
    os.utime(f'lp/{A}.one'); out('잎 목록 새로 뽑음')
n=ok=0; c_=collections.Counter(); os.makedirs(f'lp/{A}.nybox',exist_ok=True)
while time.time()<END and not os.path.exists('lp/nyleaf.stop'):
    try:
        if w is None and not opn(): break
        if not os.path.exists(f'/proc/{gen}') or not os.path.exists(f'/proc/{pid}'): out('본 계산기가 바뀜'); shut(); continue
        if dirty()>1500 or avail()<3000: flush(True); shut(); fresh(); continue
        flush(); z=crit()
        if z:
            x,y,want,pt,t_=z; open('lp/plain.try','a').write(f'{x}\n'); t=time.time(); q=ask(y,want,pre+pt,t_); v=q[1]; n+=1; s=''
            if v==('W' if want else 'L'):
                u=time.time()-t; s=give(x,q[2]); ok+=1
                if s.startswith('넘김'): open('lp/n2.ok','a').write(f'{x}\n'); open('lp/n2.imp','a').write(f'{x} {int(time.time())}\n')
                open('lp/night9.log','a').write(time.strftime('%m-%d %H:%M:%S',time.gmtime(time.time()+32400))+f' {x} {Sy[y]} {want} {len(pt)} | 훑기 {t_:.0f}초 한도 | 길목 {sum(1 for _ in open(f"lp/{A}.crits"))} | 답 {v} {u:.0f}초  | {s}\n')
            elif v in 'WL': s='반대!!'; BF.append((x,q[2],-1)); open('lp/night9.log','a').write(f'훑기 {x} 반대 답 {v}: 따로 확인할 것\n')
            out('길목',x,Sy[y],want,len(pt),v,f'{time.time()-t:.1f}초 한도 {t_:.0f}',s,'메모리',dirty(),f'| {ok}/{n}'); continue
        z=pick()
        if z is None: out('할 것 없음'); time.sleep(60); continue
        t_,d,o_=z; x,y,_,want,pt=d[:5]
        if t_>=80 and dirty()>700: flush(True); shut(); continue      # 오래 물을 것은 빈 갈래에서
        open('lp/nyleaf.busy'+ID_,'w').write(str(x)); open('lp/nyleaf.try','a').write(f'{x}\n'); t=time.time(); q=ask(y,want,pre+pt,t_); n+=1; v=q[1]; s=''; g=0
        if v=='?': i=q.index('P'); a,b=int(q[i+1+(not want)]),int(q[i+1+bool(want)]); open('lp/nyleaf.pn','a').write(f'{x} {a} {b} {t_:.0f} {int(time.time())}\n'); s=f'가까움 {a}:{b}'
        elif v==('W' if want else 'L'):
            g=1; BF.append((x,q[2],1)); c_['바란 답']+=1
            for c,pc,*o4 in o_:
                yc,wc=o4[2:4] if len(o4)>3 else (Sy.index('뉘'),1); u=time.time(); q=ask(yc,wc,pre+pc,30.); s+=f' 주인 {c} {Sy[yc]} {q[1]} {time.time()-u:.1f}초'
                if q[1]==('W' if wc else 'L'):
                    q0=q[1]; z=give(c,q[2]); s+=' '+z; ok+=1
                    if z.startswith('넘김'): open('lp/n2.ok','a').write(f'{c}\n'); open('lp/n2.imp','a').write(f'{c} {int(time.time())}\n')
                    open('lp/night9.log','a').write(time.strftime('%m-%d %H:%M:%S',time.gmtime(time.time()+32400))+f' {c} {Sy[yc]} {wc} {len(pc)} | 잎 훑기 {x} {Sy[y]} | 길목 {sum(1 for _ in open(f"lp/{A}.crits"))} | 답 {q0} {time.time()-t:.0f}초  | {z}\n')
                elif q[1] in 'WL': open('lp/night9.log','a').write(f'잎 훑기: {Sy[yc]} {c} 반대 답 {q[1]}: 따로 확인할 것\n')
        else: g=-1; BF.append((x,q[2],-1)); open('lp/nyleaf.no','a').write(f'{x}\n'); c_['반대']+=1; s='반대'
        open('lp/nyleaf.ch','a').write(f'{o_[0][3]} {g} {time.time()-t:.1f}\n'); open('lp/nyleaf.st','a').write(f'{Sy[y]}{want} {g}\n'); out(x,Sy[y],want,len(pt),'/'.join(f'{q[0]}:{q[3]}' for q in o_),v,f'{time.time()-t:.1f}초 한도 {t_:.0f}',s,'메모리',dirty(),f'| 뉘 {ok}',dict(c_),n)
    except Cut as e: out('끊김',e); shut()
    except (FileNotFoundError,ProcessLookupError) as e: out('다시',repr(e)[:80]); shut(); time.sleep(2)

"""leaf.py 이름 총초 [처음부터 빌릴 상자들] : 자리 단위 풀기(fv)와 '어려운 자리만 따로 계단'을 번갈아 돌린다.
환경: BASE 바탕, PRE 쓴 단어, CLS 살릴 무리, KST 계단이 처음에 막을 목록(기본 m1all), HARD 먼저 되살릴 단어 파일(기본 m1.left), W 일꾼(기본 4), LSEC 계단 하나의 한도(기본 420)
lp/이름.lstop 이 있으면 저장하고 멈춤. 다 풀리면 lp/이름.done, 상자는 lp/이름.cur 가 가리키는 파일 + lp/이름.leafs"""
import sys,os,time,subprocess,pickle,json,struct,re
sys.path[:0]=['.','lp','cross']; import base,eng
A=sys.argv[1]; T=float(sys.argv[2]); BX=sys.argv[3] if len(sys.argv)>3 else ''; E=os.environ; BN,PRE,CLS=E['BASE'],E['PRE'],E['CLS']; W=int(E.get('W','4')); FW=int(E.get('FW',str(min(W,2)))); KST=E.get('KST','m1all'); LSEC=float(E.get('LSEC','420')); t0=time.time(); L='lp/'
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=_P; B,root,par=base.load(f'{L}{BN}.ck')
BLK=set(w for w in subprocess.run(['python3','lp/cls.py',CLS],capture_output=True,text=True,env=E).stdout.strip().split(',') if w)
def log(*a): s=time.strftime('%H:%M:%S',time.gmtime(time.time()+9*3600))+' '+' '.join(map(str,a)); open(f'{L}{A}.llog','a').write(s+'\n')
JF=f'{L}{A}.lj'; J=json.load(open(JF)) if os.path.exists(JF) else dict(n=0,good=[],tried={},rnd=0)
J.setdefault('part',{}); J.setdefault('F',{})
def fails(n):
    try: st=[l.split()[1:] for l in open(f'{L}{n}.st')]; rr={int(i) for i in open(f'{L}{n}.ck.rest').read().split()}; q=[l.split() for l in open(f'{L}{n}.err',errors='replace') if l.startswith('## 묶음')]; return {g.split('/')[0] for l in q if int(l[2]) in rr and l[3]=='?' for g in st[int(l[2])-1]}
    except Exception: return set()
def val(n):
    try: return next(l.split()[3] for l in open(f'{L}{n}.err',errors='replace') if l.startswith('## 묶음'))
    except Exception: return '-'
def save(): json.dump(J,open(JF,'w'),ensure_ascii=False)
def rest(n):
    try: st=[l.split()[1:] for l in open(f'{L}{n}.st')]; return {g.split('/')[0] for i in open(f'{L}{n}.ck.rest').read().split() for g in st[int(i)-1]}
    except Exception: return None
def pick(lim):   # 최근에 풀린 것부터, 파일 크기 합이 lim 을 넘지 않게
    o=[]; t=0; pt=set(J['part'].values())
    for g in reversed([g for g in J['good'] if g not in pt]):
        try: z=os.path.getsize(f'{L}{g}.ck')
        except OSError: continue
        if t+z>lim: continue
        t+=z; o.append(g)
    return o[:200][::-1]
def fv(sec,rdy=True):
    b=','.join(x for x in [BX]+pick(700e6) if x); env=dict(E); env['RDY']='1' if rdy else ''; env['OP']=E.get('OP','')
    subprocess.run(['bash','lp/fr.sh',A,CLS,'1',str(int(sec)),b,str(FW)],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    for i in range(FW):
        try: os.remove(f'{L}{A}w{i}.ck')
        except OSError: pass
    return os.path.exists(f'{L}{A}.done')
def hard(mt):
    S=pickle.load(open(f'{L}{A}.state','rb')); OK=S['ok']; r=[x for x in S['live'] if x not in OK and all(z in OK for g,z in B[x][2]) and S['tr'].get(x,0)>=mt]; r.sort(key=lambda x:-len(base.path(par,x))); return r,len(S['live']-OK)
def ladder(xs):
    run={}; q=list(xs); ok=0; seen=set()
    while (q or run) and time.time()-t0<T:
        if os.path.exists(f'{L}{A}.lstop'): q=[]
        m=int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1])//1024
        while q and len(run)<W and m>3000:
            x=q.pop(0); J['n']+=1; n=f"{A}L{J['n']}"; pw=[e.g[g][0] for g in base.path(par,x)]; J['tried'][str(x)]=J['tried'].get(str(x),0)+1
            u=','.join(PRE.split(',')[5:]+pw); y=e.S[B[x][0]]; env=dict(E,CZ='./lp/coreZ48c',S0='20',CHK='8',BLKW=','.join(sorted(BLK)),ORD=','.join(sorted(set(w for w in CLS.split(',') if len(w)>1)))+','+','.join(w for w in open(f"{L}{E.get('HARD','m1.left')}").read().strip().replace('\n',',').split(',') if w not in CLS.split(','))); [env.pop(k,None) for k in ('STF','RESUME','CLS','BASE','PRE','FIRST','LAST','UNB')]
            bx=','.join([x_ for x_ in [BX] if x_]+J['good'][-25:]) or BN
            old=J['part'].get(str(x)); lim=LSEC*min(3,J['tried'][str(x)])
            ff=fails(old)-BLK if old else set(); F0=set(J['F'].get(str(x),[])); fresh=bool(old and J['tried'][str(x)]>=3 and ff-F0)
            if fresh: # 자꾸 걸리는 단어를 처음부터 살려 두고 새로 시작(이기는 쪽이 바뀌는 자리도 이렇게 풀린다)
                J['F'][str(x)]=sorted(F0|ff); lim=LSEC*3; log('새로 시작',n,'<-',old,'처음부터 살림',' '.join(J['F'][str(x)])[:120])
                subprocess.run(['bash','lp/pr1.sh',n,y,u,str(int(lim)+60),KST,bx,'LT0 20;REP 1;REP1 0.02;REP2 1;REP3 2;REPM 2;KF 150000'],env=dict(env,CLS=','.join(J['F'][str(x)]),S0='150'),stdout=subprocess.DEVNULL)
            elif old and os.path.exists(f'{L}{old}.ck') and os.path.getsize(f'{L}{old}.ck')>0 and rest(old): (subprocess.run(['python3','lp/stf.py',old,'8',','.join(sorted(BLK)) or '-',f'{L}{n}.stf'],stdout=subprocess.DEVNULL),env.__setitem__('STF',f'{L}{n}.stf'),[env.pop(k,None) for k in ('CHK','BLKW')],subprocess.run(['bash','lp/rp.sh',n,old,y,u,str(int(lim)+60),','.join(z for z in bx.split(',') if z!=old),'0','',f"LT0 {20*J['tried'][str(x)]}"],env=env,stdout=subprocess.DEVNULL))
            else: subprocess.run(['bash','lp/pr1.sh',n,y,u,str(int(lim)+60),KST,bx,'LT0 15;REP 1;REP1 0.02;REP2 1;REP3 2;REPM 2;KF 150000'],env=env,stdout=subprocess.DEVNULL)
            run[n]=(x,time.time(),y,pw,lim); m-=1200
        time.sleep(3)
        for n in list(run):
            x,t,y,pw,lim=run[n]; r=rest(n); up=subprocess.run(['pgrep','-f',f'[l]p/ld.py {n} '],stdout=subprocess.DEVNULL).returncode==0; el=time.time()-t; nb=None if r is None else r-BLK
            if (nb is not None and not nb) or not up or el>lim or os.path.exists(f'{L}{A}.lstop'):
                subprocess.run(['bash','lp/stop.sh',n]); del run[n]; have=os.path.exists(f'{L}{n}.ck') and os.path.getsize(f'{L}{n}.ck')>0
                g=have and nb is not None and not nb; ok+=bool(g); have and J['good'].append(n); o=J['part'].pop(str(x),None); (o in J['good']) and have and J['good'].remove(o); (have and not g) and J['part'].__setitem__(str(x),n); (o and not have) and J['part'].__setitem__(str(x),o); log(('★' if g else '…'),n,('우리' if B[x][1] else '상대')+'@'+y,f'{el:.0f}초','값',val(n),'남은',('-' if nb is None else len(nb)),' '.join(sorted(nb)[:8]) if nb else '','|',' '.join(pw)[-90:]); save()
    for n in run: subprocess.run(['bash','lp/stop.sh',n])
    save(); return ok
def trans(xs):   # 닮은 풀린 자리의 증명을 옮긴다(검사기 통과한 것만 쓴다)
    q=list(xs); run={}; ok=0
    while (q or run) and time.time()-t0<T:
        if os.path.exists(f'{L}{A}.lstop'): q=[]
        m=int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1])//1024
        while q and len(run)<4 and m>4600:
            x=q.pop(0); J['n']+=1; n=f"{A}T{J['n']}"; run[n]=(x,subprocess.Popen(['python3','lp/nb.py',A,n,str(x)]+(['1','0'] if x==root else [['40','1'],['60','1'],['90','3']][min(2,J['tt'].get(str(x),0))]),env=dict(E,T0=('240' if x==root else ['60','300','1500'][min(2,J['tt'].get(str(x),0))])),stdout=open(f'{L}{n}.to','w'),stderr=subprocess.STDOUT),time.time()); m-=2600
        time.sleep(2)
        for n in list(run):
            x,p,t=run[n]
            if p.poll() is None: continue
            del run[n]; o=(open(f'{L}{n}.to').read() if os.path.exists(f'{L}{n}.to') else 'NO').strip().split('\n'); g=o[-1]=='OK'; J['tt'][str(x)]=J['tt'].get(str(x),0)+1
            if g: ok+=1; J['good'].append(n); J['part'].pop(str(x),None)
            log('★ 옮김' if g else '… 못 옮김',n,('우리' if B[x][1] else '상대')+'@'+e.S[B[x][0]],f'{time.time()-t:.0f}초','|',' '.join(e.g[z][0] for z in base.path(par,x))[-80:]); save()
    return ok
def add():   # lp/자리작업.add 에 적힌 조각(이름 [자리:말,..])을 장부에 넣는다
    f=f'{L}{A}.add'
    if os.path.exists(f):
        for l in open(f).read().split('\n'):
            w=l.split()
            if w and w[0]=='!res': J.setdefault('res',{})[w[1]]=[w[2],int(w[3])]; J['st'][w[1]]=2; continue
            if w and w[0]=='!st1': J['st']={k:min(v,1) for k,v in J.get('st',{}).items() if v<9}; log('조각 횟수 되돌림',len(J['st'])); continue
            if w and w[0] not in J['good'] and os.path.exists(f'{L}{w[0]}.ck'): J['good'].append(w[0]); log('조각 더함',w[0]); [J.setdefault('st',{}).__setitem__(k,9) for k in w[1:]]
        os.remove(f); save()
def subs(tm):   # 막힌 자리에서 모르는 답만 골라, 닮은 풀린 자리의 증명을 작은 조각으로 옮긴다(조각마다 검사기 통과한 것만 쓴다)
    st=J.setdefault('st',{}); ok=0; t1=time.time(); dry=0; stopf=lambda:os.path.exists(f'{L}{A}.lstop')
    while time.time()-t1<tm and time.time()-t0<T and not stopf() and dry<4:
        for f in os.listdir('lp'):
            if re.fullmatch(re.escape(A)+r'G\d+s?\.(ck|all|st|ck\.rest)',f): os.remove(L+f)
        add()
        try: os.remove(f'{L}{A}.need')
        except OSError: pass
        subprocess.run(['timeout','300','python3','-u','lp/need.py',A,'2'],env=dict(E,BLK=','.join(sorted(BLK))),stdout=open(f'{L}{A}.nd','w'),stderr=subprocess.STDOUT)
        if not os.path.exists(f'{L}{A}.need'): log('작은 자리 뽑기 실패'); return ok
        q=[i for i in json.load(open(f'{L}{A}.need')) if len(i)>4]; log('작은 자리',len(q),'개, 이미 옮긴 조각',ok)
        nx=[l for l in open(f'{L}{A}.nd',errors='replace') if ' 작은 자리 ' in l]; z0=sum(' 작은 자리 0 ' in l for l in nx)
        zn=[l.split()[0] for l in nx if ' 작은 자리 0 ' in l]; sn=J.setdefault('zseen',[]); nw_=[z for z in zn if z not in sn]; J['zseen']=sn+nw_
        if nw_: log('새로 다 풀린 자리',len(nw_),'/',len(nx),'다음 바퀴로'); save(); return ok+1
        if not q: return ok+1 if ok else 0
        q=[i for i in q if not i[3]][:12] or q[:4]; run={}; got=0
        while q or run:
            if stopf(): q=[]; run and subprocess.run(['bash','lp/stop.sh']+list(run))
            m=int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1])//1024
            while q and len(run)<4 and m>(3000 if q[0][3] else 2200):
                it=q.pop(0); x,ex,zs,c,gl=it[:5]; sg=it[5] if len(it)>5 and not c else ''; J['n']+=1; n=f"{A}T{J['n']}"; k=f"{x}:"+','.join(ex)+('#' if sg else '')
                run[n]=(k,c,subprocess.Popen((['python3','lp/pl.py',A,n,str(x),'75' if sg else '500'] if c or sg else ['python3','lp/nbs.py',A,n,str(x),'40','2']),env=dict(E,EXT=','.join(ex),ZL=','.join(map(str,zs)),GL=','.join(g or '' for g in gl),LEND='1' if c or sg else '0',SG=sg,SW=','.join(it[6]) if sg else '',X2='LV1 700000' if c else 'CKS 0',OLD=(J.setdefault('res',{}).get(k) or ['',0])[0]),stdout=open(f'{L}{n}.to','w'),stderr=subprocess.STDOUT),time.time()); m-=1600 if c else 700
            time.sleep(1)
            for n in list(run):
                k,c,p,t=run[n]
                if p.poll() is None: continue
                del run[n]; o=(open(f'{L}{n}.to').read() if os.path.exists(f'{L}{n}.to') else 'NO').strip().split('\n'); g=o[-1]=='OK'; st[k]=c+1; lf=re.findall(r'LEFT (\d+)',' '.join(o)); J.setdefault('res',{}).pop(k,None)
                if c and not g and lf and os.path.exists(f'{L}{n}.ck'): J['res'][k]=[n,int(lf[-1])]
                if g: got+=1; J['good'].append(n)
                log('  ★ 조각' if g else '  … 조각 못 옮김',n,k,f'{time.time()-t:.0f}초'); save()
        ok+=got; dry=0 if got else dry+1
    return ok
J.setdefault('tt',{})
log('시작 바탕',BN,'살림',CLS,'막음',len(BLK),'빌림',BX); mt=2.0
while time.time()-t0<T and not os.path.exists(f'{L}{A}.lstop'):
    add(); J['rnd']+=1; r=J['rnd']; d=fv(40 if r<=3 else 45,r>1); h=subprocess.run(f"grep 덮임 {L}{A}.hist | tail -1",shell=True,capture_output=True,text=True).stdout.strip()[:170]; log('바퀴',r,h); save()
    if d: log('!!! 뿌리가 덮임',f'{time.time()-t0:.0f}초'); break
    c_=open(f'{L}{A}.cur').read().strip() if os.path.exists(f'{L}{A}.cur') else ''; [os.remove(L+f) for f in os.listdir('lp') if f.startswith(A) and f.endswith('.sbx') and f!=c_+'.sbx']
    xs,lv=hard(mt)
    n0=[x for x in xs if J['tt'].get(str(x),0)<1]
    if n0 and r>=2 and trans(n0[:60]): continue
    if xs and r>=2 and not os.path.exists(f'{L}{A}.lstop') and subs(2400): continue
    if xs:
        y_=[x for x in xs if J['tt'].get(str(x),0)<3]; y_.sort(key=lambda x:J['tt'].get(str(x),0)); mi=min([J['tt'].get(str(x),0) for x in y_] or [0]); y_=[x for x in y_ if J['tt'].get(str(x),0)==mi]
        if y_ and trans(y_+([root] if J['rnd']%3==1 else [])): continue
        if os.path.exists(f'{L}{A}.lstop'): break
    if r>=3 and len(xs)>=1:
        xs.sort(key=lambda x:(J['tried'].get(str(x),0),-len(base.path(par,x)))); ladder(xs[:max(W*2,8)])
log('끝'); save()

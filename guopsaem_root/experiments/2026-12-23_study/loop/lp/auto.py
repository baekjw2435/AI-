"""auto.py 일꾼수 총초 : 상대의 첫 답 가지들을 스스로 이어 푼다. 상태 lp/auto.json, 기록 lp/auto.log. lp/auto.stop 이 있으면 저장하고 멈춤"""
import os,sys,json,time,subprocess,glob
NW=int(sys.argv[1]); T=float(sys.argv[2]); t0=time.time(); PRE='꾼둑,둑슨,슨몽,몽생미셸,셸락'; J='lp/auto.json'
def log(*a):
    s=time.strftime('%m-%d %H:%M:%S',time.gmtime(time.time()+9*3600))+' '+' '.join(map(str,a)); open('lp/auto.log','a').write(s+'\n')
hub='낙면,면혜,혜휼,휼형,형틀,틀톱,톱톱,톱니형'
D=[('he','형',hub,'he'),('hd','혜','낙면,면혜','hd'),('hc','긍','낙면,면긍','hc'),('kc','겅','낙면,면겅','kc'),('ch','칭','낙면,면대칭',''),('cp','첩','낙면,면역첩',''),('bt','벚','낙면,면벚',''),('ga','객','낙면,면회객',''),('jg','쟁','낙면,면쟁',''),('ch2','착','낙면,면착','')]
def rest(n):
    st=[l.split()[1:] for l in open(f'lp/{n}.st')]; return [st[int(i)-1] for i in open(f'lp/{n}.ck.rest').read().split()]
def fails(n):
    st=[l.split()[1:] for l in open(f'lp/{n}.st')]; f=[]; k=0
    for l in open(f'lp/{n}.err',errors='replace'):
        if l.startswith('## 묶음'):
            q=l.split(); i=int(q[2])
            if i: k+=1; q[3]=='?' and f.append(i)
    return st,f,k
if os.path.exists(J): S=json.load(open(J))
else:
    S={}
    for n,y,p,b in D:
        d=dict(y=y,p=p,cur=b or None,seg=0,lt=90,bad=0,done=False,stages=None,left=None)
        if b:
            R=rest(b); st,f,k=fails(b); fw={st[i-1][0] for i in f}; g=[w for s in R for w in s]; md=[w for w in g if w not in fw]; d['stages']=[md[i:i+8] for i in range(0,len(md),8)]+[[w] for w in g if w in fw]; d['left']=len(g)
        S[n]=d
def save(): json.dump(S,open(J+'.t','w'),ensure_ascii=False); os.replace(J+'.t',J)
run={}
def lend(n):
    r=[]; sz=0
    for m,d in S.items():
        if m!=n and d['cur'] and (m=='he' or d['done']):
            f=f"lp/{d['cur']}.ck"
            if os.path.exists(f) and sz+os.path.getsize(f)<350e6: r.append(d['cur']); sz+=os.path.getsize(f)
    return r
def start(n):
    d=S[n]; d['seg']+=1; new=f"a_{n}_{d['seg']}"; env=dict(os.environ,CZ='./lp/coreZ48c',SM='0'); [env.pop(k,None) for k in ('FIRST','UNB','LAST','STF','CH','DEFER','HEAD','CLS')]
    for x in ('ck','ck.rest','err'):
        if os.path.exists(f'lp/{new}.{x}'): os.remove(f'lp/{new}.{x}')
    if not d['cur']:
        env.update(ORD=open('lp/zc1.txt').read().strip(),S0='60'); bx=','.join(['r0b','ha','hb','sb','sd']+lend(n)); subprocess.run(['bash','lp/pr1.sh',new,d['y'],d['p'],'2000','zu',bx,'LT0 15;REP 1;REP1 0.02;REP2 1;REP3 2;REPM 2;KF 150000'],env=env,stdout=subprocess.DEVNULL); kind='first'
    else:
        open(f'lp/{new}.stf','w').write('\n'.join(' '.join(x.split('/')[0] for x in s) for s in d['stages'])); env['STF']=f'lp/{new}.stf'; subprocess.run(['bash','lp/rp.sh',new,d['cur'],d['y'],d['p'],'20000',','.join(lend(n)) or 'sb','0','',f"LT0 {d['lt']}"],env=env,stdout=subprocess.DEVNULL); kind='seg'
    run[n]=(new,time.time(),kind); log('시작',new,'단계',len(d['stages']) if d['stages'] else '처음','한도',d['lt'],'빌림',','.join(lend(n)))
def finish(n,why):
    new,t,kind=run.pop(n); d=S[n]; subprocess.run(['bash','lp/stop.sh',new])
    try: R=rest(new); st,f,k=fails(new); assert os.path.getsize(f'lp/{new}.ck')>0
    except Exception as x: log('결과 없음',new,why,repr(x)[:80]); d['bad']+=1; d['lt']=min(d['lt']*2,1500); d['bad']>=3 and d.__setitem__('done',True); save(); return
    fw={st[i-1][0] for i in f}; left=sum(map(len,R)); old=d['left'] if d['left'] is not None else 10**9; fl=[s for s in R if s[0] in fw]; ok=[s for s in R if s[0] not in fw]
    if kind=='first': g=[w for s in ok for w in s]; ns=[g[i:i+8] for i in range(0,len(g),8)]
    else: ns=ok
    for s in fl:
        if len(s)>1: h=(len(s)+1)//2; ns.insert(0,s[:h]); ns.insert(1,s[h:])
    ns+=[s for s in fl if len(s)==1]; prev=d['cur']; d['cur']=new; d['stages']=ns; d['left']=left
    if left==0: d['done']=True; log('★ 가지 끝',n,d['p'])
    elif left>=old and all(len(s)==1 for s in fl):
        d['bad']+=1; d['lt']=min(d['lt']*3,1500)
        if d['bad']>=3: d['done']=True; log('막힘',n,'남은',left,' '.join(s[0].split('/')[0] for s in ns)[:300])
    elif left<old: d['bad']=0
    for x in glob.glob(f'lp/a_{n}_*.ck'):
        if x!=f'lp/{new}.ck': os.remove(x)
    save(); log('끝',new,why,'남은 묶음',left,'(전',old if old<10**9 else '-',') 단계',len(ns),'조각 파일',os.path.getsize(f'lp/{new}.ck')//10**6,'MB',f'{time.time()-t:.0f}초')
save(); log('자동 계산 시작',NW,'일꾼',T,'초'); last=0
while time.time()-t0<T:
    if os.path.exists('lp/auto.stop'): break
    m=int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1])//1024; df=os.statvfs('/tmp'); disk=df.f_bavail*df.f_frsize/1e9
    if (m<2500 or disk<1.0) and len(run)>1:
        n=max(run,key=lambda n:run[n][1]); log('자리 부족',m,'MB',f'{disk:.1f}GB 멈춤',n); finish(n,'자리 부족'); NW=max(1,min(NW,len(run)))
    for n in list(run):
        new,t,kind=run[n]; e=time.time()-t; alive=subprocess.run(['pgrep','-f',f'[l]p/ld.py {new} '],stdout=subprocess.DEVNULL).returncode==0
        try: st,f,k=fails(new)
        except Exception: k=0; st=[]
        if not alive: finish(n,'스스로 끝남')
        elif kind=='first' and (k>=75 or e>1200): finish(n,'첫 판')
        elif kind=='seg' and (k>=len(st)>0 or e>3000): finish(n,'한 바퀴' if k>=len(st) else '시간')
    q=[n for n in S if not S[n]['done'] and n not in run]; q.sort(key=lambda n:(n!='he',S[n]['seg'] if S[n]['cur'] else 0.5))
    while len(run)<NW and q and m>3500: start(q.pop(0)); time.sleep(5); m=int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1])//1024
    if not run and all(d['done'] for d in S.values()): log('모든 가지가 끝났거나 막힘'); break
    if time.time()-last>600: last=time.time(); log('현황',' '.join(f"{n}:{'끝' if d['left']==0 else '막힘' if d['done'] else ''}{d['left']}" for n,d in S.items()),f'메모리 {m}MB 디스크 {disk:.1f}GB')
    time.sleep(8)
for n in list(run): finish(n,'멈춤')
log('자동 계산 멈춤')

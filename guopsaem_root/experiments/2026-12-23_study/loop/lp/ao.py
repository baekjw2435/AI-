"""ao.py 이름 글자 "쓴단어" 막을글자들 한단어초 라운드최대초 라운드수 "옵션" : 계단을 돌리고, 막힌 단어를 앞으로 옮겨 다시 돌린다. 막힌 단어가 K개 모이거나 한 바퀴가 끝나면 다시 시작.
환경: FIRST(처음 순서) UNB(막지 않을 단어) K(기본 6) OMG(짐작 글자) CZ"""
import os,sys,time,subprocess,signal
nm,y,U,BL,lt,rmax,rounds,opt=sys.argv[1:9]; K=int(os.environ.get('K','6')); first=[w for w in os.environ.get('FIRST','').split(',') if w]; OM=os.environ['OMG']
for r in range(int(rounds)):
    n=f'{nm}r{r}'; env=dict(os.environ,FIRST=','.join(first),ONE='1',DUMP='1'); t0=time.time()
    p=subprocess.Popen([sys.executable,'lp/ld.py',n,y,U,BL,OM,str(rmax),'20000',f'LT0 {lt};'+opt],env=env,stdout=open(f'lp/{n}.o','w'),stderr=subprocess.STDOUT,start_new_session=True)
    seen=0
    while p.poll() is None:
        time.sleep(1)
        try: L=[l for l in open(f'lp/{n}.err') if l.startswith('##')]
        except Exception: continue
        f=[]; ok=set()
        for l in L:
            if l.startswith('## 묶음'):
                t=l.split()
                if t[3]=='?' or t[3]!=L[0].split()[3]: f.append(int(t[2]))
                else: ok.add(int(t[2]))
        bad=[i for i in dict.fromkeys(f) if i not in ok]
        done=any(l.startswith('## 한 바퀴') for l in L)
        if L and L[0].split()[3]=='?': os.killpg(p.pid,signal.SIGTERM); print(n,'첫 판을 못 풂'); sys.exit()
        if (len(bad)>=K) or (done and bad): os.killpg(p.pid,signal.SIGTERM); break
    p.wait(); st={int(l.split()[0]):l.split(None,1)[1].strip() for l in open(f'lp/{n}.st')}
    L=[l for l in open(f'lp/{n}.err') if l.startswith('## 묶음')]; last={int(l.split()[2]):l.split()[3] for l in L}; w0=L[0].split()[3]; bad=[i for i,v in last.items() if v!=w0]
    print(f"{n} {time.time()-t0:.0f}초 본 것 {len(last)}/{len(st)+1} 막힘 {[st[i] for i in bad]} 상자 {L[-1].split(' 상자 ')[1].split()[0]}",flush=True)
    if not bad: print('다 됨',n,flush=True); break
    new=[st[i].split('/')[0] for i in bad]; first=new+[w for w in first if w not in new]

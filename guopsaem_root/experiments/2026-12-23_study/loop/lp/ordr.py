"""ordr.py 이름 한칸초 되풀이 "옵션" : 걸린 묶음을 맨 앞으로 옮기며 되풀이(차례 찾기). 환경: Y Q B O UNB FIRST CZ. 한 바퀴의 끝 = 모든 칸을 한 번씩 봄 또는 걸린 것이 KM개"""
import sys,os,subprocess,time,signal
nm,T,R,opt=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; KM=int(os.environ.get('KM','3')); F=os.environ['FIRST'].split(','); hist=[]
for r in range(R):
    n=f'{nm}{r}'; env=dict(os.environ,ONE='1',DUMP='',FIRST=','.join(F)); t0=time.time()
    p=subprocess.Popen([sys.executable,'lp/ld.py',n,os.environ['Y'],os.environ['Q'],os.environ['B'],os.environ['O'],'100000','20000',f'{opt};LT0 {T}'],env=env,stdout=open(f'lp/{n}.o','w'),stderr=subprocess.STDOUT,start_new_session=True)
    bad=[]; ok=0; sz=0; tm=[]
    while True:
        time.sleep(0.5); end=p.poll() is not None
        try: L=[l.split() for l in open(f'lp/{n}.err') if l.startswith('## 묶음')]; st={int(l.split()[0]):l.split()[1] for l in open(f'lp/{n}.st')}
        except Exception: L=[]
        bad=[st[int(t[2])] for t in L if t[3]=='?' and int(t[2])]; ok=sum(1 for t in L if t[3]!='?')
        if end or len(bad)>=KM or time.time()-t0>float(os.environ.get('RT','60')): break
    sec=[(float(t[4][:-1]),st.get(int(t[2]),'-')) for t in L]; sec.sort(reverse=True); sz=[t[9] for t in L if t[3]!='?'][-1:] if L else []
    try: os.killpg(p.pid,signal.SIGKILL)
    except Exception: pass
    p.wait(); slow=[w for s,w in sec if s>T*0.35 and w not in bad and w!='-']
    print(n,'오른칸',ok,'상자',sz,f'{time.time()-t0:.0f}초','막힘',' '.join(bad),'| 느림',' '.join(f'{w}:{s}' for s,w in sec[:6]),flush=True)
    mv=[w.split('/')[0] for w in bad+slow]; F=mv+[w for w in F if w.split('/')[0] not in mv]
    if not bad: break
print('차례',','.join(F))

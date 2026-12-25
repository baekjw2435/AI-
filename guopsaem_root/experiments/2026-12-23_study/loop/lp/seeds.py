"""seeds.py 이름앞 초 일꾼 씨앗시작 씨앗끝 "공통옵션" : 씨앗만 바꿔 앞 단계를 돌리고, 되살린 단계 수·막힌 묶음·뿌리 크기를 견준다(env*.sh 를 먼저 읽는다)"""
import sys,os,subprocess,time,signal
pre,mx,N,a,b,opt=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]; run={}; i=a; res=[]
NZ=[2,4,6,10,14,3]; DNs=[6000,3000,10000,20000]
def look(n):
    st={int(l.split()[0]):l.split()[1] for l in open(f'lp/{n}.st')}; ok=0; bad=[]; sz=0
    for l in open(f'lp/{n}.err'):
        if l.startswith('## 묶음'):
            t=l.split()
            if t[3]=='?': bad.append(st.get(int(t[2]),'0'))
            else: ok+=1
        elif l.startswith('## 뿌리'): sz=int(l.split()[2])
    return ok-1,sz,bad
while i<b or run:
    while len(run)<N and i<b:
        n=f'{pre}{i}'; env=dict(os.environ,ONE='1',DUMP=''); o=f'{opt};SEED {i*7+1};NOISE {NZ[i%6]};DN {DNs[i%4]}'
        p=subprocess.Popen([sys.executable,'lp/ld.py',n,os.environ['Y'],os.environ['Q'],os.environ['B'],os.environ['O'],str(int(mx)),'20000',o],env=env,stdout=open(f'lp/{n}.o','w'),stderr=subprocess.STDOUT,start_new_session=True); run[n]=(p,time.time()); i+=1
    time.sleep(0.5)
    for n,(p,t) in list(run.items()):
        if p.poll() is not None or time.time()-t>mx+8:
            try: os.killpg(p.pid,signal.SIGKILL)
            except Exception: pass
            p.wait(); del run[n]; r=look(n); res.append((r[0],-r[1],n)); print(n,'살림',r[0],'상자',r[1],'막힘',len(r[2]),' '.join(r[2][:12]),flush=True)
res.sort(reverse=True); print('가장 좋은 것',res[:4])

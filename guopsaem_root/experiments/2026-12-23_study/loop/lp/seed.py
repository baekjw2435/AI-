"""seed.py 이름앞 끝단계 최대초 일꾼 "옵션1" "옵션2" ... : 여러 씨앗으로 앞 단계만 돌려 뿌리 증명 크기를 견준다 (환경은 env2.sh)"""
import sys,os,subprocess,time,signal
pre,K,mx,N=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); opts=sys.argv[5:]; run={}; res=[]; i=0
def look(n):
    r=None; last=None
    try:
        for l in open(f'lp/{n}.err'):
            if l.startswith('## 묶음'): a=l.split(); last=(int(a[2]),a[6].strip(','))
            elif l.startswith('## 뿌리') and last: r=(last[0],last[1],int(l.split()[2]))
    except Exception: pass
    return r
while i<len(opts) or run:
    while len(run)<N and i<len(opts):
        n=f'{pre}{i}'; env=dict(os.environ,ONE='1',DUMP=''); 
        p=subprocess.Popen([sys.executable,'lp/ld.py',n,os.environ['Y'],os.environ['Q'],os.environ['B'],os.environ['O'],str(int(mx)),'20000',opts[i]],env=env,stdout=open(f'lp/{n}.o','w'),stderr=subprocess.STDOUT,start_new_session=True); run[n]=(p,time.time(),opts[i]); i+=1
    time.sleep(1)
    for n,(p,t,o) in list(run.items()):
        r=look(n)
        if p.poll() is not None or (r and r[0]>=K) or time.time()-t>mx+5:
            try: os.killpg(p.pid,signal.SIGKILL)
            except Exception: pass
            p.wait(); del run[n]; res.append((r,n,o)); print(n,r,o[-60:],flush=True)
res.sort(key=lambda t:(-(t[0][0] if t[0] else -1),t[0][2] if t[0] else 0)); print('가장 작은 것:',res[:3])

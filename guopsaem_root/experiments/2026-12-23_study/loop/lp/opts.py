"""opts.py 이름앞 초 일꾼 "쓴단어" "후보단어.." "옵션" : 받은 쪽의 후보 수마다 (그 수를 낸 뒤 상대 자리 = L 인가)를 계단으로 짧게 풀어 견준다"""
import sys,os,subprocess,time,signal
pre,mx,N,Q,CA,opt=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5].split(','),sys.argv[6]; todo=list(enumerate(CA)); run={}; res=[]
def look(n):
    L=[l.split() for l in open(f'lp/{n}.err') if l.startswith('## 묶음')]; st={int(l.split()[0]):l.split()[1] for l in open(f'lp/{n}.st')}
    ok=[t for t in L if t[3]!='?']; bad=[st.get(int(t[2]),'0') for t in L if t[3]=='?']; return len(ok)-1,(ok[-1][3] if ok else '-'),(ok[-1][ok[-1].index('상자')+1] if ok else '-'),(ok[-1][6] if ok else ''),st.get(len(ok),'끝'),bad[:3]
while todo or run:
    while todo and len(run)<N:
        i,w=todo.pop(0); QQ=Q; pw=w
        while ">" in w: a,_,w=w.partition(">"); QQ+=","+a
        n=f'{pre}{i}'; env=dict(os.environ,ONE='1',DUMP=''); p=subprocess.Popen([sys.executable,'lp/ld.py',n,w[-1],QQ+','+w,os.environ['B'],os.environ['O'],str(int(mx)),'20000',opt],env=env,stdout=open(f'lp/{n}.o','w'),stderr=subprocess.STDOUT,start_new_session=True); run[n]=(p,time.time(),pw)
    time.sleep(0.3)
    for n,(p,t,w) in list(run.items()):
        if p.poll() is not None or time.time()-t>mx+5:
            try: os.killpg(p.pid,signal.SIGKILL)
            except Exception: pass
            p.wait(); del run[n]
            try: r=look(n)
            except Exception as ex: r=(0,'오류',str(ex))
            print(n,w,'오른칸',*r,f'{time.time()-t:.0f}초',flush=True)

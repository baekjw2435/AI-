"""lad4.py 이름 일꾼수 첫증명 시간1 끝나는시각 묶음,.. : 막아 둔 락 들어오는 단어(lp/inr.txt)를 기대는 상자가 적은 묶음부터 climb19로 하나씩 되살린다. 막히면 건너뛰고 한 바퀴 뒤 시간을 두 배로 다시 한다"""
import sys,os,subprocess,time,collections
nm,N,cur,T,END,libs=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),float(sys.argv[5]),[x for x in sys.argv[6].split(',') if x]; own=[]; tried=collections.Counter(); k=int(os.environ.get('K0','0')); WF=os.environ.get('WF','lp/inr.txt'); BN=int(os.environ.get('BN','5000')) # 기대는 상자가 BN개 이하인 묶음은 먼저 한꺼번에 해 본다
BASE=os.environ.get('BASE0','lp/rsh.txt')
P=lambda *a: print(time.strftime('%H:%M:%S',time.gmtime(time.time()+9*3600)),*a,flush=True)
env=dict(os.environ,CAND=os.environ.get('CANDF','lp/sb.cand'),EXEP=os.environ.get('EXEP0','./lp/coreP11'),REM=os.environ.get('REM','2.2'),NODEP='1',SWEEP='1',LONG=os.environ.get('LONG','30'))
while True:
    r=subprocess.run(['python3','lp/dep.py',cur,BASE,WF],env={k:v for k,v in env.items() if k!='NODEP'},capture_output=True,text=True).stdout; D=[(int(l.split()[1]),l.split()[2]) for l in r.split('\n') if l[:1]=='@']; P(cur,'남은 묶음',len(D),' '.join(f"{w.split(',')[0]}{n}" for n,w in D)[:400])
    if not D: P('*** 모두 되살림 ***',cur); break
    if time.time()+120>END or os.path.exists(f'lp/{nm}.stop'): P('멈춤',cur); break
    z=[w for n,w in D if n==0]; E=[(n,w) for n,w in D if n]; m=min(tried[w] for _,w in E); f=[w for n,w in E if tried[w]==m]; b=[w for n,w in E if n<=BN] if BN and m==0 else []; bt=len(b)>1 and not tried['*'+','.join(b)]; w1=b if bt else f[:1]; w=','.join(z+w1); t=T*2**(0 if bt else tried[w1[0]]); t=min(t,int(END-time.time())); k+=1; g=f'{nm}{k}'; out=f'{nm}_{k}'
    subprocess.run(['python3','lp/climb19.py',g,N,cur,str(t),out,BASE],env=dict(env,WORD=w,NOSHR='' if k%4==0 else '1',LIB=','.join(libs+own[-3:])),stdout=open(f'lp/{g}.log','w'),stderr=subprocess.STDOUT)
    L=open(f'lp/{g}.log',errors='ignore').read().split('\n'); ok=os.path.exists(f'lp/{out}.chk') and 'ALL PROVED' in open(f'lp/{out}.chk').read(); a=[l.strip() for l in L if '푼 상자' in l or '되살림' in l or '줄이기' in l]; s=[l.strip() for l in L if '남은 상자' in l]
    P(' ','성공' if ok else '막힘',w[:60],f'{t}초 한도',' | '.join(a)[:200],'' if ok else (s[-1][:160] if s else L[-3:]))
    if os.path.exists(f'lp/{g}.lib.xz'): own.append(g)
    if ok: cur=out
    else: tried['*'+','.join(b) if bt else w1[0]]+=1

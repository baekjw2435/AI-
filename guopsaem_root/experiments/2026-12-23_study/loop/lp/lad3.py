"""lad3.py 이름 일꾼수 자리파일 끝나는시각(UTC 초) 묶음,.. 시간1 시간2.. : 막힌 자리들을 단어를 많이 쓴 쪽부터 par3로 함께 푼다. 한 자리에서 얻은 상자는 다음 자리에 물려준다.
첫 바퀴는 시간1초씩, 못 푼 것은 다음 바퀴에 시간2초씩 … . 환경 KX = 그 자리에서 더 쓰여야 하는 단어 수 한도(기본 8). 결과는 lp/이름.res"""
import sys,os,subprocess,time,re
nm,N,fn,END,libs=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),[x for x in sys.argv[5].split(',') if x]; TS=[int(x) for x in sys.argv[6:]]; KX=os.environ.get('KX','8'); BASE=os.environ.get('BASE0','lp/rsh.txt'); CERT=os.environ.get('CERT0','sa_0'); QB=os.environ.get('QB',os.environ.get('BLOCK',''))
P=lambda *a: print(time.strftime('%H:%M:%S',time.gmtime(time.time()+9*3600)),*a,flush=True); res=f'lp/{nm}.res'
it=[]
for l in open(fn):
    a=l.split()
    if len(a)==2: it.append((a[0][0],a[0][1:],a[1]))
it.sort(key=lambda z:-len(z[2].split(','))); done={}
if os.path.exists(res):
    for l in open(res): a=l.split(); a[1] in 'WL' and done.__setitem__((a[0],a[2]),a[1])
own=[f[:-7] for f in sorted(os.listdir('lp')) if re.fullmatch(rf'{nm}_\d+\.lib\.xz',f)]; k=len(own); P('자리',len(it),'이미 푼 것',len(done),'묶음',libs,own)
for T in TS:
    for y,want,u in it:
        if (y,u) in done: continue
        if time.time()+T+60>END or os.path.exists(f'lp/{nm}.stop'): P('멈춤'); sys.exit()
        k+=1; sv=f'{nm}_{k}'; g=f'{nm}g'; env=dict(os.environ,QY=y,QB=QB,QU=u,SAVE=sv,GEN=g,EXEP=os.environ.get('EXEP0','./lp/coreP12j'),LEM='2',XOPT='SEMI 0'); t=time.time()
        r=subprocess.run(['python3','lp/mkgen.py',g,KX,BASE,CERT,QB+','+u]+libs+own[-int(os.environ.get('NOWN','12')):],env={**env,'LIB':''},capture_output=True,text=True).stdout; nb=[l.split()[-1] for l in r.split('\n') if ' 끝 ' in l]; tg=time.time()-t
        lg=f'lp/{nm}.par.log'; subprocess.run(['python3','lp/par3.py',nm,N,CERT,str(T),f'{nm}_out',BASE],env=env,stdout=open(lg,'w'),stderr=subprocess.STDOUT); L=open(lg,errors='ignore').read().split('\n')
        a=[re.search(r'답 (\d+) ([WL?]) ([\d.]+)초',l) for l in L]; a=[x for x in a if x]; w=next((x for x in a if x.group(2) in 'WL'),None); s=[l.split('저장')[-1].strip() for l in L if '묶음 저장' in l]
        ans=w.group(2) if w else '?'; sec=w.group(3) if w else str(T); P(f'{y}{want}',len(u.split(',')),'→',ans,sec+'초','실은',nb,f'고르기 {tg:.0f}초','얻은',s,u if ans!='?' and ans!=want else ''); subprocess.run(f'rm -f /dev/shm/{nm}.*',shell=True)
        if os.path.exists(f'lp/{sv}.lib.xz'): own.append(sv)
        if w: done[y,u]=ans
        open(res,'a').write(f'{y} {ans} {u} {sec} {T}\n')
P('끝',len(done),'/',len(it))

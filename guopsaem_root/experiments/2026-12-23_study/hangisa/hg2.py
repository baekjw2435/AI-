import sys,time,subprocess,json; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); SY=list(D.T); fn,rev,LIM=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); out={}; t0=time.time(); e=A.Eng(list(D.al),{s:D.H[s] for s in D.T},1)
p=subprocess.Popen([A.build('coreW'),'1','30','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1); p.stdin.write(e.inp); L=SY[::-1] if rev else SY[:]
for T in (0.3,1,3,10,30,100,300):
    p.stdin.write(f'-2 {T}\n'); q=[]
    for s in L:
        if time.time()-t0>LIM: break
        p.stdin.write(f"{e.ix[s]} 0 \n"); p.stdin.flush(); r=p.stdout.readline().split()
        if not r: print('계산기 멈춤',s,p.poll(),flush=True); sys.exit(1)
        if r[0] in 'WL': out[s]=(r[0],T,round(time.time()-t0,1))
        else: q.append(s)
    L=[s for s in L if s not in out]; json.dump(out,open(fn,'w')); print(f'{time.time()-t0:.0f}초: 한도 {T}초까지 푼 음절 {len(out)}/100, 남은',''.join(L)[:60],flush=True)
    if not L or time.time()-t0>LIM: break

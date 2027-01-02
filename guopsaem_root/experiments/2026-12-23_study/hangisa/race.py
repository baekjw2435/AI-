"""race.py 음절 초 길잡이(없으면 -) PVI PVB [씨앗] : 빈 계산기에서 한 음절을 풀어 시간을 잰다"""
import sys,time,subprocess; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); s,T,m,a,b=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5]; sd=sys.argv[6] if len(sys.argv)>6 else '1'; e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1)
c=e.inp+f'-20 SEED {sd}\n'+(f'-75 {m}\n-20 PVI {a}\n-20 PVB {b}\n' if m!='-' else '')+f'-2 {T}\n{e.ix[s]} 0 \n'; t=time.time(); r=subprocess.run([A.build('coreW'),str(T),'30','3000','2'],input=c,capture_output=True,text=True); z=[l for l in r.stdout.splitlines() if l[:1] in 'WL?']; import resource; u=resource.getrusage(resource.RUSAGE_CHILDREN).ru_utime
print(s,'길잡이' if m!='-' else '그냥',a,b,'씨앗',sd,(z or ['계산기 멈춤 '+r.stderr[-80:]])[0].split()[0],f'{time.time()-t:.1f}초 계산 {u:.1f}초',flush=True)

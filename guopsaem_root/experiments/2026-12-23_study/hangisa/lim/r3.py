# 고친 사본으로 한 음절을 처음부터 푼다: 답, 본 자리 수, 길잡이가 쓰인 비율, 계산 시간
import sys,subprocess,re,resource; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); s,T,a,b,sd=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5]; e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1)
c=e.inp+f'-20 NOISE 3\n-20 SEED {sd}\n'+(f'-75 m3.txt\n-20 PVI {a}\n-20 PVB {b}\n' if a!='0' else '')+f'-2 {T}\n{e.ix[s]} 0 \n'; r=subprocess.run(['./coreG',str(T),'30','3000','2'],input=c,capture_output=True,text=True)
z=[l for l in r.stdout.splitlines() if l[:1] in 'WL?']; g=re.search(r'prior (\d+) guide (\d+)',r.stderr); n=re.search(r'nodes (\d+)',z[0]) if z else None; u=resource.getrusage(resource.RUSAGE_CHILDREN)
print(s,f'PVI {a} PVB {b} 씨앗 {sd}',z[0][0] if z else f'멈춤 {r.returncode}','자리',n and n[1],'길잡이 비율',g and round(int(g[2])/max(1,int(g[1])),2),f'계산 {u.ru_utime:.1f}초 메모리 {u.ru_maxrss//1024}MB',flush=True)

# 지금 계산기에 '이미 통한 단어부터'를 넣고 처음부터 푼다. 방식: 0 그냥 / h벌점 풀면서 배우기 / o벌점 미리 풀어 알아낸 단어(가장 유리한 조건)
import sys,subprocess,re,resource,os; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); s,T,m,sd=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4]; e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1); pen=float(m[1:]) if m!='0' else 0; fn=f'hg_{e.ix[s]}_{sd}.txt'; of=f'hg_{e.ix[s]}_{3-int(sd)}.txt'
c=e.inp+f'-20 NOISE 3\n-20 SEED {sd}\n'+(f'-76 {of}\n' if m[0]=='o' else '')+(f'-20 HPEN {pen}\n' if pen else '')+f'-2 {T}\n{e.ix[s]} 0 \n'+(f'-77 {fn}\n' if m=='0' else ''); r=subprocess.run(['./coreH',str(T),'30','3000','2'],input=c,capture_output=True,text=True)
z=[l for l in r.stdout.splitlines() if l[:1] in 'WL?']; n=re.search(r'nodes (\d+)',z[0]) if z else None; u=resource.getrusage(resource.RUSAGE_CHILDREN); h=re.search(r'벌점 (\d+)',r.stderr)
print(s,m,'씨앗',sd,z[0][0] if z else f'멈춤 {r.returncode} {r.stderr[-100:]}','자리',n and n[1],'벌점 준 횟수',h and h[1],f'계산 {u.ru_utime:.1f}초',flush=True)

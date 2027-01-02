# hl.py 음절 길목음절 이기려는쪽 층들 초 : 한 계산기 안에서 층을 차례로 풀며(밝혀진 상자는 이어 씀) 층마다 자리와 시간을 잰다
import sys,subprocess,re; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); s,h,lt,ks,T=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],float(sys.argv[5]); e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1)
c=e.inp+f'-2 {T}\n'
if h!='-': c+=f'-20 HUB {e.ix[h]}\n-20 LT {lt}\n'
for k in ks.split(','): c+=(f'-20 LK {k}\n' if h!='-' else '')+f'{e.ix[s]} 0 \n'
r=subprocess.run(['./coreL2',str(T),'30','3000','2'],input=c,capture_output=True,text=True); o=[]
for k,l in zip(ks.split(','),[l for l in r.stdout.splitlines() if l[:1] in 'WLN?']): o.append(f"{k}층 {l[0]} {int(re.search(r'nodes (\d+)',l)[1]):,} {re.findall(r'([\d.]+)s p ',l)[0]}초")
print(s,'길목',h,'쪽',lt,'|',' | '.join(o),r.stderr[-80:] if not o else '',flush=True)

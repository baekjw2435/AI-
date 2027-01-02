# 가장 유리한 조건: 한 번 풀어 증명 나무에서 이긴 쪽이 실제로 둔 단어만 뽑고(U), 다른 순서로 처음부터 다시 풀 때 이긴 쪽은 U 밖의 단어에 벌점을 준다
import sys,subprocess,re,os; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); s,T=sys.argv[1],float(sys.argv[2]); e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1); ix=e.ix[s]; E=len(e.G)
def run(c): r=subprocess.run(['./coreH',str(T),'30','3000','2'],input=e.inp+c,capture_output=True,text=True); z=[l for l in r.stdout.splitlines() if l[:1] in 'WL?']; return z[0] if z else f'멈춤 {r.returncode}',r
nod=lambda z:int(re.search(r'nodes (\d+)',z)[1]); sec=lambda z:re.findall(r'([\d.]+)s p ',z)[0]
def U(sd):
    fn=f'pf_{ix}_{sd}.txt'; p=subprocess.Popen(['./coreH',str(T),'30','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); p.stdin.write(e.inp+f'-20 NOISE 3\n-20 SEED {sd}\n-2 {T}\n{ix} 0 \n'); p.stdin.flush(); z=''
    while z[:1] not in('W','L','?'): z=p.stdout.readline()
    i=re.search(r' id (\d+) :',z)[1]; p.stdin.write(f'-3 {fn} 1 {i}\n'); p.stdin.close(); p.stdout.read(); p.wait(); ch={}; res={}
    for l in open(fn):
        a,b=l.split('|'); a=a.split(); res[int(a[0])]=int(a[2]); ch[int(a[0])]=[tuple(map(int,x.split(','))) for x in b.split()]
    os.remove(fn); rt=int(i); win=1-res[rt]; st=[(rt,0)]; sn={(rt,0)}; u=set(); # 짝수 깊이 = 뿌리에서 받은 쪽 차례
    P=0 if res[rt]==1 else 1
    while st:
        b,d=st.pop()
        for g,c in ch.get(b,[]):
            if d==P and g>=0: u.add(g)
            if c in ch and (c,1-d) not in sn: sn.add((c,1-d)); st.append((c,1-d))
    return z,u,P,len(ch)
for sd in (1,2):
    z,u,P,nb=U(sd); fn=f'u_{ix}_{sd}.txt'; open(fn,'w').write('\n'.join(' '.join('1' if (i!=P or g in u) else '0' for g in range(E)) for i in range(2))+'\n'); o=[]
    zz,_=run(f'-20 NOISE 3\n-20 SEED {3-sd}\n-2 {T}\n{ix} 0 \n')
    for pen in (5,40): y,r=run(f'-20 NOISE 3\n-20 SEED {3-sd}\n-76 {fn}\n-20 HPEN {pen}\n-20 HSIDE {P}\n-2 {T}\n{ix} 0 \n'); o.append(f'벌점{pen} {y[0]} {nod(y)} {sec(y)}초 (벌점 {re.search("벌점 ([0-9]+)",r.stderr)[1]}번)')
    print(s,'증명 상자',nb,'이긴 쪽이 둔 단어',len(u),'/',E,'| 그냥',zz[0],nod(zz),sec(zz)+'초','|',' | '.join(o),flush=True)

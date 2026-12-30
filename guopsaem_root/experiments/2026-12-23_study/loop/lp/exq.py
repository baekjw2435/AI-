"""exq.py 이름 바탕 초 몇개 씨 "옵션1" "옵션2".. : 어려운 자리 표본을 옵션마다 따로 풀어 본다(M 하나에서 갈라 낳음)"""
import sys,os,time,subprocess,random,select,collections; import numpy as np
sys.path[:0]=['.','lp','cross']; import eng,nbase,bxf
A,BN,T,K,SD=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); OPS=sys.argv[6:]; E=os.environ; L='lp/'; FD=f'/dev/shm/exq_{os.getpid()}'; os.makedirs(FD); BLK=[w for w in subprocess.run(['python3','lp/cls.py',E['CLS'],BN],capture_output=True,text=True).stdout.strip().split(',') if w]
Zo=open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0'); opt="SEMI 0;LIVE 60000;"+Zo+";EXPN 0;EXW 0;LV1 12000000"
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); e=eng.Eng([],E.get('CZ','./lp/coreZ52'),secs=100000,tt=6,opts=opt); M=e.p
def say(s): M.stdin.write(s+'\n'); M.stdin.flush()
d=np.load(f'{L}{A}.hs.npz',allow_pickle=True); ld=[str(x) for x in d['lent']]; allw={e.gi[w] for w in BLK}
for b in ld: allw|={e.gi[w.split('/')[0]] for l in open(f'{L}{b}.all') for w in l.split()}
say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}")
for b in ld: t,big=bxf.share(b); say(f'-61 {t}'); NB=int(M.stdout.readline().split()[2])
say(f'-72 {L}{A}.hd {NB}'); print('읽음',M.stdout.readline().split()[:3],flush=True)
o=nbase.load(f'lp/{BN}.ck'); n=o.n; pre=[e.gi[w] for w in E['PRE'].split(',')]+[z for w in BLK for z in [e.gi[w]] for _ in range(len(e.g[z]))]; av=[len(g) for g in e.g]
for g in pre: av[g]-=1
nbase.legal(o,av); V=np.full(n,-1,np.int8); xs=d['xs']; V[xs[xs<n]]=1; tr=d['tr'][:n]; LV=np.zeros(n,np.int8); fr=[o.root]; LV[o.root]=1
while fr:
    q=[]
    for x in fr:
        for z in o.kn[o.ptr[x]:o.ptr[x+1]]:
            if not LV[z] and V[z]<0: LV[z]=1; q.append(z)
    fr=q
LO=float(E.get('LO','0.45')); HI=float(E.get('HI','99')); h=[int(x) for x in np.nonzero(LV)[0] if LO<=tr[x]<=HI]; R=random.Random(SD); g=collections.defaultdict(list); [g[int(o.y[x]),int(o.r[x])].append(x) for x in h]; ks=sorted(g); R.shuffle(ks); [R.shuffle(v) for v in g.values()]; S=[]
while len(S)<min(K,len(h)):
    for k in ks:
        if g[k] and len(S)<K: S.append(g[k].pop())
print('어려운 자리',len(h),'표본',len(S),flush=True); kid=[]
for i,op in enumerate(OPS):
    a,b=f'{FD}/{i}i',f'{FD}/{i}o'; os.mkfifo(a); os.mkfifo(b); say(f'-70 {a} {b}'); M.stdout.readline(); w=open(a,'w'); r=open(b); r.readline(); [w.write(f"-20 {z.split()[0]} {z.split()[1]}\n") for z in op.split(';') if z.strip()]; w.flush(); kid.append([w,r,op,0,{},time.time()])
def nxt(k):
    x=S[k[3]]; u=pre+nbase.path(o,x); k[0].write(f"-60 {o.y[x]} {len(u)} {' '.join(map(str,u))} 0 {T} 20000\n"); k[0].flush(); k[5]=time.time()
for k in kid: nxt(k)
on=list(kid)
while on:
    for r in select.select([k[1] for k in on],[],[])[0]:
        k=next(z for z in on if z[1] is r); a=k[1].readline().split(); k[4][k[3]]=(a[0],time.time()-k[5],int(a[2]) if a[0]!='?' else -1); k[6:]=a[4:6]; k[3]+=1
        if k[3]<len(S): nxt(k)
        else: on.remove(k)
for k in kid: print(f"{k[2] or '기본':40s} 푼 것 {sum(v[0]!='?' for v in k[4].values())}/{len(S)} 시간 {sum(v[1] for v in k[4].values()):.0f}초 샘 {k[6:]} |",' '.join(f"{e.S[o.y[S[i]]]}{'WL'[1-int(o.r[S[i]])]}{'·' if v[0]=='?' else v[0]+format(v[1],'.1f')}" for i,v in sorted(k[4].items()))[:400],flush=True)
if E.get('DUMP'):      # 풀린 것 몇 개를 적어 검사에 넘긴다
    k=kid[int(E['DUMP'])]; q=sorted([(v[2],i) for i,v in k[4].items() if v[0]!='?'],reverse=True)[:int(E.get('DN_','2'))]
    for j,(z,i) in enumerate(q):
        k[0].write(f"-64 lp/xd{j}.ck 1 {z}\n"); k[0].flush(); k[1].readline(); x=S[i]; c=collections.Counter(); us=[]
        for g_ in [e.gi[w] for w in E['PRE'].split(',')]+nbase.path(o,x): us.append(e.g[g_][c[g_]]); c[g_]+=1
        open(f'lp/xd{j}.arg','w').write(f"{e.S[o.y[x]]} {k[4][i][0]} {','.join(us)} {','.join(BLK)}")
        print('적음',j,e.S[o.y[x]],k[4][i][:2],os.path.getsize(f'lp/xd{j}.ck')//10**6,'MB')
M.kill(); subprocess.run(['rm','-rf',FD])

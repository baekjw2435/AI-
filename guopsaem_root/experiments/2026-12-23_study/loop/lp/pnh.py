"""pnx.py 이름 바탕 초 몇개 씨 "옵션".. : 지금 막고 있는 바탕 자리 표본을 옵션마다 일꾼 하나씩 갈라 동시에 풀어 본다. 환경 BLK REV PRE CZ DUMP(옵션 번호)"""
import sys,os,time,subprocess,random,collections,select; import numpy as np
sys.path[:0]=['.','lp','cross']; import eng,nbase,bxf,hl
A,BN,T,K,SD=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); OPS=sys.argv[6:]; E=os.environ; P=eng.subprocess.Popen; e,o,n0,Y,R,KS,KL,KN,TR,V,LL,rd,path=hl.load(A,BN); eng.subprocess.Popen=P
BLK=[w for w in E['BLK'].split(',') if w]; pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in BLK for g in [e.gi[w]] for _ in e.g[g]]; d=np.load(f'lp/{A}.hs.npz',allow_pickle=True)
bk=lambda x: o.kn[o.ptr[x]:o.ptr[x+1]]; h=[int(x) for x in np.nonzero((LL[:n0]==1)&(V[:n0]<0))[0] if all(V[z]>=0 for z in bk(x))]; DEP=np.zeros(n0,np.int32); H=np.zeros(n0,np.int32)
for x in o.topo[o.topo>=0]:
    q=[H[z]+1 for z in bk(x) if V[z]<0]
    if q: H[x]=max(q)
al=np.nonzero((LL[:n0]==1)&(V[:n0]<0)&(TR[:n0]>=float(E.get("LO","0"))))[0]; RG=random.Random(SD); lo=[(0,3),(4,10),(11,25),(26,60),(61,999)]; h=[]
for a_,b_ in lo: q=al[(H[al]>=a_)&(H[al]<=b_)]; print('높이',a_,b_,'자리',len(q)); h+=[int(x) for x in RG.sample(q.tolist(),min(K//5,len(q)))]
RG.shuffle(h)
Zo=open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0'); opt="SEMI 0;LIVE 60000;"+Zo+";EXPN 0;EXW 0;LV1 12000000;NEAR 0;DN 300000;NDN 300000"
eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open('lp/pnx.err','w'))); e2=eng.Eng([],E.get('CZ','./lp/coreZ60'),secs=100000,tt=6,opts=opt); M=e2.p
def say(s): M.stdin.write(s+'\n'); M.stdin.flush()
ld=[str(x) for x in d['lent']]; allw=set(e.gi[w] for w in BLK)
for b in ld: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}")
for b in ld: t,_=bxf.share(b); say(f'-61 {t}'); NB=int(M.stdout.readline().split()[2])
say(f'-72 lp/{A}.hd {NB}'); M.stdout.readline(); E.get('PV') and (say('-75 '+E['PV']),print('배운 것',M.stdout.readline().strip())); FD=f'/dev/shm/pnx{os.getpid()}'; os.makedirs(FD); kid=[]; print('막는 자리 표본',len(h),flush=True); LIM=float(E.get('LIM','60')); t9=time.time()
for i,op in enumerate(OPS):
    a,b=f'{FD}/{i}i',f'{FD}/{i}o'; os.mkfifo(a); os.mkfifo(b); say(f'-70 {a} {b}'); M.stdout.readline(); w=open(a,'w'); r=open(b); r.readline(); [w.write(f"-20 {z.split()[0]} {z.split()[1]}\n") for z in op.split(';') if z.strip()]; w.flush(); kid.append([w,r,op,0,{},0])
def nxt(k): x=h[k[3]]; u=pre+path(x); k[0].write(f"-60 {Y[x]} {len(u)} {' '.join(map(str,u))} 0 {T} {20000+int(R[x])}\n"); k[0].flush(); k[5]=time.time()
for k in kid: nxt(k)
on=list(kid)
while on:
    for r in select.select([k[1] for k in on],[],[])[0]:
        k=next(z for z in on if z[1] is r); a=k[1].readline().split(); k[4][k[3]]=(a[0],time.time()-k[5],int(a[2]) if a[0]!='?' else -1,a[4:6]); k[3]+=1
        if k[3]<len(h) and time.time()-t9<LIM: nxt(k)
        else: on.remove(k)
m=min(len(k[4]) for k in kid)
for k in kid: q=[v for i,v in k[4].items()]; ok=[v for v in q if v[0]!='?']; by=collections.defaultdict(lambda:[0,0]); [by.__getitem__(next(q for q in lo if q[0]<=H[h[i]]<=q[1])).__setitem__(v[0]=='?',by[next(q for q in lo if q[0]<=H[h[i]]<=q[1])][v[0]=='?']+1) for i,v in k[4].items()]; print('높이별 [푼,못푼]',dict(by)); print(f"{k[2] or '기본':44s} 푼 {len(ok)}/{len(q)} {sum(v[1] for v in q):.0f}초 (같은 {m}개: {sum(k[4][i][0]!='?' for i in range(m))}) 뒤집힘 {sum((v[0]=='W')!=bool(R[h[i]]) for i,v in k[4].items() if v[0]!='?')} 샘 {q[-1][3]} 푼 시간 중간 {np.median([v[1] for v in ok] or [0]):.2f} |",' '.join(f"{e.S[Y[h[i]]]}{'·' if v[0]=='?' else format(v[1],'.1f')}" for i,v in sorted(k[4].items()))[:260],flush=True)
if E.get('DUMP'):
    k=kid[int(E['DUMP'])]; q=[(i,v) for i,v in k[4].items() if v[0]!='?'][:int(E.get('DN_','4'))]
    for j,(i,v) in enumerate(q):
        k[0].write(f"-64 lp/xd{j}.ck 1 {v[2]}\n"); k[0].flush(); k[1].readline(); c=collections.Counter(); us=[]
        for g_ in [e.gi[w] for w in E['PRE'].split(',')]+path(h[i]): us.append(e.g[g_][c[g_]]); c[g_]+=1
        open(f'lp/xd{j}.arg','w').write(f"{e.S[Y[h[i]]]} {v[0]} {','.join(us)} {','.join(BLK)}")
M.kill(); subprocess.run(['rm','-rf',FD])

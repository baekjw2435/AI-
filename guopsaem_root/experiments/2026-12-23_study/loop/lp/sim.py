"""sim.py: 바닥의 어려운 자리 몇 개를 차례로 오래 풀고, 하나 풀 때마다 나머지가 짧은 물음으로 따라 풀리는지 본다"""
import sys,os,time,subprocess,random,collections; import numpy as np
sys.path[:0]=['.','lp','cross']; import eng,nbase,bxf,hl
A,BN,LO,T,LIM=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); LT=sys.argv[6]; E=os.environ; P=eng.subprocess.Popen; e,o,n0,Y,R,KS,KL,KN,TR,V,LL,rd,path=hl.load(A,BN); eng.subprocess.Popen=P
BLK=[w for w in E['BLK'].split(',') if w]; pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in BLK for g in [e.gi[w]] for _ in e.g[g]]; d=np.load(f'lp/{A}.hs.npz',allow_pickle=True)
bk=lambda x: o.kn[o.ptr[x]:o.ptr[x+1]]; td=set(d['tdo'].tolist()); h=[int(x) for x in np.nonzero((LL[:n0]==1)&(V[:n0]<0)&(TR[:n0]>=LO))[0] if all(V[z]>=0 for z in bk(x)) and e.S[Y[x]] in LT]
print('자리',len(h),collections.Counter((e.S[Y[x]],int(R[x])) for x in h)); random.Random(3).shuffle(h); h=h[:int(E.get('K','24'))]
Zo=open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0'); opt="SEMI 0;LIVE 60000;"+Zo+";EXPN 0;EXW 0;LV1 12000000;NEAR 0;DN 300000;NDN 300000;PNS 1;PNQ 2000"
eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open('lp/sim.err','w'))); e2=eng.Eng([],E.get('CZ','./lp/coreZ60'),secs=100000,tt=6,opts=opt); M=e2.p
def say(s): M.stdin.write(s+'\n'); M.stdin.flush()
ld=[str(x) for x in d['lent']]; allw=set(e.gi[w] for w in BLK)
for b in ld: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}")
for b in ld: t,_=bxf.share(b); say(f'-61 {t}'); NB=int(M.stdout.readline().split()[2])
say(f'-72 lp/{A}.hd {NB}'); M.stdout.readline(); E.get('PV') and (say('-75 '+E['PV']),print('배운 것',M.stdout.readline().strip())); t9=time.time()
def q(x,t): u=pre+path(x); say(f"-60 {Y[x]} {len(u)} {' '.join(map(str,u))} 0 {t} {20000+int(R[x])}"); return M.stdout.readline().split()
for x in h[:6]: print(e.S[Y[x]],'우리' if R[x] else '상대',' '.join(e.g[g][0] for g in path(x))[-110:])
left=list(h)
while left and time.time()-t9<LIM:
    x=left.pop(0); t=time.time(); a=q(x,T); dt=time.time()-t; ok=a[0]!='?'; f=[]; t=time.time()
    if ok: f=[z for z in left if q(z,0.1)[0]!='?']; left=[z for z in left if z not in f]
    print(f"{e.S[Y[x]]} {a[0]} {dt:.1f}초 → 따라 풀린 것 {len(f)} ({time.time()-t:.1f}초) 남은 {len(left)}",flush=True)
M.kill()

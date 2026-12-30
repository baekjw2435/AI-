"""pnx.py 이름 바탕 초 몇개 씨 "옵션".. : 지금 막고 있는 바탕 자리 표본을 옵션마다 일꾼 하나씩 갈라 동시에 풀어 본다. 환경 BLK REV PRE CZ DUMP(옵션 번호)"""
import sys,os,time,subprocess,random,collections,select; import numpy as np
sys.path[:0]=['.','lp','cross']; import eng,nbase,bxf,hl
A,BN,T,K,SD=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); OPS=sys.argv[6:]; E=os.environ; P=eng.subprocess.Popen; e,o,n0,Y,R,KS,KL,KN,TR,V,LL,rd,path=hl.load(A,BN); eng.subprocess.Popen=P
BLK=[w for w in E['BLK'].split(',') if w]; pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in BLK for g in [e.gi[w]] for _ in e.g[g]]; d=np.load(f'lp/{A}.hs.npz',allow_pickle=True)
bk=lambda x: o.kn[o.ptr[x]:o.ptr[x+1]]; h=[int(x) for x in np.nonzero((LL[:n0]==1)&(V[:n0]<0))[0] if all(V[z]>=0 for z in bk(x))]; h=[x for x in h if TR[x]>=float(E.get("LO","0.09")) and (e.S[Y[x]] in E['LT'])]; random.Random(SD).shuffle(h); h=h[:K]
Zo=open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0'); opt="SEMI 0;LIVE 60000;"+Zo+";EXPN 0;EXW 0;LV1 12000000;NEAR 0;DN 300000;NDN 300000"
eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open('lp/pne.err','w'))); e2=eng.Eng([],E.get('CZ','./lp/coreZ62'),secs=100000,tt=6,opts=opt); M=e2.p
def say(s): M.stdin.write(s+'\n'); M.stdin.flush()
ld=[str(x) for x in d['lent']]; allw=set(e.gi[w] for w in BLK)
for b in ld: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}")
for b in ld: t,_=bxf.share(b); say(f'-61 {t}'); NB=int(M.stdout.readline().split()[2])
say(f'-72 lp/{A}.hd {NB}'); rr=M.stdout.readline().split(); NB=int(rr[2]); E.get('UR') and (say('-76 '+E['UR']+' 1000 '+E.get('SK','48')),print('색인',M.stdout.readline().strip())); E.get('PV') and (say('-75 '+E['PV']),print('배운 것',M.stdout.readline().strip())); say('-20 PNS 2'); BB=NB+0; [say(f"-20 {z.split()[0]} {z.split()[1]}") for op in OPS for z in op.split(';') if z.strip()]
for x in h:
    u=pre+path(x); say(f"-60 {Y[x]} {len(u)} {' '.join(map(str,u))} 0 {T} {20000+int(R[x])}"); a=M.stdout.readline().split(); p_=[]
    if a[0]=='P': p_=a; a=M.stdout.readline().split()
    if a[0]!='?': say(f'-71 lp/pne.tmp {BB} 1 {a[2]}'); print('새 상자',M.stdout.readline().split()[:6],end=' ')
    print('■',e.S[Y[x]],'우리' if R[x] else '상대',' '.join(e.g[g][0] for g in path(x))[-160:],'→',a[0],a[3]); 
    if p_:
        i=p_.index('|'); j=p_.index(';'); f=lambda q:(lambda z:f'{e.g[int(z[0])][0]}'+''.join('('+z[1]+' '+z[2]+')' if len(z)>2 and '/' in z[2] else '('+(['','','이김','짐'][int(z[2])] if int(z[2])>=2 else z[1])+')' for _ in [0]))(q.split(':')); print('   자리',p_[1],'나눔',p_[2],'푼',p_[3],'깊이',p_[4],'값',p_[5],'| 길',' '.join(map(f,p_[i+1:j]))[:900]); print('   뿌리의 수',' '.join(map(f,p_[j+1:]))[:300],flush=True)
M.kill()

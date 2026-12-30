"""dgx.py 이름 바탕 글자 결과(0/1) 몇개 초 : 막힌 자리마다 다음 수 하나하나의 상태(이미 덮임/짧게 풀림/안 풀림)를 본다. 환경 BLK REV PRE CZ"""
import sys,os,time,subprocess,random,collections; import numpy as np
sys.path[:0]=['.','lp','cross']; import eng,nbase,bxf,hl
A,BN,YL,RS_,K,T=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]); E=os.environ; P=eng.subprocess.Popen; e,o,n0,Y,R,KS,KL,KN,TR,V,LL,rd,path=hl.load(A,BN); eng.subprocess.Popen=P
BLK=[w for w in E['BLK'].split(',') if w]; pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in BLK for g in [e.gi[w]] for _ in e.g[g]]
h=[x for x in rd if TR[x]>=0.09]; random.Random(5).shuffle(h); h=h[:K]
Zo=open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0'); opt="SEMI 0;LIVE 60000;"+Zo+";EXPN 0;EXW 0;LV1 12000000;NEAR 0;DN 300000;NDN 300000"
eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); e2=eng.Eng([],E.get('CZ','./lp/coreZ55'),secs=100000,tt=6,opts=opt); M=e2.p
def say(s): M.stdin.write(s+'\n'); M.stdin.flush()
d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); ld=[str(x) for x in d['lent']]; allw=set(e.gi[w] for w in BLK)
for b in ld: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}")
for b in ld: t,_=bxf.share(b); say(f'-61 {t}'); NB=int(M.stdout.readline().split()[2])
say(f'-72 lp/{A}.hd {NB}'); M.stdout.readline(); print('자리',len(h),flush=True); t9=time.time(); C=collections.Counter()
def ask(y,u,l): say(f"-60 {y} {len(u)} {' '.join(map(str,u))} 0 {l} 20000"); return M.stdout.readline().split()
D=collections.defaultdict(list)
for x in h:
    u=pre+path(x); c=collections.Counter(u); y=e.S[Y[x]]
    for g in range(len(e.g)):
        if c[g]<len(e.g[g]) and y in eng.acc[e.g[g][0]]:
            z=e.ix[e.g[g][0][-1]]; a=ask(z,u+[g],0.003); D['첫'+('?' if a[0]=='?' else 'O')].append(float(a[3][:-1]))
            if a[0]!='?': b=ask(z,u+[g],0.003); D['또'].append(float(b[3][:-1])); D['글자 '+e.S[z]].append(float(b[3][:-1]))
            if len(D['첫O'])>1500 or time.time()-t9>40: break
for k_,v in sorted(D.items(),key=lambda q:-len(q[1]))[:16]: v=np.array(v)*1000; print(k_,len(v),'평균 %.2fms 중간 %.2f 90%% %.2f'%(v.mean(),np.median(v),np.percentile(v,90)))
M.kill()

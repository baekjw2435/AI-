"""dgx.py 이름 바탕 글자 결과(0/1) 몇개 초 : 막힌 자리마다 다음 수 하나하나의 상태(이미 덮임/짧게 풀림/안 풀림)를 본다. 환경 BLK REV PRE CZ"""
import sys,os,time,subprocess,random,collections; import numpy as np
sys.path[:0]=['.','lp','cross']; import eng,nbase,bxf,hl
A,BN,YL,RS_,K,T=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]); E=os.environ; P=eng.subprocess.Popen; e,o,n0,Y,R,KS,KL,KN,TR,V,LL,rd,path=hl.load(A,BN); eng.subprocess.Popen=P
BLK=[w for w in E['BLK'].split(',') if w]; pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in BLK for g in [e.gi[w]] for _ in e.g[g]]
h=[x for x in rd if TR[x]>=0.4 and R[x]==RS_]; print("모두",collections.Counter((e.S[Y[x]],int(R[x])) for x in rd if TR[x]>=0.4).most_common(24)); random.Random(int(E.get("SD","7"))).shuffle(h); h=h[:K]
Zo=open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0'); opt="SEMI 0;LIVE 60000;"+Zo+";EXPN 0;EXW 0;LV1 12000000;NEAR 0;DN 300000;NDN 300000"
eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); e2=eng.Eng([],E.get('CZ','./lp/coreZ53'),secs=100000,tt=6,opts=opt); M=e2.p
def say(s): M.stdin.write(s+'\n'); M.stdin.flush()
d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); ld=[str(x) for x in d['lent']]; allw=set(e.gi[w] for w in BLK)
for b in ld: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}")
for b in ld: t,_=bxf.share(b); say(f'-61 {t}'); NB=int(M.stdout.readline().split()[2])
say(f'-72 lp/{A}.hd {NB}'); M.stdout.readline(); print('자리',len(h),flush=True); t9=time.time(); C=collections.Counter()
def ask(y,u,l): say(f"-60 {y} {len(u)} {' '.join(map(str,u))} 0 {l} 20000"); return M.stdout.readline().split()
for x in h:
    if time.time()-t9>float(E.get('LIM','60')): break
    u=pre+path(x); c=collections.Counter(u); r={'덮임':[], '풀림':[], '안풀림':[]}; y=e.S[Y[x]]
    for g in range(len(e.g)):
        if c[g]<len(e.g[g]) and y in eng.acc[e.g[g][0]]:
            z=e.ix[e.g[g][0][-1]]; a=ask(z,u+[g],0.003); t=time.time(); k='덮임'
            if a[0]=='?': a=ask(z,u+[g],T); k='안풀림' if a[0]=='?' else '풀림'
            r[k].append(e.g[g][0]+('' if a[0]=='?' else a[0])+(f'{time.time()-t:.1f}' if k=='풀림' else ''))
    for w in r['안풀림']: C[w]+=1
    print(len(path(x)),' '.join(e.g[g][0] for g in path(x))[-90:],'\n    덮임',len(r['덮임']),' '.join(r['덮임'])[:60],'| 풀림',' '.join(r['풀림'])[:120],'| 안풀림',' '.join(r['안풀림'])[:160],flush=True)
print(C.most_common(20)); M.kill()

"""hd1.py 이름 상자 초 옵션 번호.. : 남은 자리 가운데 어려운 것을 골라 (글자=TARGET) 하나씩 길게 푼다"""
import sys,struct,os,time,subprocess,pickle; sys.path[:0]=['.','lp','cross']; import base,eng
A,bx,T,OP=sys.argv[1:5]; idx=[int(i) for i in sys.argv[5:]]; bn=os.environ['BASE']; T=float(T); tg=os.environ.get('TARGET','꽝'); t0=time.time()
B,root,par=base.load(f'lp/{bn}.ck'); S=pickle.load(open(f'lp/{A}.state','rb')); OK=S['ok']; BLK=[w for w in os.environ['BLK'].split(',') if w]
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0;"+OP
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open(f'lp/{A}_{idx[0]}_{os.getpid()}.e','w'))); e=eng.Eng([],'./lp/coreZ48c',secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P
allw={e.gi[w] for w in BLK}
for b in {bn,bx}: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x_=sorted(allw); e.p.stdin.write(f"-63 {len(x_)} {' '.join(map(str,x_))}\n"); hb=open(f'lp/{bx}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/{A}_{os.getpid()}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); del hb; e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in BLK for g in [e.gi[w]] for _ in range(len(e.g[g]))]
L=[x for x in S['live'] if e.S[B[x][0]]==tg and B[x][1]==1 and x not in OK and all(z in OK for g,z in B[x][2])]; L.sort(key=lambda x:(-len(base.path(par,x)),x)); print('대상',len(L),f'{time.time()-t0:.0f}초',flush=True); ids=[]
for i in idx:
    if i>=len(L): continue
    x=L[i]; pp=pre+base.path(par,x); t1=time.time(); e.p.stdin.write(f"-60 {B[x][0]} {len(pp)} {' '.join(map(str,pp))} 0 {T} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); print(i,len(base.path(par,x)),' '.join(e.g[g][0] for g in base.path(par,x))[-60:],a[:4],f'{time.time()-t1:.0f}초',flush=True)
    if a[0] in 'WL': ids.append(int(a[2]))
sv=f'{A}h{idx[0]}'; e.p.stdin.write(f"-64 lp/{sv}.ck {len(ids)} {' '.join(map(str,ids))}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{sv}.all','w').write('\n'.join('/'.join(e.g[g]) for g in x_)); e.p.kill()

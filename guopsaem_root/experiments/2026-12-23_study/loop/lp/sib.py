"""sib.py 이름 "더 쓴 단어(쇄 자리까지)" 초 "상자" : 쇄에서 쇄쇄를 낸 뒤 상대의 답마다 우리가 이기는지"""
import sys,struct,os,time,subprocess; sys.path[:0]=['.','lp','cross']; import eng
A,U,T,BX=sys.argv[1:5]; bxs=[b for b in BX.split(',') if b]; T=float(T); BLK=[w for w in os.environ['BLK'].split(',') if w]
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0;S0 0"
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open(f'lp/{A}.e','w'))); e=eng.Eng([],'./lp/coreZ48c',secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P
allw={e.gi[w] for w in BLK}
for b in bxs: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x_=sorted(allw); e.p.stdin.write(f"-63 {len(x_)} {' '.join(map(str,x_))}\n")
for b in bxs:
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/{A}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); del hb; e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
u=[e.gi[w] for w in os.environ['PRE'].split(',')+U.split(',') if w]; bl=[g for w in BLK for g in [e.gi[w]] for _ in range(len(e.g[g]))]; ids=[]
import collections; cn=collections.Counter(u)
for i,g in enumerate(e.g):
    if not any('쇄' in eng.acc[w] for w in g) or g[0] in BLK or cn[i]>=len(g): continue
    y=g[0][-1]
    if y not in e.ix: print(g[0],'→',y,'정해진 글자',e.val.get(y)); continue
    uu=u+[i]+bl; t0=time.time(); e.p.stdin.write(f"-60 {e.ix[y]} {len(uu)} {' '.join(map(str,uu))} 0 {T} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); print(g[0],'→',y,'우리',a[0],f'{time.time()-t0:.1f}초',flush=True)
    if a[0] in 'WL': ids.append(int(a[2]))
e.p.stdin.write(f"-64 lp/{A}.ck {len(ids)} {' '.join(map(str,ids))}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{A}.all','w').write('\n'.join('/'.join(e.g[g]) for g in x_)); e.p.kill()

"""hd2.py 이름 글자 "더 쓴 단어" 초 "상자" 옵션 : BASE 의 막은 묶음(+BLK 있으면 그것)에서 한 자리를 길게 푼다"""
import sys,struct,os,time,subprocess; sys.path[:0]=['.','lp','cross']; import base,eng
A,y,U,T,BX,OP=sys.argv[1:7]; bxs=[b for b in BX.split(',') if b]; T=float(T); t0=time.time(); BLK=[w for w in os.environ['BLK'].split(',') if w]
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0;"+OP
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open(f'lp/{A}.e','w'))); e=eng.Eng([],'./lp/coreZ48c',secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P
allw={e.gi[w] for w in BLK}
for b in bxs: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x_=sorted(allw); e.p.stdin.write(f"-63 {len(x_)} {' '.join(map(str,x_))}\n")
for b in bxs:
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/{A}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); del hb; e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
u=[e.gi[w] for w in os.environ['PRE'].split(',')+U.split(',') if w]+[g for w in BLK for g in [e.gi[w]] for _ in range(len(e.g[g]))]
e.p.stdin.write(f"-60 {e.ix[y]} {len(u)} {' '.join(map(str,u))} 0 {T} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); print(A,y,'받은 쪽',a[:4],f'막은 {len(BLK)}묶음 읽기 포함 {time.time()-t0:.0f}초',flush=True)
if a[0] in 'WL': e.p.stdin.write(f"-64 lp/{A}.ck 1 {a[2]}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{A}.all','w').write('\n'.join('/'.join(e.g[g]) for g in x_)); print('상자 파일',os.path.getsize(f'lp/{A}.ck')//1000,'KB')
e.p.kill()

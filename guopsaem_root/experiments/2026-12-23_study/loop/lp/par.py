"""par.py 바탕 살릴것 초 일꾼 상자,.. "길" [길..] : 여러 자리(길의 마지막 단어 끝 글자를 받은 자리)를 일꾼 여럿이 나눠 푼다. 길 뒤에 '*'를 붙이면 그 자리의 모든 수를 펼친다"""
import sys,struct,os,time,subprocess,threading,collections; sys.path[:0]=['.','lp','cross']; import eng; from naive import acc
bn,CL,sec,NW,bx=sys.argv[1:6]; sec=float(sec); NW=int(NW); bxs=[b for b in bx.split(',') if b]; CL=[c for c in CL.split(',') if c]; P=subprocess.Popen; mu=threading.Lock()
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0;"+os.environ.get('OP','')
st=[l.split()[1:] for l in open(f'lp/{bn}.st')]; W=[g.split('/') for i in open(f'lp/{bn}.ck.rest').read().split() for g in st[int(i)-1]]; blk=[g[0] for g in W if not any((len(c)==1 and g[0][-1]==c) or c in g for c in CL)]
def engine(k):
    with mu: eng.subprocess.Popen=lambda *a,**kw:P(*a,**dict(kw,stderr=subprocess.DEVNULL)); e=eng.Eng([],os.environ.get('EXE','./lp/coreZ48c'),secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P
    al={e.gi[g[0]] for g in W}
    for b in [bn]+bxs: al|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
    x=sorted(al); e.p.stdin.write(f"-63 {len(x)} {' '.join(map(str,x))}\n")
    for b in bxs:
        hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/par{os.getpid()}_{k}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); del hb; e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
    return e
E=[engine(k) for k in range(NW)]; e=E[0]; G=e.g; pre=[e.gi[w] for w in os.environ.get('PRE','꾼둑,둑슨,슨몽,몽생미셸,셸락').split(',')]+[e.gi[w] for w in blk for _ in G[e.gi[w]]]; J=[]
for p in sys.argv[6:]:
    star=p.endswith('*'); ph=p.rstrip('*').split(); 
    if star:
        c=collections.Counter(pre+[e.gi[w] for w in ph]); y=ph[-1][-1]; J+=[ph+[ws[0]] for g,ws in enumerate(G) if y in acc[ws[0]] and c[g]<len(ws)]
    else: J.append(ph)
J0=list(J); R={}; sv=os.environ.get('SV'); good=collections.defaultdict(list)
def run(k):
    e=E[k]
    while True:
        with mu:
            if not J: break
            ph=J.pop(0)
        t=time.time(); pp=pre+[e.gi[w] for w in ph]; e.p.stdin.write(f"-60 {e.ix[ph[-1][-1]]} {len(pp)} {' '.join(map(str,pp))} 0 {sec} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); R[tuple(ph)]=(a[0],time.time()-t); a[0] in 'WL' and good[k].append(a[2]); print(a[0],f'{time.time()-t:.1f}',' '.join(ph)[-120:],flush=True)
    if sv and good[k]: e.p.stdin.write(f"-64 lp/{sv}_{k}.ck {len(good[k])} {' '.join(good[k])}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{sv}_{k}.all','w').write('\n'.join(sorted({w for b in [bn]+bxs for l in open(f'lp/{b}.all') for w in l.split()})))
    e.p.kill()
T=[threading.Thread(target=run,args=(k,)) for k in range(NW)]; [t.start() for t in T]; [t.join() for t in T]

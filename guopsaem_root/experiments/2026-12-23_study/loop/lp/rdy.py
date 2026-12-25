"""rdy.py 이름 상자,.. 몇개 초 : 자식이 다 덮였는데도 못 푼 자리에서, 상대의 어느 수가 안 풀리는지 본다"""
import sys,os,struct,pickle,time,subprocess,collections; sys.path[:0]=['.','lp','cross']; import eng; from naive import acc
A,bx,K1,s=sys.argv[1:5]; K1=int(K1); s=float(s); N,pa,K,me=pickle.load(open('lp/r0b.gr','rb')); S=pickle.load(open(f'lp/{A}.state','rb')); BLK='럼푼,뮈쌈,늠급,벅구춤'.split(',')
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0;"+os.environ.get('OP','')
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); e=eng.Eng([],'./lp/coreZ48c',secs=100000,tt=6,opts=opt); G=e.g; allw={e.gi[w] for w in BLK}
for b in ['r0b']+bx.split(','): allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x_=sorted(allw); e.p.stdin.write(f"-63 {len(x_)} {' '.join(map(str,x_))}\n")
for b in bx.split(','):
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/rdy{os.getpid()}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); del hb; e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
pre=[e.gi[w] for w in '꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')]+[g for w in BLK for g in [e.gi[w]] for _ in range(len(G[g]))]
def ask(y,ph,s):
    pp=pre+ph; e.p.stdin.write(f"-60 {y} {len(pp)} {' '.join(map(str,pp))} 0 {s} 20000\n"); e.p.stdin.flush(); return e.p.stdout.readline().split()[0]
def mv(y,ph):
    c=collections.Counter(pre+ph); return [(g,e.ix[ws[0][-1]]) for g,ws in enumerate(G) if e.S[y] in acc[ws[0]] and c[g]<len(ws) and ws[0][-1] in e.ix]
rd=sorted((x for x in S['live'] if all(k in S['ok'] for k in K[x]) and S['tr'].get(x,0)>=0.8),key=lambda x:-len(pa[x])); print('자리',len(rd)); C=collections.Counter()
for x in rd[::max(1,len(rd)//K1)][:K1]:
    r=[(g,z,ask(z,pa[x]+[g],s)) for g,z in mv(me,pa[x])]; q=[(g,z) for g,z,a in r if a!='W']; out=[]
    for g,z in q:
        r2=[(h,ask(t,pa[x]+[g,h],s)) for h,t in mv(z,pa[x]+[g])]; out.append(G[g][0]+'('+' '.join(G[h][0]+('=상대승' if a=='W' else '?' if a=='?' else '=우리승') for h,a in r2)+')'); C[G[g][0]]+=1
    print(len(pa[x]),'|',' '.join(out)[:500],flush=True)
print(C.most_common(15)); e.p.kill()

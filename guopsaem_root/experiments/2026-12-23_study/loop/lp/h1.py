"""h1.py 바탕이름 살릴글자 상자,.. 초 "길(단어들)" : 면 자리 하나를 바탕에서 한 묶음씩 살려 보며 기록을 본다"""
import sys,struct,os,subprocess,collections; sys.path[:0]=['.','lp','cross']; import eng
bn,CL,bx,sec,ph=sys.argv[1:6]; ph=ph.split(); y=ph[-1][-1]
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0;"+os.environ.get('OP','LT0 2;REP 1;REP1 0.05;REP2 1;REP3 3;REPM 4;KF 200000;PRN 0;CKS 1e9')
P=subprocess.Popen; ef=f'lp/h1_{os.getpid()}.err'; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open(ef,'w'))); e=eng.Eng([],'./lp/coreZ48c',secs=100000,tt=6,opts=opt); G=e.g
st=[l.split()[1:] for l in open(f'lp/{bn}.st')]; W=[g.split('/')[0] for i in open(f'lp/{bn}.ck.rest').read().split() for g in st[int(i)-1]]; blk=[w for w in W if w[-1] not in CL]; cl=[w for w in W if w[-1] in CL]; al={e.gi[w] for w in W}
for b in bx.split(','): al|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x_=sorted(al); e.p.stdin.write(f"-63 {len(x_)} {' '.join(map(str,x_))}\n")
for b in bx.split(','):
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/h1_{os.getpid()}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
pp=[e.gi[w] for w in '꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')]+[e.gi[w] for w in blk for _ in G[e.gi[w]]]+[e.gi[w] for w in ph]
cg=[e.gi[w] for w in cl]; e.p.stdin.write(f"-60 {e.ix[y]} {len(pp)} {' '.join(map(str,pp))} {len(cg)} {' '.join('1 '+str(g) for g in cg)} {sec} 20000\n"); e.p.stdin.flush(); print(e.p.stdout.readline().strip()); e.p.kill()
for l in open(ef):
    if l.startswith('## 막힌 자리'):
        q=l.split(); i=q.index(':'); print('   막힘',e.S[int(q[3])],q[4],' '.join(G[int(g)][0] for g in q[i+1:]))
    elif l.startswith('## 묶음'): q=l.split(); k=int(q[2]); print('묶음',cl[k-1] if k else '바탕',q[3],q[4])
    elif '따라가기' in l: print('  ',l.strip()[:150])
os.remove(ef)

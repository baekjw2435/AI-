"""ask.py 바탕 살릴단어(+로 여럿) 초 글자 "쓴 단어들" [빌릴 상자] : 그 자리 하나를 풀고, 받은 쪽이 이기면 어떤 수로 이기는지 보인다. ALL=1이면 갈 수 있는 수마다 따로 물어본다"""
import sys,struct,os,time,subprocess; sys.path[:0]=['.','lp','cross']; import eng; from naive import acc
bn,w0,sec,y,ph=sys.argv[1:6]; bx=[x for x in (sys.argv[6] if len(sys.argv)>6 else '').split(',') if x]; sec=float(sec)
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0').replace('LT0 40000',f'LT0 {sec}')+";EXPN 0;EXW 0"+(';'+os.environ['OP'] if 'OP' in os.environ else '')
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open('/dev/null','w'))); e=eng.Eng([],os.environ.get('EXE','./lp/coreZ47'),secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P
st=[l.split()[1:] for l in open(f'lp/{bn}.st')]; rest=[int(x) for x in open(f'lp/{bn}.ck.rest').read().split()]; W={e.gi[w] for w in w0.split('+') if w}; blk=[g for i in rest for g in [e.gi[w.split('/')[0]] for w in st[i-1]] if g not in W]
al=set(blk)|W
for b in [bn]+bx: al|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x=sorted(al); e.p.stdin.write(f"-63 {len(x)} {' '.join(map(str,x))}\n")
for b in ([] if os.environ.get('NOB') else [bn])+bx:
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/ak{os.getpid()}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
base=[e.gi[w] for w in '꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')]+[g for g in blk for _ in range(len(e.g[g]))]; pp=base+[e.gi[w] for w in ph.split()]
def ask(y,pp,s):
    e.p.stdin.write(f"-60 {y} {len(pp)} {' '.join(map(str,pp))} 0 {s} 20000\n"); e.p.stdin.flush(); return e.p.stdout.readline().split()
t=time.time(); a=ask(e.S.index(y),pp,sec); print(y,a[0],f'{time.time()-t:.1f}초',flush=True)
if os.environ.get('ALL'):
    u={}; 
    for g in pp: u[g]=u.get(g,0)+1
    S1=float(os.environ['ALL']); r={}
    for g,ws in enumerate(e.g):
        if y in acc[ws[0]] and u.get(g,0)<len(ws): t=time.time(); a=ask(e.S.index(ws[0][-1]),pp+[g],S1); r.setdefault(a[0],[]).append(ws[0]+f'({time.time()-t:.1f})')
    print({k:' '.join(v) for k,v in r.items()})
e.p.kill()

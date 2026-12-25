"""one.py 바탕 살릴단어 초 글자 "쓴 단어들" 옵션 : 자리 하나만 놓고 옛 답(단어 막음)에서 단어를 살리는 계단 한 칸을 따라가기로 푼다"""
import sys,os,time,subprocess,collections; sys.path[:0]=['.','lp','cross']; import eng
bn,w0,sec,y,ph,op=sys.argv[1:7]; sec=float(sec); ex=os.environ.get('EXE','./lp/coreZ48b')
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0').replace('LT0 40000',f'LT0 {sec}')+';CKS 1000'+";REP 2;"+op
P=subprocess.Popen; fe=f'lp/one_{os.getpid()}.err'; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open(fe,'w'))); e=eng.Eng([],ex,secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P
st=[l.split()[1:] for l in open(f'lp/{bn}.st')]; rest=[int(x) for x in open(f'lp/{bn}.ck.rest').read().split()]; g0=e.gi[w0]; blk=[e.gi[w.split('/')[0]] for i in rest for w in st[i-1]]
x=sorted({e.gi[w.split('/')[0]] for l in open(f'lp/{bn}.all') for w in l.split()}|{g0}); e.p.stdin.write(f"-63 {len(x)} {' '.join(map(str,x))}\n")
pp=[e.gi[w] for w in '꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')]+[g for g in blk for _ in range(len(e.g[g])) if g!=g0]+[e.gi[w] for w in ph.split()]
e.p.stdin.write(f"-60 {e.S.index(y)} {len(pp)} {' '.join(map(str,pp))} 1 1 {g0} {sec} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split()
n=0
for l in open(fe,errors='replace'):
    if '따라가기' in l: n+=1; n<=2 and print(w0,op,l.strip()[3:])
    if '막힌 자리' in l and n<=2: a,b=l.split(':'); a=a.split(); print('   ',e.S[int(a[3])],a[4],' '.join(e.g[int(g)][0] for g in b.split()))
e.p.kill(); os.remove(fe)

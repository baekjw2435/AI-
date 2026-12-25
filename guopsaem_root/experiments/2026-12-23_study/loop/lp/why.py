"""why.py 바탕 글자 경로파일 초 단어.. : 단어를 살렸을 때 막히면, 그 끝 글자 z에서 나가는 단어 가운데 무엇을 없애면 다시 바로 풀리는지 찾는다"""
import sys,os,time,subprocess,collections; sys.path[:0]=['.','lp','cross']; import eng; from naive import acc
bn,y,pf,sec=sys.argv[1:5]; sec=float(sec); ph=open(pf).read().split()
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0').replace('LT0 40000',f'LT0 {sec}')+";EXPN 0;EXW 0"
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=open('/dev/null','w'))); e=eng.Eng([],'./lp/coreZ47',secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P
st=[l.split()[1:] for l in open(f'lp/{bn}.st')]; rest=[int(x) for x in open(f'lp/{bn}.ck.rest').read().split()]; blk=[e.gi[w.split('/')[0]] for i in rest for w in st[i-1]]
x=sorted({e.gi[w.split('/')[0]] for l in open(f'lp/{bn}.all') for w in l.split()}); e.p.stdin.write(f"-63 {len(x)} {' '.join(map(str,x))}\n"); b0=[e.gi[w] for w in '꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')]+[e.gi[w] for w in ph]
def ask(W,ex,s=sec):
    c=collections.Counter(b0); bad=[g for g in ex if c[g]>=len(e.g[g])]
    pp=b0+[g for g in blk for _ in range(len(e.g[g])) if g not in W]+[g for g in ex if g not in b0 and g not in blk for _ in range(len(e.g[g]))]
    t=time.time(); e.p.stdin.write(f"-60 {e.S.index(y)} {len(pp)} {' '.join(map(str,pp))} 0 {s} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split()[0]; return a,time.time()-t
for w in sys.argv[5:]:
    g=e.gi[w]; z=w[-1]; a=ask({g},[]); r=f'{w} {a[0]} {a[1]:.1f}초'
    if a[0]=='?':
        out=[h for h,ws in enumerate(e.g) if z in acc[ws[0]]]; lo=[h for h in out if e.g[h][0][-1]==z]; ot=[h for h in out if h not in lo and h not in blk and h not in b0]; al=ask({g},ot); r+=f' | 고리 뺀 나가는 것 모두 없앰 {al[0]} {al[1]:.1f}'
        if al[0]!='?': r+=' | 하나만 없애도 됨: '+' '.join(e.g[h][0] for h in ot if ask({g},[h],0.3)[0]!='?')+' | 꼭 없애야 함: '+' '.join(e.g[h][0] for h in ot if ask({g},[x for x in ot if x!=h],0.3)[0]=='?')
        if lo: q=ask({g},lo); r+=f' | 고리 없앰 {q[0]} {q[1]:.1f}'
    print(r,flush=True)
e.p.kill()

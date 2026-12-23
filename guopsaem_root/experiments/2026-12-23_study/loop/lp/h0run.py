"""문을 막 지난 무작위 자리에서 H0(A에게 몽 카드를 한 번도 못 쓰게 하고 B가 이기나)를 락의 두 차례로 묻는다."""
import sys,random,time; sys.path[:0]=['lp']; from h0 import *
class H0:
    def __init__(s,tb=22,full='1'):
        import os; s.p=subprocess.Popen(['./lp/h0',str(tb)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=dict(os.environ,FULL=full))
    def ask(s,used,const,qs,secs,T=None):
        al,TT,LA,WB,LB,WA=build(used,const); T=TT if T is None else T; sy=[x for x in Sy]; ix={x:i for i,x in enumerate(sy)}; g=collections.OrderedDict()
        for w in W:
            if w in al:
                k=(tuple(ix[x] for x in sy if w[0]==x or w[0]==du(x)),ix[w[-1]],int(w[-1] not in T))
                if k[0]: g[k]=g.get(k,0)+1
        o=[f'{len(sy)} {len(g)}']+[f"{ {'W':1,'L':2}.get(const.get(x),0)} {int(x in T and x not in const)}" for x in sy]+[f"{len(k[0])} {' '.join(map(str,k[0]))} {k[1]} {n} {k[2]}" for k,n in g.items()]+[f'{len(qs)} {secs}']+[f'{ix[y]} {b}' for y,b in qs]
        s.p.stdin.write('\n'.join(o)+'\n'); s.p.stdin.flush(); return [s.p.stdout.readline().split() for _ in qs]
OA={s:OUTW[s] for s in Sy}
def line(n,rnd,ban):
    """0단계 무작위 줄: 문·몽·상수로 가는 단어를 피하며 n수"""
    y='면'; u=[]; us=set()
    for _ in range(n):
        o=[w for w in OA[y] if w not in us and w not in ban and w[-1] not in '꾼둑몽슨' and any(x not in us and x!=w for x in OA[w[-1]])]
        if not o: break
        w=rnd.choice(o); u.append(w); us.add(w); y=w[-1]
    return u
if __name__=='__main__':
    rnd=random.Random(int(sys.argv[1])); end=time.time()+float(sys.argv[2]); t=float(sys.argv[3]); Q=H0(22,sys.argv[4] if len(sys.argv)>4 else '1'); C={'꾼':'W','둑':'L'}; KEEP={'몽글락','몽생미셸','셸락','꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','꽝꽝','꾼둑꾼둑'}; tab=collections.defaultdict(collections.Counter)
    while time.time()<end:
        n=rnd.choice([4,20,40,80,120,160,200]); u=line(n,rnd,KEEP); base=u+['꾼둑','둑슨']
        a=Q.ask(base+['몽글락'],C,[('락',0)],t)[0]; b=Q.ask(base+['몽생미셸','셸락'],C,[('락',1)],t)[0]; tab[n][a[0]+b[0]]+=1
    for n in sorted(tab): print(n,'수 (A가 락, B가 락):',dict(tab[n]),flush=True)

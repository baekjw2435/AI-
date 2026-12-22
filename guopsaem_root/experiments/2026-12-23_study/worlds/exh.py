"""exh.py seed secs exe : exhaustive raw search (python, rules only, no reductions) on small legal late positions: (a) the constant claims of every world, (b) the answers of the solver with worlds"""
import sys,random,time; from worlds import *
sys.setrecursionlimit(10000); rng=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); L=start(1,'1 5 1 1',exe=sys.argv[3],tt=4); setworlds(L)
XM=[w for w in F if w[-1]=='면' and w[0]!='면']; CORE=set('면사포구름 늠름 늠급 늠균 늠쩍 쩍쩍 쩍하면 면벚 벚꽃잎 잎덧거름'.split()); OUT=[w for w in F if w[0]!='면' and w not in CORE and w[-1]!='면']
KEY=[w for w in OUT if w[0] in '급꾼둑슨몽잎끔뿔균창빠닢' or w[-1] in '급꾼둑슨몽름잎쩍균끔뿔창빠닢']; claims=qs=bad=unk=big=0; per={}
class Big(Exception): pass
def value(y,free):
    W=sorted(free); by={}
    for i,w in enumerate(W): by.setdefault(w[0],[]).append(i)
    mv={}; last=[w[-1] for w in W]; memo={}
    def m(s):
        if s not in mv: mv[s]=by.get(s,[])+([] if conv(s)==s else by.get(conv(s),[]))
        return mv[s]
    def f(s,b):
        k=(s,b)
        if k in memo: return memo[k]
        if len(memo)>400000: raise Big
        r=False
        for i in m(s):
            if b>>i&1 and not f(last[i],b^(1<<i)): r=True; break
        memo[k]=r; return r
    return f(y,(1<<len(W))-1)
t=time.time()
while time.time()-t<T:
    w=rng.choice(WORLDS); free=set(w['one'])|set(rng.sample(OUT,rng.choice([2,5,9])))|set(rng.sample(KEY,rng.choice([4,8,12,16]))); free-=set(w['zero'])
    for x in w.get('ge1',[]): free.add(rng.choice(['빠름','빠드름']))
    xm=set(XM)-{'쩍하면'}; bx='면벚' in w['one']
    # one long-word side still unused -> no X면 word used yet unless the current syllable is 면 (then exactly one); both used -> exactly one used
    ys=[(y,v) for y,v in w['bd'].items() if v in(1,2)]+[(rng.choice(rng.choice(sorted(free))),None) for _ in range(3)]
    for y,v in ys:
        if y not in L.b.ix: continue
        fr=set(free)|xm|{'쩍하면'}
        if y=='면':
            u=rng.choice(sorted(xm-{'급사면'})); fr.discard(u)
        used=[x for x in F if x not in fr and x[0]!='면']+[x for x in F if x[0]=='면' and x not in fr]
        fr={x for x in F if x not in set(used)}
        try: r=value(y,fr)
        except Big: big+=1; continue
        if v is not None:
            claims+=1; per[w['name'],y]=per.get((w['name'],y),0)+1
            if r!=(v==1): bad+=1; print('CLAIM BAD',w['name'],y,sorted(free))
        L.sett(1); a=L.ask2(used,y); qs+=1
        if a=='?': unk+=1
        elif (a=='W')!=r: bad+=1; print('SOLVER BAD',y,a,r,w['name'],sorted(free))
print('claims',claims,'solver queries',qs,'bad',bad,'unanswered',unk,'too big',big,per)

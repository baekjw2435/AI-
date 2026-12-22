"""r4/cert.py check() unmodified, but boxes are parsed lazily (memory) and can be checked in shards. usage: lazy.py name k n [E|W]"""
import sys,time,collections,functools; n,k,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); mode=sys.argv[4] if len(sys.argv)>4 else ''; path=sys.argv[5] if len(sys.argv)>5 else ''; sys.argv=['x']; from facts2 import *
if mode=='E': import certE as cert
elif mode=='W': import certw as cert
else: import cert
def parse(l):
    a,_,q=l.partition('|'); a=a.split(); return int(a[1]),int(a[2]),{int(x):(int(lo),int(hi)) for x,lo,hi in (t.split(',') for t in a[4:])},[tuple(map(int,t.split(','))) for t in q.split()]
class Lazy(dict):
    @functools.lru_cache(20000)
    def g(s,i): return parse(dict.__getitem__(s,i))
    def __getitem__(s,i): return s.g(i)
    def items(s):
        for j,i in enumerate(list(dict.keys(s))):
            if j%m==k: yield i,s.g(i)
    __hash__=object.__hash__
def load(p):
    B=Lazy()
    for l in open(p):
        if l[0]!='R' and l.strip(): B[int(l.split(None,1)[0])]=l
    return None,B
cert.load=load; G=[l.split() for l in open(path+n+'.grp')]; S=open(path+n+'.syl').read().split(); t=time.time(); X=load(path+n+'.cert')[1]
ix={s:i for i,s in enumerate(S)}; gi={w:g for g,ws in enumerate(G) for w in ws}; Q=[]
qs=[]
for l in open(path+n+'.q'):
    a=l.split(); f=[len(ws) for ws in G]
    for w in a[2:]: f[gi[w]]-=1
    qs.append([ix[a[0]],int(a[1]=='W'),f,a,None])
if k==0:
    for i in dict.keys(X):
        y,r,c,_=parse(dict.__getitem__(X,i))
        for q in qs:
            if q[4] is None and q[0]==y and q[1]==r and all(lo<=q[2][g] and (hi<0 or q[2][g]<=hi) for g,(lo,hi) in c.items()): q[4]=i
    for q in qs: assert q[4] is not None,('no box',q[3][:3]); Q.append((q[4],q[3][0],q[3][2:],q[1]))
kw={}
if mode=='W': import worlds; from bx import B as Bd; kw=dict(worlds=worlds.compiled(Bd([w for w in F if True],'면')))
r=cert.check(F,G,S,path+n+'.cert',None,None,None,conv,Q,**kw); print(n,mode,f'shard {k}/{m}','queries',len(Q),'boxes in file',len(X),'checked',sum(v for a,v in r[1].items() if a!='(E)'),r[1],'%.0fs'%(time.time()-t),flush=True)

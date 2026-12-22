import sys, os, subprocess, collections; EXE=os.environ.get('EXE','./box'); sys.path.insert(0,'.')
sys.dont_write_bytecode=True
from facts2 import conv
F=open('/tmp/claude-0/s/277957607726/scratchpad/indep/r3/dict.txt').read().split()
class B:
    def __init__(s,W,start):
        s.S=sorted({w[-1] for w in W}|set(start)); s.ix={x:i for i,x in enumerate(s.S)}; g=collections.OrderedDict()
        for w in W:
            src=tuple(s.ix[x] for x in s.S if w[0] in (x,conv(x)))
            if src: g.setdefault((src,s.ix[w[-1]]),[]).append(w)
        s.g=list(g.items()); s.gi={w:i for i,(k,ws) in enumerate(s.g) for w in ws}
        s.head=f"{len(s.S)} {len(s.g)}\n"+'\n'.join(f"{len(k[0])} {' '.join(map(str,k[0]))} {k[1]} {len(ws)} {len(ws)}" for k,ws in s.g)+'\n'
    def q(s,h,start): return f"{s.ix[h[-1][-1] if h else start]} {len(h)} {' '.join(str(s.gi[w]) for w in h)}\n"
    def run(s,qs,start,secs=10,tt=6,scan=3000,lem=1,exe=EXE):
        return subprocess.run([exe,str(secs),str(tt),str(scan),str(lem)]+os.environ.get('XA','').split(),input=s.head+''.join(s.q(h,start) for h in qs),capture_output=True,text=True).stdout.strip().split('\n')
NM={'사':'면사포구름','첩':'면역첩','험':'면접시험','객':'면회객'}; nm=lambda x: NM.get(x,'면'+x)
def pairW(S): return [w for w in F if w[0]!='면' or w in S]

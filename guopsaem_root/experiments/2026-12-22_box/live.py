import subprocess, os, sys; sys.dont_write_bytecode=True
from bx import *
class Live:
    """풀이기 하나를 켜 두고 여러 국면을 차례로 묻는다. 앞에서 찾은 규칙을 뒤에서 그대로 쓴다."""
    def __init__(s,W,start='면',secs=3,tt=16,xa='1 5 1 1',exe='./box11'):
        s.b=B(W,start); s.start=start; s.p=subprocess.Popen([exe,str(secs),str(tt),'3000','1']+xa.split(),stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1); s.p.stdin.write(s.b.head); s.p.stdin.flush(); s.mem={}
    def ask(s,h):
        s.p.stdin.write(s.b.q(h,s.start)); s.p.stdin.flush(); l=s.p.stdout.readline(); r=l[0]; s.last=l; t=l.split(); s.pd=(int(t[t.index('p')+1]),int(t[t.index('d')+1])); return r
    def moves(s,h):
        y=h[-1][-1] if h else s.start; seen=set(); o=[]
        for i,(k,ws) in enumerate(s.b.g):
            if s.b.ix[y] in k[0]:
                f=[w for w in ws if w not in h]
                if f: o.append((f[0],len(f)))
        return o

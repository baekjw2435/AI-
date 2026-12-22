from solve import *
import subprocess; EXE='./pn2'
def pn(L,start,used=(),lem=2,secs=30,maxn=6000000):
    S=Solver(L,start,used)
    t=f"{len(S.R)} {len(S.g)} 0 {lem} {secs} {maxn}\n"+'\n'.join(f"{len(src)} {' '.join(map(str,src))} {t} {n}" for (src,t),n in zip(S.g,S.c0))+'\n'
    o=subprocess.run([EXE],input=t,capture_output=True,text=True).stdout.strip().split('\n')
    if len(o)>1: o[1]=' '.join('/'.join(S.gw[int(i)]) for i in o[1].split()[1:])
    return S.nw,len(S.g),o

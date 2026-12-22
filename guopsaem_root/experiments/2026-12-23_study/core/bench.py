"""고정 시험: python3 bench.py exe 이름 [secs]"""
import sys, time, os
exe=sys.argv[1]; which=sys.argv[2].split(','); T=float(sys.argv[3]) if len(sys.argv)>3 else 60
from stair import *
def U(X,D=()): X=[nm(x) for x in X.split(',')] if X else []; return [w for w in FW if w not in X]+list(D)
XA=os.environ.get('XAA','')
def new(): return start(5,XA,exe=exe,tt=12)
def show(tag,L,r,t0): print(f'{tag:10} {r} {time.time()-t0:6.1f}s nodes {L.nodes} boxes {L.nb} |',L.last.split(' avg')[1].split(' p ')[0][:80],flush=True)
if 'b' in which:
    L=new(); L.sett(T); t=time.time(); r=L.ask2(U('객,긍,혜'),'면'); show('객긍혜 cold',L,r,t); L.p.kill()
if 'b3' in which:
    L=new(); L.sett(T); t=time.time()
    for k in (1,2,3):
        for X in itertools.combinations('긍 억 쟁 험 혜'.split(),k): r=L.ask2(U(','.join(X)),'면')
        show(f'stair{k}',L,r,t)
if 'a' in which:
    for q in ('억,쟁,험,혜','긍,억,쟁,혜'):
        L=new(); L.sett(5); t=time.time()
        for k in (1,2,3):
            for X in itertools.combinations(q.split(','),k): r=L.ask2(U(','.join(X)),'면')
        show('pre '+q,L,r,t); L.sett(T); r=L.ask2(U(q),'면'); show(q,L,r,t); L.p.kill()
if 'c' in which:
    from pos import P,REM
    C='급수꾼 꾼둑 둑슨 슨몽 몽고주름 늠균'.split()
    L=new(); L.sett(T); t=time.time(); u,s=P['P2']; r=L.ask2(REM+['늠쩍']+u+C,'균'); show('P2균',L,r,t); L.p.kill()

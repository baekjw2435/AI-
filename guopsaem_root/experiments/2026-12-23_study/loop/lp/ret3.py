import sys,time,itertools; sys.path[:0]=['.','lp']; from role import *; from mkq import *
from retb import ban as BN; q=float(sys.argv[2]); ban=BN([w for w in sys.argv[1].split(',') if w!='-'])
R=Role('',ban,used0=[],tt=13,live=300000); t0=time.time(); c=collections.defaultdict(list)
for a,b in itertools.combinations(AL,2):
    if time.time()-t0>50: break
    r=R.ask(['면'+z for z in AL if z not in(a,b)],'면',0,q); c[r].append(a+'+'+b)
for k in c: print({'B':'승','A':'짐(어림)','?':'?'}[k],len(c[k]),' '.join(c[k][:140]))
R.p.kill()

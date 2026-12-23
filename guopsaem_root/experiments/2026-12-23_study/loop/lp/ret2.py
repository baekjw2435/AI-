import sys,time; sys.path[:0]=['.','lp']; from role import *; from mkq import *
al_=sys.argv[1].strip('-'); R면={y for w in WW if w[-1]=='면' for y in acc[w]}; ban={w for w in WW if w[-1]!='면' and w[-1] in R면 and w[-1] not in al_}
R=Role('',ban,used0=[],tt=12,live=300000); f={'B':'승','A':'짐','?':'?'}
for x in AL:
    r=R.ask(['면'+z for z in AL if z!=x],'면',0,1.0); y=x[-1]; print(x+f[r]+'%.1f'%R.sec,'' if r=='B' else '%s에서: '%y+' '.join(w+('' if w in ban else '○') for w in WW if y in acc[w])[:150],flush=True)
R.p.kill()

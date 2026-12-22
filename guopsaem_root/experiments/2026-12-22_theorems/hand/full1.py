from core import *; from thm3 import *
from collections import Counter
F=load('full')
lab,W,log=core(F,'면'); lab0,W0,log0=core(F,'면',onedoor=False)
print('core old rules',len(W0),'with one-door',len(W))
od=[x for x in log if 'ONE DOOR' in x]; print('one-door labels',len(od)); print(' '.join(f"{x[0]}(door {x[3]}, loop {'/'.join(x[4])})" for x in od))
print('syllables live', len({w[-1] for w in W0}), len({w[-1] for w in W}))
for x in '면름균객탁춤첩꾼둑슨꽝겅쇄몽': 
    o=[w for w in W if w[0] in (x,conv(x))]; i=[w for w in W if w[-1]==x and w[0]!=x]
    print(x,lab.get(x),'out',len(o),Counter(w[-1] for w in o).most_common(60) if len(o)<80 else '','| doors',len(i),' '.join(i) if len(i)<25 else '')
P=Pset(W); print('exits of 면 in core:',[(w,'P' if w[-1] in P else '', 'loop' if any(u[0]==u[-1]==w[-1] for u in W) else 'noloop') for w in outs(W,'면')])

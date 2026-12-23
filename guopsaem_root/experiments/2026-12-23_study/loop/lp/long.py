import sys,time; sys.path[:0]=['lp']; from exp import *
p,t,tb=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); B=board(); D=Duo(B,tb,0,1,0); F1=[w for w in W if w in B[3] and w[0]=='면']; pre=sys.argv[4].split() if len(sys.argv)>4 else []
Y=['면'+x for x in p.split('+')]; r=D.ask([w for w in F1 if w not in Y]+pre,pre[-1][-1] if pre else '면',t); print(p,' '.join(pre),D.last,flush=True)

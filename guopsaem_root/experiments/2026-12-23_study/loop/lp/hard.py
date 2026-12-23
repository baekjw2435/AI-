import sys,time; sys.path[:0]=['.','cross','tri','lp']; from exp import *
d,st,gs,t=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); B=board(); D=Duo(B,25,d,st,gs); F1=[w for w in W if w in B[3] and w[0]=='면']; o=[]
for p in sys.argv[5].split(','):
    Y=['면'+x for x in p.split('+')]; t0=time.time(); r=D.ask([w for w in F1 if w not in Y],'면',t); o.append(f'{p}:{r} {time.time()-t0:.1f}')
print(d,st,gs,' '.join(o),D.last[-90:])

import sys,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G
w,T,live,sd=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4]; C=Climb('./core',f'LIVE {live};NOISE 3;SEED {sd}',tt=24); C.vb=0; t=30; t0=time.time(); us=NM+G+w.split(',')
while time.time()-t0<T:
    C.L.sett(min(t,T-(time.time()-t0)+1)); r=C.L.ask2(us,w[-1]); print('%.0f초'%(time.time()-t0),w,r,'%.0fs'%C.L.sec,'노드 %.1fM'%(C.L.nodes/1e6),C.L.last.split(' p ')[1][:120] if r=='?' else '',flush=True)
    if r!='?': C.LOG.append((C.L.id(),w[-1],us,int(r=='W'))); C.save('lp/long_'+sd); break
    t*=2

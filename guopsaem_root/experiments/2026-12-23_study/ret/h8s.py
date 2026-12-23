from hub6 import *; import dumpq
C=Climb('./core','LIVE 60000',tt=6); C.vb=0; g=C.L.b.gi; Q=[]
for l in open('h8.need'):
    a=l.split(); u=[w for w in a[2:] if w in g]; r=C.ask(u,a[0],20); assert r=='W',a
dumpq.save(C.L,C.LOG,'h8/k8'); print(len(C.LOG),'물음 상자',C.L.nb)

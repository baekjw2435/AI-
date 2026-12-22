from e3 import *
for k in (16,20,24,28):
    W=load(k); S=sorted({w[0] for w in W}); o=run([inp(W,s) for s in S],3,10**6,9)
    print(k,' '.join(s+x.split(' static')[0].replace(' ','') for s,x in zip(S,o)),flush=True)
import grow
A=grow.sub(len(grow.order)); print('949 list',len(A))
F=load('full')
for nm,W in (('949',A),('full',F)):
    for fl in (0,1,3):
        t=time.time(); print(nm,fl,run([inp(W,'면')],fl,0,9),round(time.time()-t,1),flush=True)

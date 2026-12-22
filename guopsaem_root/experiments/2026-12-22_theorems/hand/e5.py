from e3 import *
for k in (20,24,28,32):
    W=load(k)
    for s in '면꾼':
        for fl in ((0,1,3) if k<28 else (1,3)):
            t=time.time(); print(k,s,'flag',fl,run([inp(W,s)],fl,10**7,9),round(time.time()-t,1),flush=True)

from e3 import *
import grow
print(' '.join(grow.order[:45]))
prev=set(load(28))
for k in (29,30,31,32):
    W=grow.sub(k); print(k,len(W),sorted(set(W)-prev)); prev=set(W)
    for s in '면꾼': t=time.time(); print('  ',s,run([inp(W,s)],3,10**7,9)[0],round(time.time()-t,1),flush=True)

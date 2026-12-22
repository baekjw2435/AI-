from sv import *
import time
G={'꾼둑','꾼둑꾼둑','둑슨','둑지꽝','슨몽','꽝꽝','꽝쇄'}
W=load(28); P2=[w for w in W if w[-1]!='꾼' and w not in G]
for s in '면몽춤틀객탁락쇄':
    t=time.time(); print(s,val(P2,s,6),round(time.time()-t,1),flush=True)
# after 몽둥이춤, 춤가락
Q=[w for w in P2 if w not in('몽둥이춤','춤가락')]
for s in '락면': t=time.time(); print("after 몽둥이춤 춤가락:",s,val(Q,s,6),round(time.time()-t,1),flush=True)
new=[w for w in W if w not in load(24)]; print(new)
print([w for w in load(32) if w not in W])

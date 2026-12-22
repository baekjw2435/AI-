from g import *
from casc import cascade
import g; from casc2 import cascade2; _,al,_=cascade2({x:(x[0],x[-1]) for x in W},'면',g.starts)
S=sorted(set(End)|set(B)|{'면'}); I={s:i for i,s in enumerate(S)}; A=[w for w in W if w in al]; WI={w:i for i,w in enumerate(A)}
with open('enc.txt','w') as f:
    f.write(f"{len(S)} {len(A)} {I['면']}\n")
    for s in S:
        m=[w for w in moves(s) if w in al]; f.write(s+' '+str(len(m))+' '+' '.join(str(WI[w]) for w in m)+'\n')
    for w in A: f.write(w+' '+str(I[w[-1]])+'\n')
r=[]
for w in moves('면'):
    if w in al and w not in('면플란넬','면후란넬','면절정쟁'):
        for v in moves(w[-1]):
            if v in al: r.append(w+','+v)
open('sec.txt','w').write(' '.join(r)); print(len(A),len(r))

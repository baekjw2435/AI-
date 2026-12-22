"""critical words: single words whose absence makes B lose the blocked game (면 has no word left) after first word x."""
import sys; part=int(sys.argv[1]); sys.argv=['x']
from sink import *
FW='면겅 면긍 면대칭 면벚 면사포구름 면억 면역첩 면쟁 면접시험 면착 면혜 면회객'.split(); out={}
for x in ["면착","면혜","면회객"][part:part+1]:
    y=x[-1]; c=[]; q=[]
    for w in W0:
        v=sink(y,frozenset([w]),'2')
        if v=='L': c.append(w)
        if v=='?': q.append(w)
    print(x,'급소',c,'모름',q[:20],flush=True)

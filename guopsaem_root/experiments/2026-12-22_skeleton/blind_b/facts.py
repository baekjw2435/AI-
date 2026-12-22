from g import *
from cl2 import LOOP,C0,Sall
print('ends in 흉',End['흉'],'conv to 흉',[s for s in Sall if conv(s)=='흉' and s!='흉'],'흉흉 playable from',[s for s in Sall if '흉흉' in C0[s]])
for s in ['넬','슨','꾼','둑','몽']: print(s,'moves',moves(s) if len(moves(s))<9 else len(moves(s)),'conv preimage',[t for t in Sall if t!=s and conv(t)==s])
print('넬 in',End['넬'],'슨 in',End['슨'])
r1=[(s,[w for w in End[s] if w not in LOOP],[w for w in End[s] if w in LOOP]) for s in Sall if sum(w in LOOP for w in End[s])==1 and sum(w not in LOOP for w in End[s])==1 and all('' or t==s for t in Sall for w in End[s] if w in LOOP and w in C0[t])]
print('direct R1 traps',len(r1),r1)

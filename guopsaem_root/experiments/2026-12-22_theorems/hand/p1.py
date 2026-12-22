from core import *; from thm3 import *
F=load('full'); lab,C,log=core(F,'면'); P=Pset(C); K={w[0] for w in C if w[-1]=='꾼'}
for x in '넬험쟁칭벚억착긍혜못쇄궤짐':
    o=outs(C,x); print(x,'P' if x in P else '','K' if x in K else '',' '.join(w+('*' if w[-1] in P else '+' if w[-1] in K else '') for w in o),'| doors',sum(w[-1]==x and w[0]!=x for w in C))
c=Counter(w[-1] for w in F); 
print('L core count',len(C))

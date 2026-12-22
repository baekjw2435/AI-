from core import *; from thm3 import *
F=load('full'); X=set(); 
for it in range(30):
    L=[w for w in F if w not in X]; lab,C,log=core(L,'면')
    if '면' in lab: print('static label',lab['면']); break
    v=viol(C); b=[w for h,w in v if not w.startswith(('missing','no '))]; m=[x for x in v if x[1].startswith(('missing','no '))]
    print(it,'core',len(C),'viol',len(b),v if len(v)<70 else '','missing',m)
    if not b: break
    X|=set(b)
print('removed',len(X),sorted(X),'list size',len(F)-len(X))

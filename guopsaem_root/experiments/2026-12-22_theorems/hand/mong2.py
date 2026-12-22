from add2 import *
from core import *
D=['청루몽','멸몽','현몽','홍루몽','접몽','향몽','춘몽','홍몽','객몽','격몽']
B=[w for w in F if w not in D]
for m in '120': print('full-10, mode',m,rs(B,m,9),flush=True)
for s in '꾼': print('full-10 free',s,rs(B,'0',9,s),flush=True)
lab,C,log=core(B,'면'); inn=Counter(w[-1] for w in C if w[0]!=w[-1]); lp=Counter(w[-1] for w in C if w[0]==w[-1])
print('looped syllables with few doors:',[(s,inn[s],[w for w in C if w[-1]==s and w[0]!=s]) for s in inn if lp[s]%2 and inn[s]==2][:40])
print('W?',{s:lab.get(s) for s in '면꾼둑슨몽급탁'})

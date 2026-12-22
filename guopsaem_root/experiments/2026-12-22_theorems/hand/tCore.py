# core.py (python reductions, used for the 2909-word check) vs raw; and the written T3 strategy on random valid dictionaries
import random; from rawpy import raw; from core import core; from collections import Counter
random.seed(21); SY='락낙름늠려여면꾼둑형급탁'; I=[];C2=[];lab_=[]
for _ in range(6000):
    S=random.sample(SY,random.randint(3,8)); W=set(); m=random.randint(8,16)
    while len(W)<m:
        a=random.choice(S); b=a if random.random()<.3 else random.choice(S); W.add(a+random.choice('가나다라마바사아자차')+b)
    h=random.choice(sorted({w[0] for w in W})); l,c,_=core(W,h); I.append((h,sorted(W))); lab_.append(l.get(h)); C2.append((h,sorted(c) or ['가나']))
R=raw(I);R2=raw(C2)
print('labelled & right',sum(l==r for l,r in zip(lab_,R) if l),'labelled',sum(l is not None for l in lab_),'| unlabelled, core value same',sum(a==b for a,b,l in zip(R,R2,lab_) if l is None),'of',sum(l is None for l in lab_))
import sys; sys.argv=['x','31','0']; src=open('tT3.py').read().split('A=[];K=[]')[0]; exec(src)
from walk3 import Walk
n=0; big=0
while n<3000:
    W=gen()
    if viol(W): continue
    w=Walk(W); w.X('면',frozenset(),0); n+=1; big+=w.stat['X words tried']
print('written strategy wins against every X line on',n,'random valid dictionaries; X words tried',big)

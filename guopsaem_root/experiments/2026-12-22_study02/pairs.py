import os
from facts2 import conv
D=open('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_dict_465170/words_2948.txt').read().split(); U=set(open('dict.txt').read().split()); X=[w for w in D if w not in U]
SY={w[-1] for w in D}|{'면'}; R={'면'}; q=['면']; first={}
for w in D: first.setdefault(w[0],[]).append(w)
for s in q:
    for a in {s,conv(s)}:
        for w in first.get(a,()):
            if w[-1] not in R: R.add(w[-1]); q.append(w[-1])
src=lambda w:frozenset(s for s in R if w[0] in (s,conv(s)))
from collections import Counter
C=Counter(); 
for w in X: C[(src(w),w[-1])]+=1
ex=0; left=[]
used=Counter()
for w in X:
    S=src(w)
    if len(S)==1:
        a=next(iter(S)); b=w[-1]; k=(frozenset([b]),a)
        if C[k]>0 : ex+=1; continue
    left.append((w,''.join(sorted(S))))
print('돌림단어',len(X),'정확히 맞반대 짝을 이룰 수 있는 단어',ex,'그렇지 않은 단어',len(left),left[:25])
# exact multiset matching a->b with b->a
M=Counter(); 
for w in X:
    S=src(w)
    if len(S)==1: M[(next(iter(S)),w[-1])]+=1
pairs=sum(min(n,M[(b,a)]) for (a,b),n in M.items() if a<b)+sum(n//2 for (a,b),n in M.items() if a==b); print('정확한 짝',pairs,'/ 336')

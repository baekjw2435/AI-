import sys; sys.argv=['x']
from sink import *
S=sorted({w[-1] for w in F}|{'면'}); v={y:sink(y,frozenset()) for y in S}; L=[y for y in S if v[y]=='L']
print(len(S),'지는',len(L),''.join(L),'이기는',sum(v[y]=='W' for y in S),'면으로 바로',sum(any(w[-1]=='면' for w in play(y)) for y in S))
print('면으로 끝나는 단어',sum(w[-1]=='면' for w in F))

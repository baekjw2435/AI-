from base import *
from globred import reduce
# phase-3 core listing
U={'꾼둑','둑슨','슨몽','몽꾼','꾼둑꾼둑','둑지꽝','꽝쇄','꽝꽝'}
S,L,Ws,log=reduce([w for w in W if w not in U],'쇄')
und=sorted(set(w[0] for w in S)|set(w[-1] for w in S))
b=collections.defaultdict(list)
for w in S: b[w[0]].append(w)
for x in und:
    if x in L or x in Ws: continue
    print(x,conv(x) or '',' '.join(b[x]))

from base import *
from globred import reduce
S,L,Ws,log=reduce(W,'면')
S=[w for w in W if w in S]
syl=sorted(set(w[-1] for w in S)|set(w[0] for w in S)|{'면'})
ix={s:i for i,s in enumerate(syl)}
with open(D+'/g2.txt','w') as f:
    f.write(f'{len(syl)} {len(S)} {ix["면"]}\n')
    for s in syl:
        c=conv(s); f.write(f'{s} {ix.get(c,-1) if c else -1}\n')
    for w in S: f.write(f'{w} {ix[w[0]]} {ix[w[-1]]}\n')
print(len(syl),len(S))

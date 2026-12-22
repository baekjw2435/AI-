from base import *
import sys
syl=sorted(set(w[-1] for w in W)|set(w[0] for w in W)|{'면'})
ix={s:i for i,s in enumerate(syl)}
with open(D+'/g.txt','w') as f:
    f.write(f'{len(syl)} {len(W)} {ix["면"]}\n')
    for s in syl:
        c=conv(s); f.write(f'{s} {ix.get(c,-1) if c else -1}\n')
    for w in W: f.write(f'{w} {ix[w[0]]} {ix[w[-1]]}\n')

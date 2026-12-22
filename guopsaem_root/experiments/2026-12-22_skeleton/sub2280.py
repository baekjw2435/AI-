"""면 in sublists of the 2,280 dictionary itself: words whose playable syllable and last syllable are both among the k most-used syllables."""
from check7 import *
D=open('dict.txt').read().split(); from verify_v3 import conv
if __name__=='__main__':
    for k in (30,40,50,60,64):
        K=set(grow.order[:k]); W=sorted(w for w in D if w[-1] in K and any(w[0] in (s,conv(s)) for s in K)); print(k,len(W),*run(W,'면',[],20,f'pfD_{k}.txt'),flush=True)

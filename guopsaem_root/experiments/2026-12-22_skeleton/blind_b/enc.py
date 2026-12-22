# encode the dictionary: syllable ids, words as (id,first,last), moves list per syllable
from g import *
S=sorted(set(End)|set(B)|{'면'}); I={s:i for i,s in enumerate(S)}
WI={w:i for i,w in enumerate(W)}
with open('enc.txt','w') as f:
    f.write(f"{len(S)} {len(W)} {I['면']}\n")
    for s in S:
        m=moves(s); f.write(s+' '+str(len(m))+' '+' '.join(str(WI[w]) for w in m)+'\n')
    for w in W: f.write(w+' '+str(I[w[-1]])+'\n')

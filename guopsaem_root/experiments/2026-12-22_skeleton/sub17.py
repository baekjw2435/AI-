"""Reproducible sublists of the 2,280 dictionary that keep ALL 17 first words of 면.
Syllable order: 면; last syllables of its 17 words; syllables of the reply table of theorem 6; then the rest by (number of dictionary words ending in it), ties in 가나다 order.
Sublist k: every dictionary word whose last syllable is among the first k and which can be played on receiving one of the first k (두음 included)."""
from check8 import *; from collections import Counter; from verify_v3 import conv
D=open('dict.txt').read().split(); cnt=Counter(w[-1] for w in D)
base=list('면')+sorted({w[-1] for w in D if w[0]=='면'})
tab=[s for s in dict.fromkeys('잎름락욱늬럼푼삭틀톱밑짚뽈홰혀눙섶휼형슨몽꾼둑') if s not in base]
rest=[s for s,_ in sorted(cnt.items(),key=lambda t:(-t[1],t[0])) if s not in base+tab]
order=base+tab+rest
def sub(k): K=set(order[:k]); return sorted(w for w in D if w[-1] in K and any(w[0] in (s,conv(s)) for s in K))
if __name__=='__main__':
    for k in (20,32,44,60): W=sorted(w for w in D if w[-1] in set(grow.order[:k]) and any(w[0] in (s,conv(s)) for s in grow.order[:k])); print('usage list',k,len(W),'면 첫 단어',[w for w in W if w[0]=='면'])
    print('base',len(base),'table',len(tab),len(order)); secs=int(sys.argv[1])
    for k in map(int,sys.argv[2].split(',')):
        W=sub(k); r=run(W,'면',[],secs,f'pfS_{k}.txt'); print(k,len(W),'첫 단어',sum(w[0]=='면' for w in W),*[str(x)[:150] for x in r],flush=True)

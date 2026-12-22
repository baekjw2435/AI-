# Theorem 3 hypotheses checker + maximal sublist + explicit strategy walk
from lists import *
from collections import defaultdict
def outs(W,x): c=conv(x); return [w for w in W if w[0]==x or (c and w[0]==c)]
GAD={'꾼':{'꾼둑','꾼둑꾼둑'},'둑':{'둑슨','둑지꽝'},'슨':{'슨몽'}}
def Pset(W):
    """syllables other than 면,몽,객,탁,균,름,첩,춤 holding which one can play a word ending in 면"""
    S={w[0] for w in W}|{w[-1] for w in W}
    has={w[0] for w in W if w[-1]=='면' and w!='몽탄면'}
    return {s for s in S if (s in has or conv(s) in has) and s not in '면몽'}
def viol(W):
    """list of (hypothesis, word or missing word) violated by list W"""
    W=set(W); P=Pset(W); v=[]
    need=lambda h,*ws:[v.append((h,'missing '+w)) for w in ws if w not in W]
    need('H3','꾼둑','꾼둑꾼둑','둑슨','슨몽','몽탄면')
    if '둑지꽝' in W: need('H3','꽝꽝')
    for s in GAD: v+=[('H3',w) for w in outs(W,s) if w not in GAD[s]]
    if '둑지꽝' in W: v+=[('H3',w) for w in W if w[-1]=='꽝' and w not in('둑지꽝','꽝꽝')]
    v+=[('H1',w) for w in outs(W,'면') if w not in('면겅','면사포구름','면역첩','면회객')]
    if '면역첩' in W or any(w[-1]=='첩' for w in outs(W,'객')): need('H1','첩첩'); v+=[('H1',w) for w in outs(W,'첩') if w!='첩첩']
    if '면겅' in W:
        need('H2','겅겅')
        v+=[('H2',w) for w in W if w[-1]=='겅' and w!='겅겅' and w!='면겅' and w[0]!='쇄']
        v+=[('H2',w) for w in W if w[-1]=='쇄' and w[0] not in '쇄꽝']
        v+=[('H2',w) for w in W if w[0]==w[-1]=='겅' and w!='겅겅']
    if '면사포구름' in W:
        need('H4','늠름'); v+=[('H4',w) for w in outs(W,'름') if w!='늠름' and w[-1]!='균' and w[-1] not in P]
        if any(w[-1]=='균' for w in outs(W,'름')):
            need('H5','균핵균'); v+=[('H5',w) for w in outs(W,'균') if w!='균핵균' and w[-1] not in P and w[-1]!='탁']
            if '탁' not in P and any(w[-1]=='탁' for w in outs(W,'균')):
                need('H5','탁주꾼')
                if '면회객' in W: v+=[('H6',w) for w in outs(W,'탁') if w[-1] not in P and w[-1] not in '객꾼']
    if '면회객' in W:
        need('H6','객꾼','객객','몽둥이춤','춤가락')
        v+=[('H6',w) for w in outs(W,'객') if w!='객객' and w[-1] not in P and w[-1] not in '몽첩꾼']
        v+=[('H6',w) for w in outs(W,'춤') if w not in('춤가락','춤꾼')]
        if '락' not in P: v.append(('H6','no 락-면'))
    return v
def maximal(F):
    W=set(F)
    while True:
        b=[w for h,w in viol(W) if not w.startswith(('missing','no '))]
        if not b: return W
        W-=set(b)
if __name__=='__main__':
    for k in (16,20,24,28,32,'full'):
        L=load(k); v=viol(L); print(k,len(L),'violations',len(v),v if len(v)<60 else '')
    F=load('full'); v=viol(F); d=defaultdict(list)
    for h,w in v: d[h].append(w)
    for h in sorted(d): print(h,len(d[h]),' '.join(d[h]))
    M=maximal(F); print('maximal sublist',len(M),'removed',len(F)-len(M),'viol',viol(M)); print(sorted(set(F)-M))
    print('P size full',len(Pset(F)),'in M',len(Pset(M)))

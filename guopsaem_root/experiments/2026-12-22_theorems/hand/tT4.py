# T4 (looped gates) vs raw search, with three controls
import random; from rawpy import raw; from collections import Counter,defaultdict
from core import core
random.seed(5); MID='가다마바사아자차카타'
def build():
    m=random.choice((2,2,3)); g=list('객겅첩'[:m]); p=list('벽죽')[:random.randint(1,2)]; o=list('균탁급')[:random.randint(1,3)]; W=set()
    add=lambda a,b:(W.add(a+random.choice(MID)+b))
    for x in g: W.add('면'+random.choice(MID)+x); W.add(x+x)
    for x in p:
        for i in range(m): W.add(x+MID[i]+'면')
        for _ in range(random.randint(0,2)): add(x,random.choice(g+p+o))
    for x in g:
        for _ in range(random.randint(0,2)): add(x,random.choice(p+o+o+['면']))
    for x in o:
        for _ in range(random.randint(1,2)): add(x,random.choice(g+p+o+o+['면']))
        if random.random()<.4: W.add(x+x)
    return m,sorted(W)
def hyp(W,ign=''):
    "returns set of violated hypotheses"
    ex=[w for w in W if w[0]=='면']; m=len(ex); bad=set()
    if len({w[-1] for w in ex})<m or any(w[-1]=='면' for w in ex): bad.add('exits')
    cnt=Counter(w[0] for w in W if w[-1]=='면'); P={x for x in cnt if cnt[x]>=m and x!='면'}
    H=[w for w in W if w[0]!='면' and w[0] not in P]; gates=[w[-1] for w in ex if w[-1] not in P]
    adj=defaultdict(list)
    for w in H:
        if w[0]!=w[-1]: adj[w[0]].append(w)
    for x in gates:
        if sum(w[0]==w[-1]==x for w in W)%2==0: bad.add('loop')
        seen={x};q=[x]
        for y in q:
            for w in adj[y]:
                if w[-1] not in seen: seen.add(w[-1]); q.append(w[-1])
        if any(y!=x and y in seen for y in gates): bad.add('path')
        # odd closed trail through x, other loops included
        G=[w for w in H if not(w[0]==w[-1]==x)]
        def go(h,left,par):
            for w in left:
                if w[0]==h:
                    if w[-1]==x and not par: return True
                    if go(w[-1],[u for u in left if u!=w],1-par): return True
            return False
        if len(G)<=13 and go(x,G,0) or len(G)>13: bad.add('odd')
    return bad
A=[];K=[]
for _ in range(9000):
    m,W=build()
    if len(W)>26: continue
    b=hyp(W); kind='ok'
    if not b and random.random()<.35:   # controls made from valid instances
        kind=random.choice(('drop a loop','one P word fewer than exits'))
        if kind=='drop a loop':
            x=random.choice([w[-1] for w in W if w[0]=='면']); W=[w for w in W if w!=x+x]
        else:
            c=[w for w in W if w[-1]=='면' and w[0] in '벽죽']; W=[w for w in W if w!=random.choice(c)] if c else W
        if not hyp(W): kind='ok'
    elif b=={'path'}: kind='path between gates'
    elif b: continue
    A.append(('면',W)); K.append(kind)
R=raw(A,to=55); C=Counter(zip(K,R)); print(dict(C))
st=[core(W,'면',onedoor=od)[0].get('면') for (h,W),k in zip(A,K) if k=='ok' for od in (False,True)]
print('valid instances',len(st)//2,'| already static with rules (1)-(3):',sum(x is not None for x in st[::2]),'| with one-door too:',sum(x is not None for x in st[1::2]))

# T1 (odd loop) and one-door corollary against raw exhaustive search on random dictionaries with 두음 conversion
import random,sys; sys.path.insert(0,'.')
from rawpy import raw; from lists import conv
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 7)
SY='락낙름늠려여면꾼둑형'
def rnd(n,m,ploop):
    S=random.sample(SY,n); W=set()
    while len(W)<m:
        a=random.choice(S); b=a if random.random()<ploop else random.choice(S); W.add(a+random.choice('가나다라마바사아자차')+b)
    return S,sorted(W)
def legal(W,h): return [w for w in W if w[0] in(h,conv(h))]
def loops(W,v,start):
    "words v->v playable from no other syllable that can ever be held"
    held={start}|{w[-1] for w in W}
    return [w for w in W if w[-1]==v and w[0] in(v,conv(v)) and not any(u!=v and w[0] in(u,conv(u)) for u in held)]
def anyloops(W,v): return [w for w in W if w[-1]==v and w[0] in (v,conv(v))]
def oddtrail(W,v):
    "is there an odd closed trail through v in W (no word twice)?"
    def go(h,left,par):
        for w in legal(left,h):
            if w[-1]==v and not par: return True   # this word makes length odd
            if w[-1]==v: 
                if go(v,[x for x in left if x!=w],1-par): return True
            elif go(w[-1],[x for x in left if x!=w],1-par): return True
        return False
    return go(v,W,0)
I=[];K=[]
for _ in range(60000):
    n=random.randint(3,6); S,W=rnd(n,random.randint(5,11),.25); v=random.choice(S); lp=loops(W,v,v)
    if len(lp)!=len(anyloops(W,v)): continue      # shared loops: outside the hypothesis
    G0=[w for w in W if w not in lp]
    if not lp and random.random()<.8: continue
    odd=oddtrail(G0,v) if len(G0)<=10 else None
    if odd is None: continue
    way=any(True for w in G0 if w[-1]==v)
    I.append((v,W)); K.append((len(lp)%2,odd,way,len(lp)>1,len(legal(G0,v))>0))
R=raw(I)
from collections import Counter
C=Counter(); 
for r,k in zip(R,K): C[(k[0],k[1],r)]+=1
print('T1 cases (odd#loops, odd closed trail, value):',dict(C))
print('  hypothesis true with a way back (even trails possible):',Counter(r for r,k in zip(R,K) if k[0] and not k[1] and k[2]),' with >=3 loops:',Counter(r for r,k in zip(R,K) if k[0] and not k[1] and k[3]))
# one-door: v has odd loops, exactly one other word e ends at v, token elsewhere: value unchanged when e is deleted
I=[];n=0; J=[]
for _ in range(40000):
    S,W=rnd(random.randint(3,6),random.randint(7,14),.25); h=random.choice(S)
    for v in S:
        if v==h: continue
        lp=loops(W,v,h); al=anyloops(W,v); doors=[w for w in W if w[-1]==v and w not in al]
        if len(lp)==len(al) and len(doors) in(1,2):
            for e in doors[:1]: I.append((h,W)); J.append((len(lp)%2,len(doors))); I.append((h,[w for w in W if w!=e]));
R=raw(I); C=Counter()
for i,j in enumerate(J): C[(j,'same' if R[2*i]==R[2*i+1] else 'DIFF')]+=1
print('one-door ((odd loops,#doors), value unchanged by deleting a door):',dict(C))

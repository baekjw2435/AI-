import random; from rawpy import raw; from itertools import product
random.seed(9)
# smallest: v has an odd loop but holder loses (T1 without parity hypothesis)
def small(S,make,m,N=40000):
    A=[];seen=set()
    for _ in range(N):
        W=make(m); 
        if W is None: continue
        k=tuple(W)
        if k in seen: continue
        seen.add(k); A.append(W)
    return A
def mk1(m):
    S='형틀름균'; W={'형가형'}
    while len(W)<m: W.add(random.choice(S)+random.choice('가나')+random.choice(S))
    return sorted(W) if sum(w[0]==w[-1]=='형' for w in W)==1 else None
for m in range(2,9):
    A=small('',mk1,m); R=raw([('형',W) for W in A]); b=[W for W,r in zip(A,R) if r=='L']
    if b: print('T1 without parity: m',m,min(b)); break
def mk2(m):
    S='겅름벽'; W={'면가겅','면가름','겅가겅','름가름'}
    while len(W)<m: W.add(random.choice(S)+random.choice('가나')+random.choice(S+'면'))
    return sorted(W) if all(sum(w[0]==w[-1]==x for w in W)==1 for x in '겅름') else None
for m in range(4,12):
    A=small('',mk2,m); R=raw([('면',W) for W in A]); b=[W for W,r in zip(A,R) if r=='W']
    if b: print('every exit looped but 면 wins: m',m,min(b)); break

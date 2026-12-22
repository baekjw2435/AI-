"""play the REAL game on the full 2,276 list: B always plays a reply that wins the sink game (hands 면 back). How often does B ever run out of such a reply?"""
import sys, random, time; seed=int(sys.argv[1]); T=float(sys.argv[2]); mode=sys.argv[3]; sys.argv=['x']
from sink import *; from multiprocessing import Pool
ALLW=set(F); FULL={}
for w in F: FULL.setdefault(w[0],[]).append(w)
pl=lambda s,U:[w for a in {s,conv(s)} for w in FULL.get(a,()) if w not in U]
OUTC={}
def good(y,U):
    L=play(y,U); d=[w for w in L if w[-1]=='면']
    if d: return d
    return [w for w in L if sink(w[-1],U|{w})=='L']
def game(rng,mode):
    U=frozenset(); y='면'; h=[]; exc=0
    while True:
        A=pl(y,U)
        if not A: return 'B',exc,h
        if y=='면': exc+=1
        if mode=='h' and y!='면':        # hostile: the move leaving B the fewest good replies
            c=[(len(good(w[-1],U|{w}) if w[-1]!='면' else []),rng.random(),w) for w in A]; w=min(c)[2]
        elif mode=='h': c=[(len(good(w[-1],U|{w})),rng.random(),w) for w in A]; w=min(c)[2] if rng.random()<.6 else rng.choice(A)
        else: w=rng.choice(A)
        U|={w}; h.append(w); y=w[-1]
        if y=='면': return '?',exc,h
        g=good(y,U)
        if not g: return 'X',exc,h
        # keep options: prefer the reply whose first letters are rich
        b=max(g,key=lambda v:(len(play(y,U)) if v[-1]!='면' else len([1 for q in play(y,U) if q[-1]=='면']),rng.random())) if rng.random()<.5 else rng.choice(g)
        U|={b}; h.append(b); y=b[-1]
if __name__=='__main__':
    rng=random.Random(seed); t=time.time(); n={}; ex={}; bad=[]
    while time.time()-t<T:
        r,e,h=game(rng,mode); n[r]=n.get(r,0)+1; ex[e]=ex.get(e,0)+1
        if r!='B': bad.append((e,h))
    print(mode,seed,n,'나들이 수',dict(sorted(ex.items())),CNT); bad.sort(key=lambda t:len(t[1]))
    for e,h in bad[:4]: print('  실패',e,len(h),' '.join(h))

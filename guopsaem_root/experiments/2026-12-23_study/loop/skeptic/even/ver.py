from functools import lru_cache
import itertools,sys
B=[tuple(x.split('>')) for x in sys.argv[1].split()]
s=sys.argv[2]
@lru_cache(None)
def win(bd,y):  # bd: frozenset of indices
    return any(y in B[i][0] and not win(bd-{i},B[i][1]) for i in bd)
full=frozenset(range(len(B))); h=next(i for i in full if B[i]==(s,s))
print('win',{y:win(full,y) for y in 'abcdefgh' if any(y in a+b for a,b in B)})
def paths(A,y,p):
    for i in A:
        if y in B[i][0]:
            q=p+[i]; yield A-{i},q
            yield from paths(A-{i},B[i][1],q)
n=0;ns=0;nl=0;nsl=0
for A,q in paths(full-{h},s,[]):
    if B[q[-1]][1]!=s or len(q)%2==0: continue
    n+=1; bd=full; ok=True
    for i in q:
        bd=bd-{i}; t=B[i][1]
        if win(bd,t)==win(bd-{h},t): ok=False
    lf=all(not(B[i][0]==B[i][1]) for i in q)
    ns+=ok; nl+=lf; nsl+=ok and lf
    if ok or lf: print('split' if ok else '     ','loopfree' if lf else '        ',' '.join('>'.join(B[i]) for i in q))
print('odd returns avoiding h',n,'all-split',ns,'loopfree',nl,'both',nsl)

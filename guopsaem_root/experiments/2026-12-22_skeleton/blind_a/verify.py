"""checks every dictionary fact used in the proofs, straight from dict.txt"""
from base import *
import hashlib
assert hashlib.sha256(open(D+'/dict.txt','rb').read()).hexdigest()=='07722e5c24a50fabaaf9dbb688ef239f7f87d4d40d9e99e4b542e0c81cd32cd6'
assert len(W)==2280==len(set(W)) and conv('면') is None
inn=lambda x:[w for w in W if w[-1]==x]
nodes=set(w[-1] for w in W)|{'면'}
recv=lambda s:[x for x in nodes if x==s or conv(x)==s]
print('면 first moves',len(out('면')),out('면'))
iso=[]
for x in sorted(nodes):
    lp=[w for w in out(x) if w[-1]==x]; o=[w for w in inn(x) if w not in lp]
    if len(lp)==1 and len(o)==1 and recv(lp[0][0])==[x]: iso.append((x,lp[0],o[0]))
print('isolated-loop nodes',len(iso),iso)
for x in '흉벳짚뽈홰넬슨몽꾼둑긍밑칙쟁': print(x,'recv',recv(x),'out',len(out(x)),out(x) if len(out(x))<12 else '','in',len(inn(x)),inn(x) if len(inn(x))<16 else '')
# explicit tree for 넬/슨 : raw replay, every reply of the loser enumerated
def lose(x,U): # receiver x loses, using only the strategy 몽꾼 / 둑슨
    P={'몽':'몽꾼','둑':'둑슨'}
    for w in [w for w in out(x) if w not in U]:
        y=w[-1]; v=P[y]; assert v in out(y) and v not in U|{w}
        print('   ',x,':',w,'->',v); lose(v[-1],U|{w,v})
    if not [w for w in out(x) if w not in U]: print('   ',x,'has no word left: receiver loses; used',sorted(U))
for f in ['면플란넬','면후란넬']: print(f,'넬슨'); lose('슨',frozenset({f,'넬슨'}))
for e in ['갬비슨','규슨','엠프슨','잇슨']: print(e); lose('슨',frozenset({e}))
print('words into 갬 규 넬 엠 릿:',[w for w in W if w[-1] in '갬규넬엠릿'])
print('반복 고리: words per syllable ending at itself >1:',{x:[w for w in out(x) if w[-1]==x] for x in nodes if len([w for w in out(x) if w[-1]==x])>1})
# 2-cycles
c=0
for w in W:
    for v in out(w[-1]):
        if v!=w and v[-1] in recv(w[0]) and w[0]!=w[-1] : c+=1
print('ordered pairs w:s->y, v:y->x with s playable at x, w not a loop:',c, [ (w,v) for w in W for v in out(w[-1]) if v!=w and w[0]!=w[-1] and v[-1] in recv(w[0])][:12])

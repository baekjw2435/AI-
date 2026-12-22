from facts2 import *
Q={}
for n in ('c_P2P4','c_P3part'):
    for l in open(f'../r6_ker/{n}.q'):
        a=l.split(); Q[a[0],frozenset(a[2:])]=a[1]
R=[w for w in play('면') if w not in('면벚','면사포구름')]
def legal(line):
    s='면'; U=[]
    for w in line: assert w in play(s,U+R),(w,s); U.append(w); s=w[-1]
    return s,U
seen={}
for (y,U),r in Q.items():
    pass
def replies(line):
    s,U=legal(line.split()); by={}
    for w in play(s,U+R):
        by.setdefault(w[-1],[]).append(w)
    out=[]
    for t,ws in by.items():
        v=[Q.get((t,frozenset(R+U+[w]))) for w in ws]
        out.append((t,ws,[x for x in v if x]))
    print('\nafter',line,'| at',s,'player','A' if len(U)%2==0 else 'B'); print('  certified W for B:',[ws for t,ws,v in out if v and set(v)=={'W'}]); print('  not:',[ws for t,ws,v in out if not v])
P3='면벚 벚꽃잎 잎덧거름 늠름 늠균'
for l in (P3+' 균핵균',P3+' 균핵균 균현 현폄',P3+' 균핵균 균현 현폄 폄칭 칭안현',P3+' 균핵균 균현 현폄 폄칭 칭안현 현윤 윤멸'): replies(l)
print(play('폄'),play('칭'),play('윤'))
# legality of every query (some order of play exists?): just replay in file order
bad=0
for n in ('c_P2P4','c_P3part','c_P2p'):
    for l in open(f'../r6_ker/{n}.q'):
        a=l.split(); s='면'; U=[]; ok=True
        for w in a[2:]:
            if w in R: continue
            if w not in play(s,U): ok=False; break
            U.append(w); s=w[-1]
        ok=ok and s==a[0] and set(R)<=set(a[2:]); bad+=not ok
print('queries not replayable in order from 면:',bad)

"""python3 five6.py exe 총초 이름 '순서(뺄 글자들)' [t목록]   다섯 단어 판(착 포함) + 억쟁긍험혜 를 문 쓴 뒤 → 착 쓴 뒤 → 처음 순서로"""
import sys,os; A=sys.argv[:]; sys.argv=['x']
from stair import *
from phase0 import GK,G
from dumpq import save
exe,tot,name=A[1],float(A[2]),A[3]; TL=[float(x) for x in (A[5] if len(A)>5 else '2,6,20,60').split(',')]
L=start(5,'',exe=exe,tt=8)
for o in os.environ.get('OPT','').split(';'):
    if o.strip(): L.p.stdin.write('-20 '+o+'\n')
T=time.time(); P=lambda z: list(dict.fromkeys((G+' '+GK[z]).split())); CC=['착즙','즙청',next(w for w in F if w[0]=='청' and w[-1]=='면')]; LOG=[]; five='긍 억 쟁 험 혜'.split(); cb=itertools.combinations; done={}
def U(X,D=()): X=[nm(x) for x in X]; return [w for w in FW if w not in X]+list(D)
def ask(X,D,t,tag):
    k=(X,tuple(D))
    if k in done: return done[k]
    if time.time()-T>tot: return '?'
    L.sett(min(t,max(1,tot-(time.time()-T)))); r=L.ask2(U(X,D),'면')
    if r!='?': LOG.append((L.id(),'면',U(X,D),int(r=='W'))); done[k]=r
    if L.sec>2 or tag[:2]=='**' or r=='W': print(f'{time.time()-T:5.0f}s {tag:8} {"".join(X):8} {r} {L.sec:.1f}s 규칙 {L.nb} 노드 {L.nodes/1e3:.0f}k',flush=True)
    return r
O=[tuple(x for x in five if x!=y) for y in A[4]]
for k in (1,2):
    for z in five:
        for X in cb([x for x in five if x!=z],k):
            for e in ([],CC): ask(X,P(z)+e,3,'P1'+z)
            ask(X+('착',),P(z),3,'P1'+z)
    for X in cb(five,k):
        ask(X,CC,3,'C'); ask(X+('착',),[],3,'0')
for X in cb(five,3): ask(X,[],5,'0'); ask(X,CC,5,'C'); ask(X+('착',),[],5,'0')
print('준비 끝 %.0fs'%(time.time()-T),L.nb,flush=True)
five_=tuple(five); six=five_+('착',)
if '6' in A[4]:
  O=[tuple(x for x in five if x!=y) for y in '험쟁긍억혜']
for t in TL:
    if '6' in A[4]:
        for Y in O:
            for z in Y:
                X=tuple(x for x in Y if x!=z); ask(X,P(z),t,'P1'+z); ask(X,P(z)+CC,t,'P1C'+z); ask(X+('착',),P(z),t,'P1착'+z)
            ask(Y,[],t,'0'); ask(Y,CC,t,'C'); ask(Y+('착',),[],t,'**0')
        for z in five:
            X=tuple(x for x in five if x!=z); ask(X,P(z),t,'P1'+z); ask(X,P(z)+CC,t,'P1C'+z); ask(X+('착',),P(z),t,'P1착'+z)
        ask(five_,[],t,'**0'); ask(five_,CC,t,'**C'); ask(six,[],t,'**0')
        print('round',t,len(LOG),'%.0fs'%(time.time()-T),flush=True); (name!='-' and save(L,LOG,name))
        if six in [k[0] for k in done if not k[1]] or time.time()-T>tot: break
        continue
    for Y in O:
        if (Y+('착',),()) in done: continue
        for z in Y:
            X=tuple(x for x in Y if x!=z); ask(X,P(z),t,'P1'+z); ask(X,P(z)+CC,t,'P1C'+z); ask(X+('착',),P(z),t,'P1착'+z)
        ask(Y,[],t,'0'); ask(Y,CC,t,'C'); ask(Y+('착',),[],t,'**0')
        if time.time()-T>tot: break
    print('round',t,len(LOG),'%.0fs'%(time.time()-T),flush=True); (name!='-' and save(L,LOG,name))
    if time.time()-T>tot: break

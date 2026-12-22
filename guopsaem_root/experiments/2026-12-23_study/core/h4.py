"""문 쓴 뒤 네 단어 판을 'A의 첫 단어 x → B의 표준 답 r(x)' 로 쪼개 하나씩 푼다. h4.py exe 옵션 총초 이름 '글자들' z목록 t목록"""
import sys; from hub6 import *
P=lambda z: list(dict.fromkeys((G+' '+GK[z]).split())); cb=itertools.combinations
RP={'억':'억패듯','쟁':'쟁볕','험':'험드럼','긍':'긍휼','혜':'혜휼'}; five='긍 억 쟁 험 혜'.split()
exe,opt,tot,name=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]; ZS=sys.argv[5]; TL=[float(x) for x in sys.argv[6].split(',')]
C=Climb(exe,opt,tt=8); H1=['긍휼','휼형','형성면']; H2=['혜휼','휼형','형성면']
def show(tag,r): C.say(tag,r,'%.1fs'%C.L.sec,'%.0fk'%(C.L.nodes/1e3),'상자',C.L.nb,C.L.last.split(' p ')[1].split(' rootbox')[0] if r=='?' else '')
for k in (1,2,3):
    for Y in cb(five,k):
        for D in [P(z) for z in five]+[H1,H2,[]]: C.ask(U(Y,D),t=2)
C.say('준비',C.L.nb,len(C.LOG),collections.Counter(C.done.values()))
def sub(Y,D,t,dep=0):
    """면을 A가 받는 판 (Y,D)이 L인가: x마다 B의 표준 답 뒤 국면을 먼저 묻는다"""
    u=U(Y,D); bad=[]
    if C.done.get(('면',frozenset(u)))=='L': return 'L'
    for x in Y:
        v=u+[nm(x),RP[x]]; y=RP[x][-1]
        if (y,frozenset(v)) in C.done: continue
        r=C.ask(v,y,t); show('· '*dep+''.join(Y)+'@'+' '.join(D)[-18:]+' '+x+' '+RP[x],r)
        if r!='L':
            bad.append((x,r)); c=collections.Counter(); hs=[(nleft(C.L,w),-n,w) for n,w in C.hubs(20)]; hs.sort(key=lambda a:a[:2])
            for m,n,w in hs: c[(m,C.ask(w,t=max(0.6,t/12)))]+=1
            C.say('· '*dep+'   길목',dict(c))
        else: C.hubs(0)
    r=C.ask(u,t=t if not bad else 2); show('· '*dep+''.join(Y)+'@'+' '.join(D)[-18:]+' 전체',r); return r
for t in TL:
    for z in ZS:
        if time.time()-C.T>tot: break
        if z=='0': r=C.ask(U(five),t=t); show('다섯 단어',r)
        elif z in '12': Y=tuple(w for w in five if w!='긍혜'[int(z)-1]); r=C.ask(U(Y,H1 if z=='1' else H2),t=t); show(''.join(Y)+'@'+' '.join(H1 if z=='1' else H2),r)
        else: sub(tuple(w for w in five if w!=z),P(z),t)
        C.save(name)
    C.save(name); C.say('저장',len(C.LOG))
    if time.time()-C.T>tot: break

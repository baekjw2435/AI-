"""잎 Q1(균탁 탁객 객객), Q2(+균핵균)의 '객' 값을 길목 계단으로 푼다. gq.py 상태 총초"""
from par import *
from hub2x import climb
k=sys.argv[1]; tot=float(sys.argv[2]); L=start(1,'1 5 1 1',tt=14); T=time.time(); D=G+S0[k].split()+['균탁','탁객','객객']; Qs={'Q1':D,'Q2':D+['균핵균']}; S=[s for s in L.b.S if s!='면']
R=['늠름','늠쩍','늠균','늠급']; TL=['틀시험','틀톱','틀기름','틀가락']; al=lambda D: [w for w in F if w not in D and w[0]!='면']
def ask(D,y,t): L.sett(t); return L.ask2(U('객',D),y)
def step(tag,ex,t,cl):
    o=[]
    for q,DD in Qs.items():
        E=DD+[w for w in ex if w not in DD]
        if cl: climb(L,U('객',E),S,cl,0.2,'',False)
        r=ask(E,'객',t); ks=''.join(w[-1]+ask(E+[w],w[-1],0.5) for w in opts('객',E) if w[-1] in '격락죽창춘현몽형회행')
        o.append(f'{q} 객 {r} [{ks}]')
    print(f'{time.time()-T:4.0f}s 막은 단어 {tag:22} '+' | '.join(o)+f' 규칙 {L.nb}',flush=True)
for a in range(5):          # 름 a개
    for Y in itertools.combinations(R,a):
        if any(w in D for w in Y): continue
        for b in range(0,5 if a<2 else 1):
            for Z in itertools.combinations(TL,b):
                if time.time()-T>tot*0.6: break
                if a and b>1: continue
                ex=[w for w in R if w not in Y]+[w for w in TL if w not in Z]; step('름:'+(' '.join(Y) or '-')+' 틀:'+(' '.join(Z) or '-'),ex,2.5,3)
t=5
while time.time()-T<tot:
    for q,DD in Qs.items():
        ks=[]
        for w in opts('객',DD):
            if w[-1] in '꾼첩': continue
            ks.append(w[-1]+ask(DD+[w],w[-1],t))
        print(f'{time.time()-T:4.0f}s 전체 {q} t={t} 객 {ask(DD,"객",t)} '+' '.join(ks),flush=True)
    t*=2

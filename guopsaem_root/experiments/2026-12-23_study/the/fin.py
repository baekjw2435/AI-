"""마지막 확인: P2의 모든 부분집합, 도화선 한 단어 제거, 고리 갈림 자리들 + 증명서"""
from par import *
L=start(1,'1 5 1 1',tt=8); LOG=[]; T=time.time()
def ask(X,D,y,t):
    L.sett(t); r=L.ask2(U(X,D),y)
    if r!='?': LOG.append((L.id(),y,U(X,D),int(r=='W')))
    return r
E8='긍 억 쟁 험 착 혜 객 첩'.split(); P2=['꾼둑','꾼둑꾼둑']; c=collections.Counter()
for k in range(1,9):
    for X in itertools.combinations(E8,k): c[k,ask(','.join(X),P2,'면',2)]+=1
print('P2 여덟 단어의 모든 부분집합',dict(c),'%.0fs'%(time.time()-T),flush=True)
A7=','.join(E8)
print('P2 여덟+하나',{h:ask(A7+','+h,P2,'면',4) for h in ('겅','대칭','벚','사')},flush=True)
P1a=G+['억지꾼']
o={}
for w in '탁객 균탁 첩첩 꽝꽝 둑지꽝 꾼둑꾼둑 볕뉘 겅뚱 쇄겅 꽝쇄 휼방지쟁 춤알못'.split():
    ask('객',P1a+[w],'면',1); ask('긍',P1a+[w],'면',1); o[w]=ask('객,긍',P1a+[w],'면',4)
print('{객,긍}@P1(억) + 한 단어',o,flush=True)
for k in ('긍2','긍1','억','쟁','혜'):
    D=G+S0[k].split(); a={w:ask('객',D+['균핵균',w],w[-1],1) for w in opts('균',D+['균핵균'])}; b={w:ask('객',D+['균핵균','균탁','탁객',w],w[-1],1) for w in opts('객',D+['균핵균','균탁','탁객'])}; d={w:ask('객',D+['균탁',w],w[-1],1) for w in opts('탁',D+['균탁'])}
    print(k,'W 아닌 것: 균핵균 뒤',[w for w in a if a[w]!='W'],'탁객 뒤',[w for w in b if b[w]!='W'],'균탁 뒤',[w for w in d if d[w]!='W'],flush=True)
D=G+S0['긍1'].split()+['균탁','탁객','객객']
for ad in (['늠쩍','늠급'],['늠급'],['늠쩍'],[]): climb(L,U('객',D+ad),[s for s in L.b.S if s!='면'],8,0.4,'',False)
print('Π',ask('객',D,'객',15))
import cert; p=f'cw{os.getpid()}.txt'; L.dumpall(p,[q[0] for q in LOG]); print('증명서',len(LOG),*cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG),'%.0fs'%(time.time()-T),flush=True); os.remove(p)

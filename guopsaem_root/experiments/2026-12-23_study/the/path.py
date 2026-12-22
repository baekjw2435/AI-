"""도화선의 A 차례마다: 도화선 말고 다른 수는 모두 B가 이기는가 (증명서까지)"""
from par import *
from phase import GK
L=start(1,'1 5 1 1',tt=8); LOG=[]; T=time.time(); memo={}
def ask(X,D,y,t):
    L.sett(t); r=L.ask2(U(X,D),y)
    if r!='?': LOG.append((L.id(),y,U(X,D),int(r=='W')))
    return r
def P(z): return list(dict.fromkeys(G+GK[z].split()))
LONG='쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱'.split()
FUS={'긍':['긍휼','휼방지쟁']+LONG,'혜':['혜휼','휼방지쟁']+LONG,'쟁':LONG,'억':['억샛잎','잎덧거름','늠름','늠균']}
END={'긍':['뚱그스름','늠름','늠균'],'혜':['뚱그스름','늠름','늠균'],'쟁':['뚱그스름','늠름','늠균'],'억':[]}
for x in FUS:
    for z in [z for z in '긍억쟁험혜' if z!=x and {x,z}!={'긍','혜'}]:
        B=P(z)
        if any(w in B for w in FUS[x]): print(x,z,'수순 겹침'); continue
        out=[]; r0=ask('긍'if 0 else x,B+GK['객'].split(),'면',2)   # A가 면회객을 먼저: 문은 이미 씀 → 아래에서 직접 확인
        rk=ask(x,B,'객',3); path=FUS[x]+END[x]
        for i in range(1,len(path)+1,2):   # path[:i] 뒤 A 차례
            D=B+path[:i]; y=path[i-1][-1]; nx=path[i] if i<len(path) else None
            bad=[w for w in opts(y,D) if ask('객',D+[w],w[-1],2)!='W' and w!=nx]
            if bad: out.append(f'{path[i-1]}: {" ".join(bad)}')
        print(f'{time.time()-T:4.0f}s {{객,{x}}}@P1({z}) 면회객 뒤 B: {rk} | 도화선 밖에서 안 끝난 A의 수:',' / '.join(out) or '없음',flush=True)
import cert; p=f'cw{os.getpid()}.txt'; L.dumpall(p,[q[0] for q in LOG]); print('증명서',len(LOG),*cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG),'%.0fs'%(time.time()-T),flush=True); os.remove(p)

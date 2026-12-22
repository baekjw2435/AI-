"""합성 정리로 세 단어·네 단어 판 예측: P1(z)=문을 z로 쓴 뒤"""
from sup import *
from phase import GK,G
E8='긍 억 첩 쟁 험 착 혜 객'.split(); CHM=next(w for w in F if w[0]=='청' and w[-1]=='면'); t=float(sys.argv[1]); LOG=[]
def st(z): 
    if z in GK: return list(dict.fromkeys((G+' '+GK[z]).split()))
    if z=='착': return ['착즙','즙청',CHM]
def v(X,D):
    L.sett(t); r=L.ask2(U(','.join(X),D),'면')
    if r!='?': LOG.append((L.id(),'면',U(','.join(X),D),int(r=='W')))
    return r
for x in E8: v((x,),[])
P1={}
for z in E8:
    if z=='첩': continue
    for x in E8:
        if x!=z: r=v((x,),st(z)); 
        if x!=z and r!='L': print('한 단어',x,z,r)
    for X in itertools.combinations([x for x in E8 if x!=z],2): P1[z,X]=v(X,st(z))
print('P1 두 단어 표 (z: 풀리지 않은 쌍)')
for z in E8:
    if z!='첩': print(z,'L',sum(P1[z,X]=='L' for (q,X) in P1 if q==z),'나머지',' '.join(''.join(X)+P1[z,X] for (q,X) in P1 if q==z and P1[z,X]!='L'),flush=True)
pred=[];no=[]
for X in itertools.combinations(E8,3):
    ok=all(x=='첩' or P1[x,tuple(y for y in X if y!=x)]=='L' for x in X)
    (pred if ok else no).append(''.join(X))
print('합성으로 L 예측(첩을 먼저 내는 경우는 따로)',len(pred)); print('예측 안 됨',len(no),' '.join(no))
sol=[X for X in itertools.combinations(E8,3) if v(X,[])=='L']; print('풀이기 L',len(sol)); s=set(map(''.join,sol)); print('예측됐는데 못 풂',set(pred)-s,'풀렸는데 예측 안 됨',s-set(pred))
import cert; p=f'cw{os.getpid()}.txt'; L.dumpall(p,[q[0] for q in LOG]); print('증명서',len(LOG),*cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG),flush=True); os.remove(p)

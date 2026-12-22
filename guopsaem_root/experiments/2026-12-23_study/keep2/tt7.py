import sys,itertools; from stair import *; import dumpq
secs=float(sys.argv[1]); tot=float(sys.argv[2]); L=start(5,'',exe='./core',tt=8); L.p.stdin.write('-20 LIVE 80000\n'); LOG=[]; t0=time.time(); done={}
def ask(U,t,y='면',tag=''):
    k=(y,frozenset(U))
    if done.get(k,'?')!='?': r=done[k]
    else:
        L.sett(t); r=L.ask2(list(U),y); done[k]=r
        if r!='?': LOG.append((L.id(),y,list(U),int(r=='W')))
    if tag: print('%4.0f'%(time.time()-t0),tag,r,L.nb,flush=True)
    return r
RX=lambda X:[w for w in FW if w not in [nm(x) for x in X]]
G='꾼둑 둑슨 슨몽 몽탄면'.split(); GK={'억':['억지꾼'],'쟁':['쟁기꾼'],'험':['험담꾼'],'객':['객꾼'],'긍':['긍휼','휼방지쟁','쟁기꾼'],'혜':['혜휼','휼방지쟁','쟁기꾼']}
LONG='긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객'.split(); TT=['톱톱']
Q1=RX('객')+G+GK['험']+LONG+TT; Q2=Q1+['균핵균']
for r,t in enumerate((1,4,12,25)):
    if time.time()-t0>tot: break
    for x in '긍억쟁험혜객': ask(RX([x])+TT,t/4)
    for a,b in itertools.combinations('긍쟁험혜객',2):
        ask(RX([a,b])+TT,t/4)
    for z in '긍쟁험혜':
        for a in '긍쟁혜험객': ask(RX([a])+TT+G+GK[z],t/4)
    for x in '객': 
        for w in ('객체형',): ask(Q1+[w],t,'형','Q1+객체형')
    ask(Q1,t,'객','Q1(험)+톱톱'); ask(Q2,t,'객','Q2(험)+톱톱')
    for a in '긍혜쟁': ask(RX([a,'객'])+TT+G+GK['험'],t,'면',f'객{a}@P1(험)+톱톱')
    for X in ('객긍쟁','객쟁혜'):
        for x in X:
            rest=[y for y in X if y!=x]; 
            if not ('톱톱' in GK[x]): ask(RX(rest)+TT+G+GK[x],t/2)
        ask(RX(X),0.01); ask(RX(X)+TT,t,'면',X+'+톱톱')
dumpq.save(L,LOG,'ktt'); print('saved',len(LOG))

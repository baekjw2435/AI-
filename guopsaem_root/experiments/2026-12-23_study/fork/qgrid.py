import sys,itertools; from stair import *; import dumpq
z=sys.argv[1]; secs=float(sys.argv[2]); tot=float(sys.argv[3]); name=sys.argv[4]; L=start(5,'',exe='./core',tt=8); L.p.stdin.write('-20 LIVE 80000\n'); LOG=[]; t0=time.time(); done={}
def ask(U,t,y='객'):
    L.sett(t); r=L.ask2(list(U),y)
    if r!='?': LOG.append((L.id(),y,list(U),int(r=='W')))
    return r
G='꾼둑 둑슨 슨몽 몽탄면'.split(); GK={'억':['억지꾼'],'쟁':['쟁기꾼'],'험':['험담꾼']}
LONG='긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객'.split()
B0=[w for w in FW if w!='면회객']+G+GK[z]+LONG
R4=['늠급','늠균','늠쩍','늠름']; TL=['틀시험','틀기름','틀톱','틀가락']; nb=lambda k:''.join(w[1:] for w in R4 if w in k)+'/'+''.join(w[1:] for w in TL if w in k)
bds=[a+b for n in range(9) for i in range(max(0,n-4),min(4,n)+1) for a in itertools.combinations(R4,i) for b in itertools.combinations(TL,n-i)]
for rnd in range(4):
    for K in bds:
        for q in (1,2):
            if (q,K) in done or time.time()-t0>tot: continue
            r=ask(B0+(['균핵균'] if q==2 else [])+[w for w in R4+TL if w not in K],secs*2**rnd)
            if r!='?': done[q,K]=r
    print('round',rnd,'%.0fs'%(time.time()-t0),{(q,v):sum(1 for k,x in done.items() if k[0]==q and x==v) for q in (1,2) for v in 'LW'},L.nb,flush=True)
    if time.time()-t0>tot: break
for q in (1,2): print('Q%d(%s) open:'%(q,z),' '.join(nb(K) for K in bds if (q,K) not in done)); print('   W:',' '.join(nb(K) for K in bds if done.get((q,K))=='W'))
dumpq.save(L,LOG,name); print('saved',len(LOG))

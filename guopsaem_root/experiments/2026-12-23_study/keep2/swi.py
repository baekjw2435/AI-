import sys,itertools; from stair import *; import dumpq
L=start(5,'',exe='./core',tt=8); L.p.stdin.write('-20 LIVE 80000\n'); LOG=[]; t0=time.time(); G='꾼둑 둑슨 슨몽 몽탄면'.split(); GK={'억':['억지꾼'],'쟁':['쟁기꾼'],'험':['험담꾼'],'객':['객꾼'],'긍':['긍휼','휼방지쟁','쟁기꾼'],'혜':['혜휼','휼방지쟁','쟁기꾼']}
c=collections.Counter()
for z in GK:
    R=[y for y in '긍억쟁험혜착객첩' if y!=z]
    for k in range(0,8):
        for X in itertools.combinations(R,k):
            U=[w for w in FW if w not in [nm(x) for x in X]]+G+GK[z]+['꽝꽝']
            for y,e in (('쇄',['꾼둑꾼둑','둑지꽝','꽝쇄']),('꾼',[])):
                if time.time()-t0>70: c['skip']+=1; continue
                L.sett(1); r=L.ask2(U+e,y); c[y+r]+=1
                if r!='?': LOG.append((L.id(),y,U+e,int(r=='W')))
print(dict(c),'%.0fs'%(time.time()-t0)); dumpq.save(L,LOG,'swi')

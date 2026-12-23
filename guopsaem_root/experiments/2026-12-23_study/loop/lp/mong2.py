"""진짜 판, 문을 막 지난 뒤, 첫 단어 2개 남김: 136쌍을 모두 묻고, 안 풀린 것은 시간을 늘려 되풀이"""
import sys,time,itertools; sys.path[:0]=['.','lp']; from hub6 import *
import dumpq
part,T=int(sys.argv[1]),float(sys.argv[2]); C=Climb('./core','LIVE 150000',tt=8); C.vb=0; t0=time.time(); D=['꾼둑','둑슨','슨몽']; L=[Y for i,Y in enumerate(itertools.combinations(FW,2)) if i%2==part]; res={}; t=2
for Y in FW: C.ask([w for w in FW if w!=Y]+D,'면',3)
while time.time()-t0<T:
    todo=[Y for Y in L if res.get(Y,'?')[0]=='?']
    if not todo: break
    for Y in todo:
        if time.time()-t0>T: break
        u=[w for w in FW if w not in Y]+D; r2=C.ask(u,'면',t); r=C.ask(u,'몽',t); res[Y]=r+r2
    c=collections.Counter(res.values()); print('%4.0f초 한 물음 %.0f초'%(time.time()-t0,t),dict(c),'안 풀림:',' '.join(''.join(w[1:]+'+' for w in Y)[:-1]+res[Y] for Y in L if res.get(Y,'?')[0]=='?'),flush=True); t*=2.5
C.save('lp/mong2_%d'%part)

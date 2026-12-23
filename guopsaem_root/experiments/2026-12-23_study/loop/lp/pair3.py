"""문 뒤 두 단어 판(가정 없음): 먼저 춤꾼 길의 쇄(k1/k0)와 한 단어 판을 풀어 규칙을 쌓은 뒤, 쌍을 계단으로 푼다."""
import sys,time; sys.path[:0]=['.','lp']; from hub6 import *; import dumpq
T=float(sys.argv[1]); per=float(sys.argv[2]); P=[x.split('+') for x in sys.argv[3].split(',')]; name=sys.argv[4]; C=Climb('./core','LIVE 250000',tt=8); C.vb=0; t0=time.time(); D=['꾼둑','둑슨','슨몽']; K=D+['둑지꽝','꽝쇄','꾼둑꾼둑','춤꾼','꽝꽝']; key=[]
for S in sorted({x for p in P for x in p}):
    b=[w for w in FW if w[1:]!=S]; C.ask(b+D,'면',3); r=C.solve2(b+K,30,y='쇄') if S in('벚','사포구름','역첩','회객') else C.ask(b+K,'쇄',3); print('%4.0f'%(time.time()-t0),S,'k1 쇄',r,flush=True)
while P and time.time()-t0<T:
    n=[]
    for p in P:
        lf=T-(time.time()-t0)
        if lf<3: n.append(p); continue
        t1=time.time(); u=[w for w in FW if w[1:] not in p]+D; r=C.solve2(u,min(per,lf),y='몽'); print('%4.0f'%(time.time()-t0),'+'.join(p),'몽',r,'%.0f초'%(time.time()-t1),'상자',C.L.nb,flush=True)
        if r=='?': n.append(p)
        else: C.L.sett(5); C.L.ask2(u,'몽'); key.append((C.L.id(),'몽',u,int(r=='W'))); dumpq.save(C.L,key,name)
    P=n; per*=2
print('끝 안 풀림',P,collections.Counter(C.done.values()))

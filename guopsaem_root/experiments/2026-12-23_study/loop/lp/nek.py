"""N판 a형(면 단어 없음, 꾼둑꾼둑 남음: 꾼=승): 모든 글자의 승패. 시간을 두 배씩 늘리며 되풀이. 순서: fw=출구 적은 것부터, bw=들어오는 단어 많은 것부터"""
import sys,time; sys.path[:0]=['.','lp']; from hub6 import *; import dumpq
W=open('dict.txt').read().split(); T,name,order,seed=float(sys.argv[1]),sys.argv[2],sys.argv[3],int(sys.argv[4]); G=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','꽝꽝']; U=[w for w in W if w[-1]=='면' or w[0]=='면']+G+['꾼둑꾼둑']; C=Climb(sys.argv[5],'LIVE 300000;NOISE 3;SEED %d;'%seed+sys.argv[6],tt=10); C.vb=0; t0=time.time(); t=.3; Sy=[s for s in sorted({w[-1] for w in W if w not in U}) if s in C.L.b.ix]; res={}; key=[]; us=set(U)
o=collections.Counter(w[0] for w in W if w not in us); i_=collections.Counter(w[-1] for w in W if w not in us); Sy.sort(key=(lambda s:o[s]) if order=='fw' else (lambda s:-i_[s]))
while time.time()-t0<T:
    td=[s for s in Sy if s not in res]
    if not td: break
    for s in td:
        if time.time()-t0>T: break
        C.L.sett(t); r=C.L.ask2(U,s)
        if r!='?': res[s]=r; key.append((C.L.id(),s,U,int(r=='W')))
    print('%5.0f초 한 물음 %.1f초'%(time.time()-t0,t),'승',sum(r=='W' for r in res.values()),'패',sum(r=='L' for r in res.values()),'모름',len(Sy)-len(res),flush=True); t*=2
print('패:',''.join(s for s in Sy if res.get(s)=='L')); print('모름:',''.join(s for s in Sy if s not in res)); dumpq.save(C.L,key,name)

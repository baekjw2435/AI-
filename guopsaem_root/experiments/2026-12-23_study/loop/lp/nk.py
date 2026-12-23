"""N판 k형(면 단어 없음, 꾼둑꾼둑까지 쓰여 꾼=패): 모든 글자의 승패"""
import sys,time; sys.path[:0]=['.','lp']; from hub6 import *; import dumpq
W=open('dict.txt').read().split(); G=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','꽝꽝','꾼둑꾼둑']; U=[w for w in W if w[-1]=='면' or w[0]=='면']+G; C=Climb('./core','LIVE 250000',tt=8); C.vb=0; t0=time.time(); t=.2; Sy=[s for s in sorted({w[-1] for w in W if w not in U}) if s in C.L.b.ix]; res={}; key=[]
while time.time()-t0<float(sys.argv[1]):
    td=[s for s in Sy if s not in res]
    if not td: break
    for s in td:
        if time.time()-t0>float(sys.argv[1]): break
        C.L.sett(t); r=C.L.ask2(U,s)
        if r!='?': res[s]=r; key.append((C.L.id(),s,U,int(r=='W')))
    t*=2
print('승',sum(r=='W' for r in res.values()),'패',sum(r=='L' for r in res.values()),'모름',[s for s in Sy if s not in res],'%.0f초'%(time.time()-t0)); print('패:',''.join(s for s in Sy if res.get(s)=='L')); dumpq.save(C.L,key,'lp/nk')

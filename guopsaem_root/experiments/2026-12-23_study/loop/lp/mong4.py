"""문을 막 지난 진짜 판(가정 없음), 첫 단어 0~2개 남음: 몽=승·면=패를 증명서로 남긴다"""
import sys,time,itertools; sys.path[:0]=['.','lp']; from hub6 import *; import dumpq
C=Climb('./core','LIVE 150000',tt=8); C.vb=0; t0=time.time(); D=['꾼둑','둑슨','슨몽']; key=[]; op=[]; c=collections.Counter()
for k in (0,1,2):
    for Y in itertools.combinations(FW,k):
        if time.time()-t0>float(sys.argv[1]): break
        u=[w for w in FW if w not in Y]+D; r=[]
        for y in '면몽':
            C.L.sett(2 if k==2 else 5); a=C.L.ask2(u,y); r.append(a)
            if a=='?': break
            key.append((C.L.id(),y,u,int(a=='W')))
        c[k,''.join(r)]+=1
        if '?' in r: op.append('+'.join(w[1:] for w in Y))
print(dict(c),'안 풀림',len(op),' '.join(op),'%.0f초'%(time.time()-t0)); dumpq.save(C.L,key,'lp/mong4')

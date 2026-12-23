import sys,itertools,collections; sys.path[:0]=['.','cross']; from hub6 import *; import dumpq
k,n,per=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); W=open('dict.txt').read().split(); E=[w for w in W if w[-1]=='몽']; D=E+['꾼둑','둑슨']
P='긍회 긍역 긍벚 긍사 억회 억역 억벚 억사 쟁회 쟁역 쟁벚 쟁사 접벚 접사 혜회 혜역 혜벚 혜사 회역 회겅'.split(); N=dict(긍='면긍',회='면회객',역='면역첩',벚='면벚',사='면사포구름',억='면억',쟁='면쟁',접='면접시험',혜='면혜',겅='면겅')
C=Climb('./core','LIVE 60000',tt=8); C.vb=0
for p in P[k::n]:
    S=[N[c] for c in p]; t=time.time(); r=C.solve2([w for w in FW if w not in S]+D,per); print(p,r,'%.0f초'%(time.time()-t),'상자',C.L.nb,flush=True); dumpq.save(C.L,C.LOG,f'tri/pairs_{k}')

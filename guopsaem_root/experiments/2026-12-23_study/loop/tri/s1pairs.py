import sys,itertools,collections; sys.path[:0]=['.','cross']; from hub6 import *; import dumpq
k,n,per=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); W=open('dict.txt').read().split(); D=[w for w in W if w[-1] in '몽꾼']+['둑슨','둑지꽝']
P=[('회객',b) for b in '역첩 겅 대칭 벚 사포구름'.split()]+[('역첩',b) for b in '겅 대칭 벚 사포구름'.split()]+[('겅','벚'),('겅','사포구름'),('벚','사포구름'),('착','벚'),('대칭','벚')]
C=Climb('./core','LIVE 60000',tt=8); C.vb=0
for p in P[k::n]:
    S=['면'+x for x in p]; t=time.time(); r=C.solve2([w for w in FW if w not in S]+D,per); print('+'.join(p),r,'%.0f초'%(time.time()-t),'상자',C.L.nb,flush=True); dumpq.save(C.L,C.LOG,f'tri/s1p_{k}')
print('끝')

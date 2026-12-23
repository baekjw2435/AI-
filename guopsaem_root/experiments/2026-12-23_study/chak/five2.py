import sys,itertools; from hub6 import *
C=Climb('./core','LIVE 400000',tt=6); C.vb=0; N={'겅':'면겅','대':'면대칭','벚':'면벚','사':'면사포구름','첩':'면역첩'}; assert all(v in FW for v in N.values()); T0=time.time()
K=('꾼둑','꾼둑꾼둑'); f=lambda X,D=(): [w for w in FW if w not in {N[c] for c in X}]+list(D)
for nm_,D,tt,ns in (('꾼둑 둘 다 쓰임',K,3,(1,2,3,4,5)),('진짜 판',(),9,(1,2,3))):
    print('==',nm_)
    for n in ns:
        for X in itertools.combinations(N,n):
            if time.time()-T0>float(sys.argv[1]): break
            t=time.time(); r=C.ask(f(X,D),'면',tt); print(''.join(X),r,'%.1f'%(time.time()-t),end=' | ',flush=True)
        print(flush=True)

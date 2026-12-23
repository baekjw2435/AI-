import sys,itertools; from hub6 import *; import dumpq
C=Climb('./core','LIVE 1500000',tt=6); C.vb=0; T0=time.time(); tot=float(sys.argv[1]); tt=float(sys.argv[2])
F7='면긍 면혜 면착 면플란넬 면후란넬 면벨벳 면흉'.split(); f=lambda k: [w for w in FW if w not in k]; H='면쟁 면절정쟁 면억 면접시험 면회객 면역첩 면겅 면대칭 면벚 면사포구름'.split()
R={}
for rnd in range(4):
    for a,b in itertools.combinations(H,2):
        if R.get((a,b),'?')!='?' or time.time()-T0>tot: continue
        t=time.time(); r=C.ask(f(F7+[a,b]),'면',tt*(rnd+1)); R[a,b]=r
        if r!='?': print('%4.0f'%(time.time()-T0),a[1:],b[1:],r,'%.1f'%(time.time()-t),flush=True)
    print('== 바퀴',rnd+1,'%4.0f'%(time.time()-T0),collections.Counter(R.values()),flush=True); dumpq.save(C.L,C.LOG,'h8/f7pp')

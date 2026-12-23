"""문·꽝 장치 뒤, 첫 단어를 Y들만 남긴 진짜 판에서 쇄/꽝/면을 받은 쪽. k0: 꽝꽝 남음(둘째 문 단어도 쓰임), k1: 꽝꽝도 쓰임, a: 꾼둑꾼둑 남음"""
import sys,time; sys.path[:0]=['.','lp']; from hub6 import *; import dumpq
T=float(sys.argv[1]); t=float(sys.argv[2]); Ys=[y.split('+') for y in sys.argv[3].split(',')]; C=Climb('./core','LIVE 200000',tt=8); C.vb=0; t0=time.time(); G=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄']
V={'k0':G+['꾼둑꾼둑'],'k1':G+['꾼둑꾼둑','꽝꽝'],'a0':G,'a1':G+['꽝꽝']}; open_=[(tuple(Y),v) for Y in Ys for v in V]; rnd=0
while open_ and time.time()-t0<T:
    n=[]
    for Y,v in open_:
        u=[w for w in FW if w[1:] not in Y]+V[v]; r2=C.ask(u,'면',min(t,3)); r=C.ask(u,'쇄',min(t,max(.5,T-(time.time()-t0))))
        if r=='?': n.append((Y,v))
        else: print('%4.0f'%(time.time()-t0),'+'.join(Y),v,'쇄',r,'면',r2,'%.1f초'%C.L.sec,flush=True)
    open_=n; t*=2; rnd+=1
print('안 풀림',[('+'.join(Y),v) for Y,v in open_],'%.0f초'%(time.time()-t0)); C.save(sys.argv[4]) if len(sys.argv)>4 else None

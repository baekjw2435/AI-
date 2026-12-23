"""핵심 자리: 첫 단어 S 하나만 남고, 춤꾼 길(k: 꾼둑꾼둑·춤꾼 쓰임) 또는 춤알못 길(a: 꾼둑꾼둑 남음, 춤알못·못둑 쓰임)로 꽝에 온 뒤 쇄를 받은 쪽"""
import sys,time; sys.path[:0]=['.','lp']; from hub6 import *; import dumpq
T=float(sys.argv[1]); G=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄']; V={'k1':G+['꾼둑꾼둑','춤꾼','꽝꽝'],'k0':G+['꾼둑꾼둑','춤꾼'],'a1':G+['춤알못','못둑','꽝꽝'],'a0':G+['춤알못','못둑']}; key=[]
C=Climb('./core','LIVE 200000',tt=8); C.vb=0; t0=time.time(); todo=[x.split(':') for x in sys.argv[2].split(',')]; per=float(sys.argv[3]); name=sys.argv[4]
while todo and time.time()-t0<T:
    n=[]
    for S,v in todo:
        if time.time()-t0>T-3: n.append([S,v]); continue
        u=[w for w in FW if w[1:]!=S]+V[v]; t1=time.time(); r=C.solve2(u,min(per,T-(time.time()-t0)),y='쇄'); print('%4.0f'%(time.time()-t0),S,v,'쇄',r,'%.0f초'%(time.time()-t1),'상자',C.L.nb,flush=True)
        if r=='?': n.append([S,v])
        else: C.L.sett(5); C.L.ask2(u,'쇄'); key.append((C.L.id(),'쇄',u,int(r=='W'))); dumpq.save(C.L,key,name)
    todo=n; per*=2
print('끝 안 풀림',todo,collections.Counter(C.done.values()))

"""2단계 직접 풀이(진짜 판, 첫 단어 17개 다 남음): 둑지꽝이 나온 직후 꽝을 받은 쪽. Z1: 꾼둑 둘 다 쓰임 / Z2: 꾼둑 하나 남음(꾼=승 상수를 가정하지 않고 진짜로 품)"""
import sys; sys.path[:0]=['.','cross']; from hub6 import *; import dumpq
k,T=sys.argv[1],float(sys.argv[2]); G=['둑슨','슨몽','둑지꽝','꾼둑']; U={'Z1':G+['꾼둑꾼둑'],'Z2':G,'Z1s1':G+['꾼둑꾼둑','꽝쇄'],'Z1s2':G+['꾼둑꾼둑','꽝쇄','꽝꽝']}[k]; y='쇄' if 's' in k else '꽝'
C=Climb('./core','LIVE 60000',tt=8); C.vb=0; t=time.time(); r=C.solve2(U,T,y=y); print(k,y,r,'%.1f초'%(time.time()-t),'상자',C.L.nb,flush=True); dumpq.save(C.L,C.LOG,f'tri/z_{k}')

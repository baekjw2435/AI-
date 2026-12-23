import sys,time; sys.path[:0]=['.','lp']; from hub6 import *
W=open('dict.txt').read().split(); G=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','꽝꽝']; U=[w for w in W if w[-1]=='면' or w[0]=='면']+G+(['꾼둑꾼둑'] if sys.argv[2]=='k' else [])
C=Climb(sys.argv[1],sys.argv[3],tt=10); C.vb=0
for y in sys.argv[4]:
    for t in map(float,sys.argv[5].split(',')):
        a=time.time(); C.L.sett(t); r=C.L.ask2(U,y); print(sys.argv[2],y,t,'초 →',r,'실제 %.1f초'%(time.time()-a),C.L.last[:330],flush=True)
        if r!='?': break

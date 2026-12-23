import sys,time,itertools; sys.path[:0]=['.','lp']; from hub6 import *
C=Climb('./core','LIVE 200000',tt=8); C.vb=0; G=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','꾼둑꾼둑']; S=sys.argv[1]; t=float(sys.argv[2]); X='긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤꾼'.split(); base=[w for w in FW if w[1:]!=S]+G
def q(u,k): 
    r=C.ask(base+u+(['꽝꽝'] if k else []),'쇄',t); return r+(' '+' '.join(w for w in [] ) if r!='?' else '')
print(S,'모두 쓰임',q(X,0),q(X,1)); 
for w in X: print('  하나만 쓰임',w,q([w],0),q([w],1),'| 하나만 뺌',q([x for x in X if x!=w],0),q([x for x in X if x!=w],1),flush=True)

"""N판: 면으로 가는 단어와 면 첫 단어를 모두 뺀 판(면=승 상수와 같다). 꾼=승(꾼둑꾼둑 남음), 둑=패. 모든 글자를 받은 쪽의 승패 지도"""
import sys,time; sys.path[:0]=['.','lp']; from hub6 import *
W=open('dict.txt').read().split(); part,np_,t,T=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); extra=sys.argv[5].split() if len(sys.argv)>5 else []
G=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','꽝꽝']; NB=[w for w in W if w[-1]=='면' or w[0]=='면']; C=Climb('./core','LIVE 200000',tt=8); C.vb=0; t0=time.time(); U=NB+G+extra; Sy=sorted({w[-1] for w in W if w not in U}); res={}
L=[s for i,s in enumerate(Sy) if i%np_==part]
while time.time()-t0<T:
    todo=[s for s in L if res.get(s,'?')=='?']
    if not todo: break
    for s in todo:
        if time.time()-t0>T: break
        res[s]=C.ask(U,s,t) if s in C.L.b.ix else 'L'
    t*=3
print(part,'승',''.join(s for s in L if res.get(s)=='W')); print(part,'패',''.join(s for s in L if res.get(s)=='L')); print(part,'모름',''.join(s for s in L if res.get(s,'?')=='?'),'%.0f초'%(time.time()-t0))

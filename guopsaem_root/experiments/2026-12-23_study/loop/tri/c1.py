"""1단계에서 면=패 상수(첫 단어 없음)로 놓았을 때: 첫 단어 x마다 B가 이기는 답을 모두. 되돌리기 답(…면으로 이어지는 것)과 그 밖."""
import sys,collections; sys.path[:0]=['.','cross']; from hub6 import *
W=open('dict.txt').read().split(); D=[w for w in W if w[-1] in '몽꾼']+['둑슨','둑지꽝']; C=Climb('./core','LIVE 300000',tt=5); C.vb=0
for x in '긍 억 쟁 접시험 혜 착 회객 역첩 겅 대칭 벚 사포구름'.split():
    y=x[-1]; o=[w for w in W if w[0] in (y,du_(y)) and w not in D] if False else None
    from rf import du
    o=[w for w in W if w[0] in (y,du(y)) and w not in D]; r={w:C.ask(FW+D+[w],w[-1],0.35) for w in o}
    print(x,'| 이기는 답:',' '.join(w for w in o if r[w]=='L'),'| 모름:',' '.join(w for w in o if r[w]=='?'),'| 지는 답',sum(v=='W' for v in r.values()),flush=True)

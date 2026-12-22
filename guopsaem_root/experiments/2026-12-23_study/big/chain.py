"""python3 chain.py 이름 총초 '미리 쓴 단어' '판1;판2;…' (판 = 글자들 또는 all17)  먼저 1~2개짜리 판을 짧게, 그다음 사슬을 길목 풀이(solve2)로"""
import sys,itertools; from hub6 import *
name,tot,D,CH=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(),sys.argv[4].split(';')
C=Climb('./core','LIVE 60000',tt=8); C.vb=0; X12='착 억 쟁 험 긍 혜 객 첩 겅 대칭 벚 사'.split()
XX={c:(FW if c=='all17' else [nm(x) for x in c.split()]) for c in CH}
UU=lambda S: [w for w in FW if w not in S]+D
for k in (1,2): 
    for Y in itertools.combinations(X12,k): C.ask(U(Y,D),t=1)
C.say('준비',collections.Counter(C.done.values()))
for c in CH:
    lft=tot-(time.time()-C.T)
    if lft<2: break
    t0=time.time(); r=C.solve2(UU(XX[c]),min(lft,float(sys.argv[5])),t0=3); C.say(c,len(XX[c]),'개',r,'%.0fs'%(time.time()-t0),'상자',C.L.nb); C.save(name)
C.say('끝',len(C.LOG))

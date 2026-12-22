"""꾼둑 두 장(또는 D)을 미리 쓴 판에서 12개·17개까지. 부분집합을 크기순으로 짧게 → 어려운 짝이 든 것은 하나씩 더해 가며.
python3 lad17.py 이름 총초 'D' 초수"""
import sys,itertools; from hub6 import *
name,tot,D,ts=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(),float(sys.argv[4])
C=Climb('./core','LIVE 60000',tt=8); C.vb=0; UU=lambda S: [w for w in FW if w not in S]+D; N=lambda s:[nm(c) for c in s.split()]
E=N('착 억 쟁 험 긍 혜 객 첩'); H=N('겅 대칭 벚 사'); left=lambda: tot-(time.time()-C.T)
for k in (1,2):
    for Y in itertools.combinations(E+H,k): C.ask(UU(Y),t=1.5)
C.say('준비',collections.Counter(C.done.values()))
# 어려운 네 단어의 부분집합 h마다 쉬운 단어를 0,1,2,8개
hard=[h for k in range(1,5) for h in itertools.combinations(H,k)]
for h in hard:
    c=collections.Counter(); t0=time.time()
    for k in (0,1,2,7,8):
        for e in itertools.combinations(E,k):
            if left()<5: break
            r=C.ask(UU(list(e)+list(h)),t=ts if k else 30); c[(k,r)]+=1
    C.say(''.join(map(sh,h)),dict(c),'%.0fs'%(time.time()-t0),'상자',C.L.nb)
rest=[w for w in FW if w not in E+H]; C.say('나머지 다섯:',rest)
for k in (1,2,5):
    for e in itertools.combinations(rest,k):
        if left()<5: break
        r=C.solve2(UU(E+list(e)),min(left(),60)); C.say('8 +',e,r)
for S in (E+H,E+H[:2]+rest,E+H[2:]+rest,FW):
    if left()<5: break
    t0=time.time(); r=C.solve2(UU(S),min(left(),500)); C.say(len(S),'개',r,'%.0fs'%(time.time()-t0),'상자',C.L.nb)
C.save(name); C.say('끝',len(C.LOG),collections.Counter(C.done.values()))

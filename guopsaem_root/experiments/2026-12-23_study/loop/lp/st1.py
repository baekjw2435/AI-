"""1단계(문 한 번 쓴 뒤) 계단. 꾼=승·둑=패는 '가정'으로 상수 처리(…꾼·…몽 단어와 둑지꽝을 뺀다). python3 lp/st1.py 이름 총초 갈래"""
import sys,itertools; sys.path[:0]=['.']; from hub6 import *; import dumpq
name,tot,order=sys.argv[1],float(sys.argv[2]),sys.argv[3]; W=open('dict.txt').read().split()
D=[w for w in W if w[-1] in '몽꾼' and w[0]!='면']+['둑슨','둑지꽝']; C=Climb('./core','LIVE 100000',tt=8); C.vb=0; H=[nm(x) for x in '혜 벚 사 객 험 첩 억 긍 겅 쟁 대칭'.split()]; UU=lambda S: [w for w in FW if w not in S]+D; key=[]
for k in (1,2):
    for Y in itertools.combinations(H,k): C.ask(UU(list(Y)),t=1.0)
C.say('준비',collections.Counter(C.done.values()))
def step(u,y,per):
    lft=tot-(time.time()-C.T)
    if lft<5: return '?'
    t0=time.time(); r=C.solve2(u,min(lft,per),y=y); C.say(y,len([w for w in FW if w not in u]),'개',r,'%.0fs'%(time.time()-t0),'상자',C.L.nb)
    if r!='?': C.L.sett(5); r2=C.L.ask2(u,y); assert r2==r; key.append((C.L.id(),y,u,int(r=='W'))); dumpq.save(C.L,key,name)
    return r
for c in order.split(';'):
    S=[nm(x) for x in c.split()]; print(c,end=' '); step(UU(S),'면',600)
C.say('끝',collections.Counter(C.done.values()))

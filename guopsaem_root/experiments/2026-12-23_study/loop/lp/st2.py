"""2단계(꾼·둑 닫힘) 진짜 판 계단. python3 lp/st2.py 이름 총초 '미리 쓴 단어' 갈래(순서)"""
import sys,itertools; sys.path[:0]=['.']; from hub6 import *; import dumpq
name,tot,D,order=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(),sys.argv[4]
C=Climb('./core','LIVE 60000',tt=8); C.vb=0; E='억 쟁 험 긍 혜 객 착 첩'.split(); H=[nm(x) for x in '혜 벚 사 첩 긍 겅 대칭'.split()]; ez=[w for w in FW if w not in H]; UU=lambda S: [w for w in FW if w not in S]+D; key=[]
for k in (1,2,3):
    for Y in itertools.combinations(H,k): C.ask(UU(list(Y)),t=1.2 if k<3 else 0.8)
C.say('준비',collections.Counter(C.done.values()))
CH=[c.split() for c in order.split(';')]
def step(u,y,per):
    lft=tot-(time.time()-C.T)
    if lft<5: return '?'
    t0=time.time(); r=C.solve2(u,min(lft,per),y=y); C.say(y,len([w for w in FW if w not in u]),'개',r,'%.0fs'%(time.time()-t0),'상자',C.L.nb)
    if r!='?': C.L.sett(5); r2=C.L.ask2(u,y); assert r2==r; key.append((C.L.id(),y,u,int(r=='W'))); dumpq.save(C.L,key,name); C.say('  저장',len(key))
    return r
for c in CH:
    S=[nm(x) for x in c]; print(c,end=' '); step(UU(S),'면',1e9)
print('첫 단어 모두:',end=' '); step(list(D),'면',1e9)
C.say('끝',collections.Counter(C.done.values()))

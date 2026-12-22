"""python3 big.py 이름 총초 '미리 쓴 단어' '판1;판2' 판당초 : 큰 판을 길목 풀이로. 풀릴 때마다 그 판만의 증명서를 저장"""
import sys,itertools; from hub6 import *; import dumpq
name,tot,D,CH,per=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(),sys.argv[4].split(';'),float(sys.argv[5])
C=Climb('./core','LIVE 60000',tt=8); C.vb=0; UU=lambda S: [w for w in FW if w not in S]+D
E='착 억 쟁 험 긍 혜 객 첩'.split(); R=[w for w in FW if w[1:] in ('흉','벨벳','플란넬','후란넬','절정쟁')]
def P(c):
    o=[]
    for x in c.split(): o+= [nm(y) for y in E] if x=='E' else R if x=='R' else FW if x=='all' else [nm(x)]
    return o
key=[]; A=[nm(x) for x in E+'겅 대칭 벚 사'.split()]
for k in (1,2):
    for Y in itertools.combinations(A,k): C.ask(UU(Y),t=1.5)
C.say('준비',collections.Counter(C.done.values()))
for c in CH:
    lft=tot-(time.time()-C.T)
    if lft<5: break
    S=P(c); u=UU(S); t0=time.time(); r=C.solve2(u,min(lft,per)); C.say(c,len(S),'개',r,'%.0fs'%(time.time()-t0),'상자',C.L.nb)
    if r!='?':
        # 마지막 물음의 상자 번호를 다시 얻는다
        C.L.sett(5); r2=C.L.ask2(u,'면'); assert r2==r; key.append((C.L.id(),'면',u,int(r=='W'))); dumpq.save(C.L,key,name); C.say('  저장',len(key))
C.say('끝',collections.Counter(C.done.values()))

"""손 정리들을 무작위 쓴-단어 모음으로 풀이기와 비교"""
from sup import *
import random
random.seed(int(sys.argv[1])); N=int(sys.argv[2]); L.sett(2); W0=[w for w in F if w[0]!='면']; C=collections.Counter()
seven='긍 억 쟁 험 착 혜 객'.split(); CH=[w for w in F if w[0] in '청' and w[-1]=='면']; HY=['형성면']
def rU(keep,must,p):
    return list(dict.fromkeys(list(must)+[w for w in W0 if w not in keep and w not in must and random.random()<p]))
def ask(X,D,y='면'): return L.ask2(U(','.join(X),D),y)
bad=[]
gw={'억':'억지꾼','험':'험담꾼','객':'객꾼','긍':'긍휼','혜':'혜휼','착':'착즙'}
T0=time.time()
for i in range(N):
    if time.time()-T0>80: break
    p=random.choice([0.02,0.1,0.3,0.5,0.7,0.9]); k=random.randint(1,7); X=random.sample(seven,k); jg=random.choice(['쟁기꾼','쟁기질꾼']); cm=random.choice(CH)
    need={gw[x] for x in X if x in gw}|({jg} if set(X)&{'긍','혜','쟁'} else set())|({'형성면'} if set(X)&{'긍','혜'} else set())|({cm} if '착' in X else set())
    # (a) 죽은 꾼 정리
    D=rU(need,['꾼둑','꾼둑꾼둑'],p); r=ask(X,D); C['a',r]+=1
    if r=='W': bad.append(('a',X,D))
    # (b) 문 하나 + 착: {착,y}, 받침 = 문 단어들
    y=random.choice([x for x in seven if x!='착']); X=random.choice([[y],['착',y]]); need={gw.get(y,jg)}|({jg} if y in '긍혜쟁' else set())|({'형성면'} if y in '긍혜' else set())|{'둑슨','몽탄면'}|({'착즙',cm} if '착' in X else set())
    D=rU(need,[],p); r=ask(X,D); C['b',r]+=1
    if r=='W': bad.append(('b',X,D))
    # (c) 꾼·둑·슨 표: 임의 X, 임의 U
    X=random.sample(seven+['첩','겅','벚','대칭','사'],random.randint(0,3)); D=[w for w in rU(set(),[],p) if w not in ('꾼둑','꾼둑꾼둑','둑슨','둑지꽝','슨몽','꽝꽝','꽝쇄')]+[w for w in ('꾼둑','꾼둑꾼둑','둑슨','둑지꽝','슨몽','꽝꽝','꽝쇄') if random.random()<0.5]
    f=lambda w: w not in D
    a=[w for w in ('꾼둑','꾼둑꾼둑') if f(w)]; opp={'W':'L','L':'W','?':'?'}
    # 슨
    pr='L' if not f('슨몽') else opp[ask(X,D+['슨몽'],'몽')]; r=ask(X,D,'슨'); C['슨',pr+r]+=1; 
    if '?' not in pr+r and pr!=r: bad.append(('슨',X,D))
    if not f('둑슨') and not f('둑지꽝'):
        r=ask(X,D,'둑'); C['둑0',r]+=1; r2=ask(X,D,'꾼'); C['꾼(둑 죽음)',('W' if a else 'L')+r2]+=1
        if r!='L' or r2!=('W' if a else 'L'): bad.append(('둑0',X,D))
    if not a:
        r=ask(X,D,'꾼'); C['꾼 a=0',r]+=1
        if r!='L': bad.append(('꾼0',X,D))
    # 꽝 홀짝: 꽝꽝, 꽝쇄 둘 다 있고 쇄의 값이 꽝꽝과 무관하면 꽝 W
    if f('꽝꽝') and f('꽝쇄'):
        u=ask(X,D+['꽝쇄'],'쇄'); v=ask(X,D+['꽝쇄','꽝꽝'],'쇄'); r=ask(X,D,'꽝'); C['꽝',u+v+r]+=1
        if u==v and u!='?' and r=='L': bad.append(('꽝',X,D))
    # (d) 처음 판에서 둑슨·몽탄면·꾼둑이 살아 있고 면이 (문 지난 뒤) 차가우면 꾼 L, 둑 W, 슨 L
    X=random.sample(seven,random.randint(0,2)); D=rU({'둑슨','몽탄면','슨몽','꾼둑'},[],p); vv=ask(X,D+['꾼둑','둑슨','슨몽','몽탄면']); vv2=ask(X,D+['꾼둑꾼둑','둑슨','슨몽','몽탄면']) if '꾼둑꾼둑' not in D else 'L'
    if vv=='L' and vv2=='L':
        r=ask(X,D,'꾼'); C['문',r]+=1
        if r=='W': bad.append(('문',X,D))
for k,v in sorted(C.items(),key=str): print(k,v)
print('틀림',len(bad),[b[:2] for b in bad[:5]])

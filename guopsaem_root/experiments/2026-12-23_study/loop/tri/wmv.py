"""문맥 P의 2번 판(뻑뻑·뻑하면 쓰임)에서 빈틈 글자 s를 받은 쪽(B)의 이기는 수가 무엇인지: 무작위로 태운 자리 여럿에서 모든 수의 값을 물어 센다."""
import sys,random,collections; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); QS=sys.argv[3]; C=Climb('./core','LIVE 200000',tt=3); C.vb=0; W=open('dict.txt').read().split(); F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
LEAKW='곤푀 격앙 삽앙 뭉퉁 뭉퉁뭉퉁 퉁딴 급찐급빠 뻬빠 창끔 앙가슴 딴마슴 퓌리슴 푀퓌'.split()
KEEP={w for w in W if w[-1] in '꾼둑춤뻑끔슴듬벅몽'}|set(LEAKW)|set('춤가락 춤꾼 춤알못 낙타사슴 뻑뻑 뻑하면 못둑 둑지꽝 꽝꽝 꽝쇄 둑슨 슨몽'.split()); end=time.time()+T
st={x:collections.Counter() for x in QS}; n=collections.Counter()
while time.time()<end:
    tgt=random.choice([0,40,80,120,160]); u=[]; us=set(KEEP); y='면'
    while len(u)<tgt:
        o=out(y,us)
        if not o: break
        w=random.choice(o); u.append(w); us.add(w); y=w[-1]
    B=u+'꾼둑 둑슨 슨몽 몽둥이춤 춤가락 낙타사슴 슴뻑 뻑하면 뻑뻑'.split()
    for x in QS:
        n[x]+=1
        for w in out(x,set(B)):
            if time.time()>end: break
            r=C.ask(B+[w],w[-1],0.06); st[x][w,r]+=1
for x in QS:
    k={}
    for (w,r),c in st[x].items(): k.setdefault(w,{})[r]=c
    k=sorted(k.items(),key=lambda a:(-a[1].get('L',0)/(sum(a[1].values())),)); print(x,n[x],'자리 |',' '.join(f"{w}:이김{d.get('L',0)}/짐{d.get('W',0)}/?{d.get('?',0)}" for w,d in k[:14]))

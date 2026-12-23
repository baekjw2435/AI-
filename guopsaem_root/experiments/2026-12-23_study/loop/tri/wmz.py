"""2단계 Z1(꾼·둑 닫힘): 1번 판(꽝꽝 남음)에서 '학'을 받은 쪽의 이기는 수, 그리고 2번 판에서 학 앞 글자들의 이기는 수"""
import sys,random,collections; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); QS=sys.argv[3]; b=sys.argv[4]; tg=[int(x) for x in sys.argv[5].split(',')]; C=Climb('./coreL','LIVE 200000;LPW 3',tt=3); C.vb=0; W=open('dict.txt').read().split(); F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
BASE='꾼둑 꾼둑꾼둑 둑슨 슨몽 둑지꽝 꽝쇄'.split()+(['꽝꽝'] if b=='2' else []); KEEP=set(BASE)|{'꽝꽝'}|{w for w in W if w[-1] in '몽꽝꾼'}; end=time.time()+T
st={x:collections.Counter() for x in QS}; n=collections.Counter()
while time.time()<end:
    tgt=random.choice(tg); u=[]; us=set(KEEP); y='면'
    while len(u)<tgt:
        o=out(y,us)
        if not o: break
        o=[w for w in o if len(out(w[-1],us|{w}))>1] or o; w=random.choice(o); u.append(w); us.add(w); y=w[-1]
    B=u+BASE
    for x in QS:
        n[x]+=1
        for w in out(x,set(B)):
            if time.time()>end: break
            st[x][w,C.ask(B+[w],w[-1],0.08)]+=1
for x in QS:
    k={}
    for (w,r),c in st[x].items(): k.setdefault(w,{})[r]=c
    k=sorted(k.items(),key=lambda a:(-a[1].get('L',0)/(sum(a[1].values())),a[1].get('W',0))); print(b+'번 판',x,n[x],'자리 |',' '.join(f"{w}:이김{d.get('L',0)}/짐{d.get('W',0)}/?{d.get('?',0)}" for w,d in k[:16]))

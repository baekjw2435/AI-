"""선택권 글자 X(전용 고리 h와 다른 출구가 남음)를 받은 쪽이 지는 자리 사냥. 실제 규칙의 무작위 수순으로 쓰인 단어를 뽑고 1단계(꾼둑·둑슨·슨몽 쓰임)로 맞춘 뒤 X를 준다. 진짜 판."""
import sys,random,collections; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
seed,T=int(sys.argv[1]),float(sys.argv[2]); random.seed(seed); C=Climb('./core','LIVE 300000',tt=6); C.vb=0; W=open('dict.txt').read().split(); F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
GX=dict(뻑='뻑뻑',꽝='꽝꽝',벅='벅벅',딱='딱딱',쩍='쩍쩍',쭉='쭉쭉',꼿='꼿꼿',큼='큼큼',틴='틴틴',뿍='뿍뿍',쭝='쭝쭝',뀌='뀌뀌',캉='캉캉',꿩='꿩꿩',뱀='뱀뱀',톡='톡톡'); end=time.time()+T; st=collections.Counter(); bad={}
while time.time()<end:
    tgt=random.choice([80,120,160,200,260]); u=[]; us=set(['꾼둑','둑슨','슨몽']); y='면'
    while len(u)<tgt:
        o=out(y,us); 
        if not o: break
        o=[w for w in o if len(out(w[-1],us|{w}))>1 and w not in GX.values()] or o; w=random.choice(o); u.append(w); us.add(w); y=w[-1]
    for X,h in GX.items():
        if h in us: continue
        ot=[w for w in out(X,us) if w[-1]!=X and w[-1]!='꾼']
        en=[w for w in W if w[-1]==X and w!=h and w not in us]
        if not ot or not en: continue
        V=list(us); r=C.ask(V,X,0.2); st[X,r]+=1
        if r=='L' and (X not in bad or len(V)<len(bad[X])): bad[X]=V
        if time.time()>end: break
print({X:{r:st[X,r] for r in 'WL?' if st[X,r]} for X in GX})
import json; json.dump(bad,open(f'tri/leak2_{seed}.json','w'),ensure_ascii=False)

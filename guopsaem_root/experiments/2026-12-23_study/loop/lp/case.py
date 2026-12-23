"""고리 정리가 진짜 판의 교차점(문을 막 지난 뒤 B가 받는 선택권 자리)에서 바로 통하는가: 무작위 늦은 자리에서 뻑·꽝·벅의 조건 성립 비율. 진짜 상수만 쓴다."""
import sys,random,collections,time; sys.path[:0]=['lp','.','cross']; from pow import *
random.seed(int(sys.argv[1])); end=time.time()+float(sys.argv[2])
R1='꾼둑 둑슨 슨몽 몽둥이춤'.split()
CT={'뻑':(R1+'춤가락 낙타사슴 슴뻑'.split(),'뻑','뻑뻑'),'벅':(R1+'춤가락 낙타사슴 슴벅'.split(),'벅','벅벅'),'꽝Z1':(R1+'춤꾼 꾼둑꾼둑 둑지꽝'.split(),'꽝','꽝꽝'),'꽝Z2':(R1+'춤알못 못둑 둑지꽝'.split(),'꽝','꽝꽝')}
KEEP=set(sum([c[0]+[c[2]] for c in CT.values()],[]))|{'뻑하면','벅구춤','꽝쇄','못둑','둑지꽝'}|{w for w in W if w[-1] in '몽꾼꽝뻑벅'}
wi={w:i for i,w in enumerate(W)}; st=collections.defaultdict(lambda:[0,0]); 
while time.time()<end:
    tgt=random.choice([0,40,80,120,160,200,240]); u=[]; us=set(KEEP); y='면'
    while len(u)<tgt:
        o=[W[i] for i in OUT[ix[y]] if W[i] not in us]
        if not o: break
        o=[w for w in o if any(W[i] not in us and W[i]!=w for i in OUT[ix[w[-1]]])] or o
        w=random.choice(o); u.append(w); us.add(w); y=w[-1]
    for k,(use,s,h) in CT.items():
        no=set(u)|set(use); al=[w not in no for w in W]; yy=ix[s]; GS,val,R=strat(al,yy); z=st[tgt,k]; z[0]+=1; z[1]+=(yy in GS or val.get(yy)=='W')
for k in CT: print(k,' '.join(f'{t}수:{st[t,k][1]}/{st[t,k][0]}' for t in (0,40,80,120,160,200,240) if st[t,k][0]))

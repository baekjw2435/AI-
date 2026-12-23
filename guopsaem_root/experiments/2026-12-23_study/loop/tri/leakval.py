"""뻑 선택권을 쓴 뒤 두 판에서, 빈틈에 걸린 글자들의 실제 값(진짜 판, 무작위 늦은 자리). 1번 판: 뻑뻑 남음, 2번 판: 뻑뻑 쓰임."""
import sys,random,collections; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); C=Climb('./core','LIVE 200000',tt=3); C.vb=0; W=open('dict.txt').read().split(); F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
LEAKW='곤푀 격앙 삽앙 뭉퉁 뭉퉁뭉퉁 퉁딴 급찐급빠 뻬빠 창끔 앙가슴 딴마슴 퓌리슴 푀퓌 창궐 궐향 궐획 획획'.split()
KEEP={w for w in W if w[-1] in '꾼둑춤뻑끔슴듬벅'}|set(LEAKW)|set('춤가락 춤꾼 춤알못 낙타사슴 뻑뻑 뻑하면 못둑 둑지꽝 꽝꽝 꽝쇄 둑슨 슨몽'.split()); end=time.time()+T; st=collections.Counter()
Q=[(2,x) for x in '앙딴빠곤창']+[(1,x) for x in '격삽뭉급뻬창획끔쩍찍']+[(2,'획')]
while time.time()<end:
    tgt=random.choice([80,120,160,200]); u=[]; us=set(KEEP); y='면'
    while len(u)<tgt:
        o=out(y,us)
        if not o: break
        o=[w for w in o if len(out(w[-1],us|{w}))>1] or o; w=random.choice(o); u.append(w); us.add(w); y=w[-1]
    B=u+['꾼둑','둑슨','슨몽','몽둥이춤','춤가락','낙타사슴','슴뻑','뻑하면']
    for b,x in Q:
        if time.time()>end: break
        st[b,x,C.ask(B+(['뻑뻑'] if b==2 else []),x,0.15)]+=1
for b,x in Q: print(f'{b}번 판 {x}:',{r:st[b,x,r] for r in 'WL?' if st[b,x,r]},end='  ')
print()
def show(s):
    o=[w for w in W if w[0] in (s,du(s))]; i=[w for w in W if w[-1]==s and w[0]!=s]; print(s,'나감',o[:30],'들어옴',len(i),i[:10])
for s in '획격삽곤뭉급': show(s)

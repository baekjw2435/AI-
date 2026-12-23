"""선택권 자리의 반례 사냥(진짜 판, 몽 진입 포함). kind: 뻑(뻑뻑·뻑하면 남음, 1단계) / 꽝(꽝꽝·꽝쇄 남음, 둑 닫힘, 꾼둑' 사용 여부 섞음) / 몽(문을 막 지난 B)
쓰인 단어는 실제 규칙의 무작위 수순에서 뽑고, 길에 필요한 단어는 아껴 둔다."""
import sys,random,collections; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
kind,seed,T=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); random.seed(seed); C=Climb('./core','LIVE 300000',tt=6); C.vb=0; W=open('dict.txt').read().split(); F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
KEEP=set('몽둥이춤 몽탄면 춤가락 춤꾼 춤알못 낙타사슴 슴벅 슴벅슴벅 슴뻑 슴뻑슴뻑 벅구춤 벅벅 뻑뻑 뻑하면 못둑 둑지꽝 꾼둑꾼둑 꽝꽝 꽝쇄 꾼둑 둑슨 슨몽 몽꾼'.split())
end=time.time()+T; st=collections.Counter(); bad=[]
while time.time()<end:
    tgt=random.choice([10,20,35,50,70,90,120,150]); u=[]; us=set(KEEP); y='면'
    while len(u)<tgt:
        o=[w for w in out(y,us) if len(out(w[-1],us|{w}))>1] or out(y,us)
        if not o: break
        w=random.choice(o); u.append(w); us.add(w); y=w[-1]
    if len(u)<tgt*0.6: continue
    G=['꾼둑','둑슨','슨몽']
    if kind=='몽': V=u+G; z='몽'
    if kind=='뻑': V=u+G+['몽둥이춤','춤가락','낙타사슴',random.choice(['슴뻑','슴뻑슴뻑'])]; z='뻑'
    if kind=='꽝': V=u+G+random.choice([['몽둥이춤','춤꾼','꾼둑꾼둑'],['몽둥이춤','춤알못','못둑']])+['둑지꽝']; z='꽝'
    r=C.ask(V,z,0.5); st[min(len(u)//30*30,150),r]+=1
    if r=='L': bad.append((len(V),' '.join(V)))
print(kind,{r:sum(v for k,v in st.items() if k[1]==r) for r in 'WL?'},dict(sorted(st.items())))
for b in sorted(bad)[:2]: print('  반례',b)

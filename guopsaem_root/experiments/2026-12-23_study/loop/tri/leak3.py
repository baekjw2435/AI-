"""길 전체의 반례 사냥(진짜 판): 문을 막 지난 B의 몽에서 '몽둥이춤'이 정말 이기는가. 몽둥이춤 뒤 춤을 받은 A의 값이 L이어야 한다. 늦은 자리 위주로 많이."""
import sys,random,collections; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
seed,T,mode=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; random.seed(seed); C=Climb('./core','LIVE 300000',tt=6); C.vb=0; W=open('dict.txt').read().split(); F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
# 0단계에서 이미 쓰였을 수 없는 단어(…꾼, …둑, 길 단어)는 아껴 둔다
KEEP={w for w in W if w[-1] in '꾼둑춤'}|set('춤가락 춤꾼 춤알못 낙타사슴 슴벅 슴벅슴벅 슴뻑 슴뻑슴뻑 벅구춤 벅벅 뻑뻑 뻑하면 못둑 둑지꽝 꽝꽝 꽝쇄 둑슨 슨몽 몽생미셸 셸락 몽탄면'.split()); end=time.time()+T; st=collections.Counter(); bad=[]
while time.time()<end:
    tgt=random.choice([60,100,140,180,220]); u=[]; us=set(KEEP); y='면'
    while len(u)<tgt:
        o=out(y,us)
        if not o: break
        o=[w for w in o if len(out(w[-1],us|{w}))>1] or o; w=random.choice(o); u.append(w); us.add(w); y=w[-1]
    B=u+['꾼둑','둑슨','슨몽']
    Q={'춤':(B+['몽둥이춤'],'춤','L'),'셸':(B+['몽생미셸'],'셸','L'),'뻑':(B+['몽둥이춤','춤가락','낙타사슴','슴뻑'],'뻑','W'),'꽝1':(B+['몽둥이춤','춤꾼','꾼둑꾼둑','둑지꽝'],'꽝','W'),'꽝2':(B+['몽둥이춤','춤알못','못둑','둑지꽝'],'꽝','W')}
    for k,(V,z,want) in Q.items():
        r=C.ask(V,z,0.3); ok='?' if r=='?' else ('맞음' if r==want else '틀림'); st[k,ok]+=1
        if ok=='틀림': bad.append((k,len(V),' '.join(V)))
print({k:{o:st[k,o] for o in ('맞음','틀림','?') if st[k,o]} for k in ('춤','셸','뻑','꽝1','꽝2')}); 
for b in sorted(bad,key=lambda b:b[1])[:3]: print('반례',b)

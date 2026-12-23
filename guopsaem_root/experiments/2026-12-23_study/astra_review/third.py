"""몽 진입을 모두 뺀 판(D판)에서: 몽중설몽과 셸 짝(몽생미셸·셸락)이 이미 쓰인 '몽' 자리에서 받은 쪽에게 D판으로 이기는 몽 단어가 있는가.
진행은 실제 규칙의 무작위 수순이고, 몽에 k번(k>=3) 들어온 자리만 센다. 어느 쪽 전략도 따르지 않은 표본이다."""
import sys,random,collections; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
random.seed(int(sys.argv[1])); C=Climb('./core','LIVE 300000',tt=5); C.vb=0; W=open('dict.txt').read().split()
F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
E=[w for w in W if w[-1]=='몽']; end=time.time()+45; st=collections.Counter(); ex=[]
while time.time()<end:
    y='면'; u=[]; us=set(); n=0; stall=random.random()
    while len(u)<500:
        o=out(y,us)
        if not o: break
        if y=='몽' and '몽생미셸' not in us and n>=1: w='몽생미셸'
        elif y=='몽' and '몽중설몽' not in us and n>=2: w='몽중설몽'
        else:
            c=[w for w in o if w!='몽중설몽'] or o; a=[w for w in c if w[-1]=='몽']; b=[w for w in c if any(x[-1]=='몽' for x in out(w[-1],us))]; s=[w for w in c if len(out(w[-1],us|{w}))>1] or c
            w=random.choice(a if a and random.random()<.7 else b if b and random.random()<.5 else s)
        u.append(w); us.add(w); y=w[-1]
        if y=='몽' and w!='몽중설몽':
            n+=1
            if n>=3 and {'몽중설몽','셸락'}<=us:
                r=C.ask(list(us|set(E)),'몽',0.3); st[min(n,9),r]+=1
                if r=='L': ex.append((n,len(u),' '.join(u)))
print({r:sum(v for k,v in st.items() if k[1]==r) for r in 'WL?'},dict(sorted(st.items())))
for e in sorted(ex)[:2]: print('답 없는 자리',e)

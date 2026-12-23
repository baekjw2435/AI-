# 실제 2,276단어: 몽으로 들어오는 단어를 두 개까지만 남긴 자리에서 '들어오는 단어를 모두 뺀 판'과 값이 같은가(고리·셸 짝이 온전할 때)
import sys,random,collections; sys.path.insert(0,'.'); from hub6 import *
random.seed(int(sys.argv[1])); C=Climb('./core','LIVE 300000',tt=5); C.vb=0; W=open('dict.txt').read().split()
sys.path.insert(0,'cross'); from rf import du
F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
E=[w for w in W if w[-1]=='몽' and w!='몽중설몽']; end=time.time()+46; st=collections.Counter(); ex=[]
while time.time()<end:
    k=random.choice([1,2,2]); keep=random.sample(E,k); base=[w for w in E if w not in keep]; y='면'; u=[]; us=set(base); tgt=random.choice([40,80,120,200])
    while True:
        o=[w for w in out(y,us) if w[-1]!='몽']
        if not o: break
        o=[w for w in o if len(out(w[-1],us|{w}))>1] or o; w=random.choice(o); u.append(w); us.add(w); y=w[-1]
        if len(u)>=tgt and random.random()<.15:
            U=base+u; a=C.ask(U,y,0.25); 
            if a=='?': st['?']+=1; continue
            b=C.ask(U+keep,y,0.25)
            if b=='?': st['?']+=1; continue
            st['같음' if a==b else '다름']+=1; st[a]+=1
            if a!=b: ex.append((y,keep,a,b,u))
print(dict(st)); print(ex[:2])

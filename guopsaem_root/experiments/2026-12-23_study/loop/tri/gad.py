"""1단계(꾼=승, 둑=패)에서 선택권 글자: 전용 고리가 꼭 하나이고, 지는 수(꾼 등 승 상수로 가는 수)를 빼면 다른 출구가 하나뿐인 글자."""
import sys; sys.path.insert(0,'cross'); from rf import *
W=open('dict.txt').read().split(); st=[w for w in W if w[-1]!='꾼' and w not in ('꾼둑','둑슨','슨몽','둑지꽝')]
# 정적 상수(첫 사용만): 둑=패에서 출발해 '둑으로 가는 단어가 있으면 승, 모든 출구가 승이면 패'
Sy={w[-1] for w in W}|{'면'}; ex={s:[w for w in st if w[0]==s or w[0]==du(s)] for s in Sy}; val={'둑':'L','꾼':'W'}
for _ in range(30):
    for s in Sy:
        if s in val: continue
        if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'
        elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'
print('승 상수',''.join(sorted(s for s in val if val[s]=='W'))); print('패 상수',''.join(sorted(s for s in val if val[s]=='L')))
G=[]
for s in sorted(Sy):
    if s in val: continue
    lo=[w for w in ex[s] if w[-1]==s]; ot=[w for w in ex[s] if w[-1]!=s and val.get(w[-1])!='W']; z={w[-1] for w in ot}
    if len(lo)==1 and lo[0][0]==s and not any(du(x)==s for x in Sy if x!=s) and len(z)==1:
        en=[w for w in st if w[-1]==s and w!=lo[0]]; G.append((len(en),s,lo[0],ot,en))
for n,s,l,ot,en in sorted(G): print(s,l,'| 다른 출구',' '.join(ot),'| 들어오는',n,' '.join(en[:14]))
print(len(G))

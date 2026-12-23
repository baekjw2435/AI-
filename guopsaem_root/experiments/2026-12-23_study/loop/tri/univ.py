"""문맥 Z1(꾼·둑 닫힘)·Z2에서 빈틈 글자들의 실제 값: 1번 판(꽝꽝 남음)에서 {또 푼 멩 학 꿍}이 언제나 승인지, 2번 판에서 그 위 글자들이 언제나 승인지. 진짜 판, 무작위 자리."""
import sys,random,collections; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); ctx=sys.argv[3]; C=Climb('./core','LIVE 200000',tt=3); C.vb=0; W=open('dict.txt').read().split(); F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
BASE=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄']+(['꾼둑꾼둑'] if ctx=='Z1' else []); KEEP=set(BASE)|{'꽝꽝','꾼둑꾼둑'}|{w for w in W if w[-1] in '몽꽝'}
Q=[(1,x) for x in '또푼멩학꿍']+[(2,x) for x in ('견겸균낙렌륜맹십윤죽척혀형혜혹흉빠현' if ctx=='Z1' else '곤꽁딴젤럼슥척푼겐')]
st=collections.Counter(); end=time.time()+T
def legal(tgt):
    u=[]; us=set(KEEP); y='면'
    while len(u)<tgt:
        o=out(y,us)
        if not o: break
        o=[w for w in o if len(out(w[-1],us|{w}))>1] or o; w=random.choice(o); u.append(w); us.add(w); y=w[-1]
    return u
while time.time()<end:
    u=legal(random.choice([40,80,120,160,200]))
    for b,x in Q:
        if time.time()>end: break
        if not out(x,set(u)|KEEP): continue
        st[b,x,C.ask(BASE+u+(['꽝꽝'] if b==2 else []),x,0.12)]+=1
print(ctx,' '.join(f'{b}{x}:'+'/'.join(f'{r}{st[b,x,r]}' for r in 'WL?' if st[b,x,r]) for b,x in Q))

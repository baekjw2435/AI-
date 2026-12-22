# Theorem 3 vs raw exhaustive search: random dictionaries satisfying the hypotheses (real words + invented words), then controls violating exactly one
import random,sys; from rawpy import raw; from thm3 import *; from collections import Counter,defaultdict
seed=int(sys.argv[1]); random.seed(seed)
F=load('full'); CORE='면름균객탁춤첩꾼둑슨꽝쇄겅몽락낙늠형급현벽죽뚱틀'
real=[w for w in F if w[0] in CORE and w[-1] in CORE]
G=['꾼둑','꾼둑꾼둑','둑슨','둑지꽝','슨몽','꽝꽝','몽탄면']
def gen():
    W=set(G)|{'면사포구름','늠름'}
    if random.random()<.85: W|={'늠균','균핵균'}|({'균탁','탁주꾼'} if random.random()<.8 else set())
    if random.random()<.75: W|={'면회객','객꾼','객객','몽둥이춤','춤가락','락면'}|({'탁객'} if random.random()<.6 else set())
    if random.random()<.6: W|={'면겅','겅겅','쇄겅','꽝쇄'}
    if random.random()<.4: W|={'면역첩','첩첩'}
    n=random.randint(4,10)
    for _ in range(200):
        if n<=0: break
        S=sorted({w[-1] for w in W}|{'락','급'})
        if random.random()<.5: w=random.choice([w for w in real if any(w[0] in(s,conv(s)) for s in S)])
        else: w=random.choice([s for s in S if s not in '면'])+random.choice('가나다라마')+random.choice(S+['형','현','면'])
        if w in W: continue
        if not viol(W|{w}): W.add(w); n-=1
    return sorted(W)
A=[];K=[]
while len(A)<int(sys.argv[2]):
    W=gen()
    if viol(W) or len(W)>36: continue
    A.append(('면',W)); K.append('ok')
    # controls: remove one required word or add one forbidden word
    for _ in range(2):
        if random.random()<.5: w=random.choice([x for x in W if x in('늠름','균핵균','겅겅','객객','첩첩','꽝꽝','몽탄면','객꾼','탁주꾼','둑슨','춤가락','몽둥이춤')]); V=[x for x in W if x!=w]; tag='-'+w
        else:
            a=random.choice([x for x in '면균객름춤탁칭쇄' if x=='칭' or any(u[-1]==x for u in W)]); w=(a if a!='름' else '늠')+random.choice('바사아')+random.choice(['겅','꽝','척','뚱','틀','몽','춤','름','균']); V=sorted(set(W)|{w}|({'면아칭','칭칭'} if a=='칭' else set())); tag='+'+a+'..'+w[-1]
        if viol(V): A.append(('면',V)); K.append(tag)
R=raw(A,cap=1500000,to=58)
print('hypotheses hold:',Counter(r for r,k in zip(R,K) if k=='ok'),'sizes',min(len(a[1]) for a,k in zip(A,K) if k=='ok'),'-',max(len(a[1]) for a,k in zip(A,K) if k=='ok'))
c=Counter(r for r,k in zip(R,K) if k!='ok'); print('controls:',c)
d=defaultdict(Counter)
for r,k in zip(R,K):
    if k!='ok': d[k][r]+=1
print('controls that flip to W:',{k:(v['W'],sum(v.values())) for k,v in sorted(d.items()) if v['W']})
bad=[a for a,r,k in zip(A,R,K) if k=='ok' and r=='W']; print('COUNTEREXAMPLES',bad[:2])
ex=min((a[1] for a,r,k in zip(A,R,K) if k!='ok' and r=='W'),key=len,default=None); print('small control with 면=W:',ex, viol(ex) if ex else '')

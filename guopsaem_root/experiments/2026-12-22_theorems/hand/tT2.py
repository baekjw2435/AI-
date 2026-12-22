# T2: 꾼 gadget exact reduction vs raw search; control: a second door to 꽝
import random,sys; from rawpy import raw; from lists import conv; from collections import Counter
random.seed(3)
GW=['꾼둑','꾼둑꾼둑','둑슨','둑지꽝','슨몽','꽝꽝','꽝쇄']
def gen(ctrl):
    S=['몽','쇄']+random.sample('락낙름늠면급탁형',random.randint(2,4)); m=random.randint(6,12); W=set()
    while len(W)<m:
        a=random.choice(S+['몽']); b=random.choice(S+['꾼','꾼']+(['둑','슨'] if random.random()<.3 else [])+(['꽝','꽝'] if ctrl else [])); W.add(a+random.choice('가나다라마바사아자차')+b)
    ex={'꽝'+random.choice('가나다')+random.choice(S+['꾼']) for _ in range(random.randint(0,2))}   # 꽝 may have other exits
    return sorted(W|ex|set(GW))
for ctrl in (0,1):
    A=[];B=[]
    for _ in range(6000):
        L=gen(ctrl)
        if ctrl and not any(w[-1]=='꽝' and w not in GW for w in L): continue
        A.append(('꾼',L)); B.append(('몽',[w for w in L if w not in GW[:5] and w[-1]!='꾼'] or ['가나']))
    a=raw(A);b=raw(B); print('control: extra door to 꽝' if ctrl else 'T2',len(A),'cases; (꾼 fresh, 몽 in R):',dict(Counter(zip(a,b))),flush=True)

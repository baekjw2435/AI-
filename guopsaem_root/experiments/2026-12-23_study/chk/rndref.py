# random tests of the hand theorems with the referee solver (not box14)
from rq import *; import sys
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); secs=float(sys.argv[3]); W0=[w for w in D if w[0]!='면']
seven='긍 억 쟁 험 착 혜 객'.split(); gw={'억':'억지꾼','험':'험담꾼','객':'객꾼','긍':'긍휼','혜':'혜휼','착':'착즙'}; CH=[w for w in D if w[0]=='청' and w[-1]=='면']
def rU(keep,must,p): return list(dict.fromkeys(list(must)+[w for w in W0 if w not in keep and w not in must and rng.random()<p]))
qs=[];chk=[]
ALL=['겅','긍','대칭','벚','억','쟁','착','혜','사','첩','험','객']
def q(s,X,U): qs.append((s,[x for x in X],U)); return len(qs)-1
for i in range(N):
    p=rng.choice([0,.02,.1,.3,.5,.7,.9]); jg=rng.choice(['쟁기꾼','쟁기질꾼']); cm=rng.choice(CH)
    X=rng.sample(seven,rng.randint(1,7)); need={gw[x] for x in X if x in gw}|({jg} if set(X)&set('긍혜쟁') else set())|({'형성면'} if set(X)&set('긍혜') else set())|({cm} if '착' in X else set())
    chk.append(('T16','L',[q('면',X,rU(need,['꾼둑','꾼둑꾼둑'],p))]))
    # adversarial: use ALL other words
    y=rng.choice([x for x in seven if x!='착']); X=rng.choice([[y],['착',y]]); need={gw.get(y,jg)}|({jg} if y in '긍혜쟁' else set())|({'형성면'} if y in '긍혜' else set())|{'둑슨','몽탄면'}|({'착즙',cm} if '착' in X else set())
    chk.append(('T14','L',[q('면',X,rU(need,[],p))]))
    X=rng.sample(ALL,rng.randint(0,3)); sp=('꾼둑','꾼둑꾼둑','둑슨','둑지꽝','슨몽','꽝꽝','꽝쇄','몽탄면'); d=[w for w in rU(set(),[],p) if w not in sp]+[w for w in sp if rng.random()<.45]
    f=lambda w:w not in d; a=[w for w in sp[:2] if f(w)]
    chk.append(('T15 슨',None if f('슨몽') else 'L',[q('슨',X,d)]+([q('몽',X,d+['슨몽'])] if f('슨몽') else [])))
    chk.append(('T15 꾼',None if a else 'L',[q('꾼',X,d)]+([q('둑',X,d+a[:1])] if a else [])))
    if not f('둑슨') and f('둑지꽝'): chk.append(('T15 둑=~꽝',None,[q('둑',X,d),q('꽝',X,d+['둑지꽝'])]))
    if f('꽝꽝') and f('꽝쇄'): chk.append(('T15 꽝','par',[q('꽝',X,d),q('쇄',X,d+['꽝쇄']),q('쇄',X,d+['꽝쇄','꽝꽝'])]))
    X=rng.sample(seven+['첩'],rng.randint(0,2)); d=rU({'둑슨','몽탄면'},[],p); a=[w for w in sp[:2] if w not in d]
    chk.append(('P0 gate','gate',[q('꾼',X,d)]+[q('면',X,list(dict.fromkeys(d+[w,'둑슨','슨몽','몽탄면']))) for w in a]))
o=[x[0] for x in ref(qs,secs,22)]; C=collections.Counter(); bad=[]
for t,m,ids in chk:
    r=[o[i] for i in ids]
    if m=='par': ok='?' if '?' in r else ('n/a' if r[1]!=r[2] else r[0]=='W')
    elif m=='gate': ok='?' if '?' in r else ('n/a' if 'W' in r[1:] else r[0]=='L')
    elif m: ok='?' if r[0]=='?' else r[0]==m
    else: ok='?' if '?' in r else r[0]!=r[1]
    C[t,str(ok),r[0] if t[:3]=='T15' else '']+=1
    if ok is False: bad.append((t,[qs[i] for i in ids],r))
for k,v in sorted(C.items()): print(k,v)
print('BAD',len(bad),str(bad[:1])[:600]); print('ERR',collections.Counter(o))

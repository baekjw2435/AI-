import sys; sys.path.insert(0,'cross'); from rf import *
W=open('dict.txt').read().split(); st=[w for w in W if w not in ('꾼둑','둑슨','슨몽')]
Sy={w[-1] for w in W}|{'면'}; ex={s:[w for w in st if w[0]==s or w[0]==du(s)] for s in Sy}
val={'둑':'L','꾼':'W'}; why={'둑':'상수','꾼':'상수'}; order=['둑','꾼']; G={}
def ents(s,l): return [w for w in st if w[-1]==s and w!=l]
while True:
    n=len(val)
    for s in sorted(Sy):
        if s in val: continue
        g=[w for w in ex[s] if val.get(w[-1])=='L']
        if g: val[s]='W'; why[s]=g[0]; order.append(s); continue
        if all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; why[s]='모두 승 글자로: '+' '.join(ex[s]); order.append(s); continue
    if len(val)>n: continue
    # 새 선택권 글자 하나씩(들어오는 단어 적은 것부터)
    c=[]
    for s in sorted(Sy):
        if s in val: continue
        lo=[w for w in ex[s] if w[-1]==s]; ot=[w for w in ex[s] if w[-1]!=s and val.get(w[-1])!='W']
        if len(lo)==1 and lo[0][0]==s and len({w[-1] for w in ot})<=1: c.append((len(ents(s,lo[0])),s,lo[0],ot))
    if not c: break
    e,s,l,ot=min(c); val[s]='W'; G[s]=(l,ot,e); why[s]=f'선택권 {l} / {" ".join(ot)} (진입 {e})'; order.append(s)
print('값이 정해진 글자',len(val),'/',len(Sy),'패',sum(v=='L' for v in val.values()))
print('패 글자:'); [print('  ',s,why[s][:200]) for s in order if val[s]=='L']
print('선택권으로 쓴 글자:',[(s,G[s][2]) for s in G])
for h in '몽락름면': print(h,'에서 줄 수 있는 패 글자:',[w for w in ex[h] if val.get(w[-1])=='L'],'| 값',val.get(h),why.get(h,'')[:80])
print('몽 단어 가운데 미정:',[w for w in ex['몽'] if w[-1] not in val])

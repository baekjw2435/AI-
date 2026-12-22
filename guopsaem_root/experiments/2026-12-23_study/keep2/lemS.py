from facts2 import *
print('exits of 꾼:',play('꾼')); print('exits 급수..',[w for w in F if w[0]=='급'])
for s in '밑 삭 락 욱 늬 혀 창 빠'.split(): print(s,play(s))
# closure at S: 름 and 면 are lost for the receiver; certainly free: all X면 except 쩍하면, 창름, 빠름
free={w for w in F if w[-1]=='면' and w!='쩍하면'}|{'창름'}|{w for w in F if w[0]=='빠' and w[-1]=='름'}
print('빠..름',[w for w in F if w[0]=='빠' and w[-1]=='름'])
val={'면':'L','름':'L'}; dead=set()
gone={w for w in F if w[0] in '면늠'}|{'쩍하면','잎덧거름'}
def closure(free):
    val={'면':'L','름':'L'}; why={}
    ch=True
    while ch:
        ch=False
        for s in SY:
            if s in val: continue
            ex=[w for w in play(s) if w not in gone]
            win=[w for w in ex if w in free and val.get(w[-1])=='L']
            if win: val[s]='W'; why[s]=win[:2]; ch=True
            elif all(val.get(w[-1])=='W' for w in ex): val[s]='L'; why[s]=[(w,) for w in ex]; ch=True
    return val,why
val,why=closure(free)
for s in '밑 삭 락 욱 늬 혀 창 빠 쩍 잎'.split(): print(s,val.get(s),why.get(s), [(w,val.get(w[-1])) for w in play(s) if val.get(w[-1])!='W'])
# reachability of 쩍 in reduced game (delete words into W syllables and words known...)
R={'잎'}; q=['잎']
for s in q:
    if val.get(s) in('W','L') and s!='잎': continue
    for w in play(s):
        if w in gone or val.get(w[-1])=='W': continue
        if w[-1] not in R: R.add(w[-1]); q.append(w[-1])
print('reach from 잎',R)

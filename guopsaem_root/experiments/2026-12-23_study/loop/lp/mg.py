import sys; sys.path[:0]=['lp','cross']; from eo import *
print('몽으로 오는 단어',[w for w in W if w[-1]=='몽']); print('몽에서 나가는 단어',[w for w in W if w[0]=='몽'])
def cons(used,base):
    al=[w for w in W if w not in used]; ex={s:[w for w in al if s in acc[w]] for s in Sy}; val=dict(base); ch=True
    while ch:
        ch=False
        for s in Sy:
            if s in val: continue
            if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'; ch=True
            elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; ch=True
    return val,ex
M={w for w in W if w[-1]=='몽'}
for nm,used,base in (('0단계',M,{}),('1단계',M|{'꾼둑','둑슨'},{'꾼':'W','둑':'L'}),('1단계(꾼=승만)',M|{'꾼둑','둑슨'},{'꾼':'W'})):
    v,ex=cons(used,base); print('==',nm,'면',v.get('면'),'몽',v.get('몽'))
    for x in dict.fromkeys(w[-1] for w in W if w[0]=='몽' and w[-1]!='몽'):
        T=collections.defaultdict(list); [T[w[-1]].append(w) for w in ex[x] if v.get(w[-1])!='W']; n=sum(len(q) for q in T.values()); ent=[w for w in W if w[-1]==x and w[0]!='몽']
        print('  ',x,v.get(x,'?'),'몽에서',[w for w in W if w[0]=='몽' and w[-1]==x],'| 다른 데서 들어옴',len(ent),ent[:6],'| 살아 있는 출구',n,{t:(q if len(q)<4 else len(q)) for t,q in T.items()} if len(T)<=4 else str(len(T))+'갈래')

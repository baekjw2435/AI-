import json,collections,random
rnd=random.Random(3)
def loo(X,Y):
    c=collections.defaultdict(collections.Counter); [c[x].update([y]) for x,y in zip(X,Y)]; n=h=0; m=collections.Counter(Y).most_common(1)[0][1]/len(Y)
    b=n0=0; top=collections.Counter(Y).most_common(1)[0][0]
    for x,y in zip(X,Y):
        k=dict(c[x]); k[y]-=1; t=sum(k.values())
        if not t: continue
        n+=1; W,L=k.get('W',0),k.get('L',0); g='W' if W>L else 'L' if L>W else top; h+=g==y; b+=y==top
    return n,h/max(n,1),b/max(n,1)
for s in '색칭활':
    R=json.load(open(f'f{s}_1.json')); K=json.load(open(f'k{s}.json')); key=[w for w,v in K['ans'].items() if v!=K['base']]; Y=[r for *_,r in R]; n,a,b=loo([tuple(k) for _,k,_ in R],Y); print(s,'자리',len(R),'자기를 빼고 맞히기:',n,f'곳에서 핵심 단어로 {a:.3f} / 늘 많은 쪽으로 찍으면 {b:.3f}')
    allw=sorted({w for U,_,_ in R for w in U}-set(key)); z=[]
    cnt=collections.Counter(w for U,_,_ in R for w in U); want=sorted((cnt[w] for w in key),reverse=True)
    for _ in range(5):
        o=[]; pool=allw[:]
        for c in want: w=min(rnd.sample(pool,min(25,len(pool))),key=lambda w:abs(cnt[w]-c)); pool.remove(w); o.append(w)
        n,a,b=loo([tuple(w in set(U) for w in o) for U,_,_ in R],Y); z.append((n,round(a,3),round(b,3)))
    print('   비슷하게 자주 쓰인 딴 단어로 하면',z)
# 핵심 단어가 안 쓰였는데 답이 바뀐 자리에서 자주 쓰인 단어
    bad=[U for U,k,r in R if not any(k) and r!=K['base']]; print('   핵심 단어 없이 뒤집힌 자리',len(bad),collections.Counter(w for U in bad for w in set(U)).most_common(8))

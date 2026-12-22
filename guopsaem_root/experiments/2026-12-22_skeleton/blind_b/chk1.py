from g import *
Sall=set(End)|set(B)|{'면'}
C={s:frozenset(moves(s)) for s in Sall}
cl=collections.defaultdict(list)
for s in Sall: cl[C[s]].append(s)
print('classes with >1 syllable',[v for k,v in cl.items() if len(v)>1 and k])
# exact antiparallel pairs / parallel loops
cnt=collections.Counter((w[0],w[-1]) for w in W)
print('exact antiparallel',[(a,b,cnt[a,b],cnt[b,a]) for (a,b) in cnt if a<b and (b,a) in cnt])
print('loops',sum(1 for (a,b) in cnt if a==b),'max mult',max(v for (a,b),v in cnt.items() if a==b))
cc=collections.Counter()
for w in W: cc[(C[w[0]],C[w[-1]])]+=1
print('class antiparallel',[(cl[x],cl[y]) for (x,y) in cc if (y,x) in cc and x!=y])
# asymmetric pairs a: playable from s, b playable from end(a) and end(b) = something playing a
asy=[]
for a in W:
    for b in moves(a[-1]):
        if b!=a and a in C[b[-1]] : asy.append((a,b))
print('asymmetric 2-cycles',len(asy)); print(collections.Counter((a[0],a[-1],b[0],b[-1]) for a,b in asy).most_common(60))
print('conv-active syllables', {s:conv(s) for s in Sall if conv(s)!=s})

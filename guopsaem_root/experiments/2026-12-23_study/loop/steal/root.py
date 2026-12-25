import lzma
G=[l.split() for l in open('lp/n_2h.grp')]; S=open('lp/n_2h.syl').read().split()
f=next(iter(lzma.open('lp/n_2h.cert.xz','rt'))); a,b=f.split('|'); a=a.split(); print(S[int(a[1])],a[2],'조건',a[3]); 
for t in a[4:]:
    g,lo,hi=map(int,t.split(',')); print(f"{G[g][0]}x{len(G[g])}[{lo},{hi}]",end=' ')
print('\n자식',[ (G[int(x.split(',')[0])][0],x.split(',')[1]) for x in b.split()][:80])
q=open('lp/n_2h.q').read().split(); print(len(q),q[:6]); U=set(q[2:]); print('쓴 단어 가운데',[w for w in U if w[0] in '팡꽝둑몽슨' or w[-1] in '팡꽝둑몽'][:60])

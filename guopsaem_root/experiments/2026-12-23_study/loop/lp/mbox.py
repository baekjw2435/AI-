import sys,lzma,collections; sys.path[:0]=['.','lp']; from naive import W as WW,acc
n=sys.argv[1]; g=[l.split() for l in open(f'lp/{n}.grp')]; sy=open(f'lp/{n}.syl').read().split(); fg={i for i,ws in enumerate(g) if ws[0][0]=='면' and acc[ws[0]]==['면'] or '면' in acc[ws[0]]}; cy=collections.Counter(); mb=[]
for l in lzma.open(f'lp/{n}.cert.xz','rt'):
    a=l.split('|')[0].split(); y=sy[int(a[1])]; cy[(y,a[2])]+=1
    if y=='면': mb.append((int(a[2]),[tuple(map(int,t.split(','))) for t in a[4:]]))
print('상자',sum(cy.values()),'글자별',' '.join(f'{y}{"승" if r=="1" else "패"}{c}' for (y,r),c in cy.most_common(40)))
print('면 상자',len(mb)); sets=collections.Counter(); need=collections.Counter(); used=collections.Counter(); sz=[]
for r,c in mb:
    if r: continue
    dead=frozenset(g[i][0][1:] for i,lo,hi in c if i in fg and hi==0); sets[len(fg)-len(dead)]+=1; sz.append(len(c))
    for i,lo,hi in c:
        if i in fg: continue
        if lo>0: need[g[i][0]]+=1
        if hi>=0: used[g[i][0]]+=1
N=sum(sets.values()); print('패 상자의 살아 있어도 되는 첫 단어 묶음 수',sorted(sets.items()),'조건 수 평균',sum(sz)/max(1,N)); print('남아야',' '.join(f'{w}{c*100//N}' for w,c in need.most_common(60))); print('쓰였어야',' '.join(f'{w}{c*100//N}' for w,c in used.most_common(60)))

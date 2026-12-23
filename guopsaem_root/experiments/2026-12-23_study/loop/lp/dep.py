"""증명서에서 '이 단어가 없다'에 기대는 상자 수를 센다. dep.py 이름 단어,단어..  → 단어마다 (직접 기대는 상자 수, 그 상자들의 글자별 수)"""
import sys,lzma,collections
nm=sys.argv[1]; F=sys.argv[2].split(',')
G=[l.split() for l in open(f'lp/{nm}.grp')]; S=open(f'lp/{nm}.syl').read().split(); gi={w:i for i,g in enumerate(G) for w in g}
C={w:collections.Counter() for w in F}; tot=0; sizes=collections.Counter(); par={}; own={}
for l in lzma.open(f'lp/{nm}.cert.xz','rt'):
    h,_=l.split('|',1); f=h.split(); y=S[int(f[1])]; r='LW'[int(f[2])]; tot+=1
    cs={}
    for c in f[4:]:
        g,lb,ub=map(int,c.split(',')); cs[g]=(lb,ub)
    for w in F:
        g=gi[w]
        if g in cs and cs[g][1]>=0 and cs[g][1]<len(G[g]): C[w][y+r]+=1
print('상자',tot)
for w in F: print(w,sum(C[w].values()),C[w].most_common(8))

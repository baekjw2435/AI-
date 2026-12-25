"""mv.py 증명서.cert .grp .syl 글자.. : 증명서에서 그 글자를 받아 이긴 상자들이 낸 수와 상자 수(규칙만으로 이긴 것은 '규칙')"""
import sys,collections
c,g,s=sys.argv[1:4]; G=[l.split() for l in open(g)]; S=open(s).read().split(); C=collections.defaultdict(collections.Counter)
for l in open(c):
    a,_,b=l.partition('|'); t=a.split()
    y=S[int(t[1])]
    if y in sys.argv[4:]:
        k=b.split()
        if int(t[2]): C[y+' W']['/'.join(G[int(k[0].split(',')[0])]) if k else '규칙']+=1
        else: C[y+' L']['응수 %d개'%len(k)]+=1
for k,v in sorted(C.items()): print(k,sum(v.values()),v.most_common(14))

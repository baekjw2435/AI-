"""top3.py cert grp syl 깊이 : 증명서의 S 전략을 뿌리에서 몇 수까지"""
import sys,collections
f,gr,sy,D=sys.argv[1:5]; D=int(D); G=[l.split() for l in open(gr)]; S=open(sy).read().split(); B={}
for l in open(f):
    a,_,b=l.partition('|'); t=a.split(); B[int(t[0])]=(S[int(t[1])],int(t[2]),[tuple(map(int,x.split(','))) for x in b.split()])
r=[i for i,b in B.items() if b[0]=='면' and b[1]==0]; k={z for b in B.values() for _,z in b[2]}; r=[i for i in r if i not in k] or r[-1:]
nm=lambda g:'/'.join(G[g][:2])
def go(i,d,pre):
    y,v,K=B[i]
    if d>=D or not K: return
    if v==0:
        for g,z in K:
            y2,v2,K2=B[z]
            if K2: g2,z2=K2[0]; print('  '*d+nm(g),'→',nm(g2)); go(z2,d+1,pre)
            else: print('  '*d+nm(g),'→ (규칙)')
print('뿌리',r[:3]); go(r[0],0,'')
c=collections.Counter(nm(K[0][0]) for y,v,K in B.values() if y=='궤' and v==1 and K); print('궤에서',c.most_common(12))
c=collections.Counter(nm(K[0][0]) for y,v,K in B.values() if y=='겅' and v==1 and K); print('겅에서',c.most_common(12))

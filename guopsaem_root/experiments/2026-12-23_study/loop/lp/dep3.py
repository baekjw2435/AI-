"""dep.py 이름 단어.. : 증명서에서 그 단어가 '없어야 한다'는 조건을 가진 상자 수와 맨 처음 기대는 곳(자식은 기대지 않는데 자기는 기대는 상자)"""
import sys,collections
n=sys.argv[1]; G=[l.split() for l in open(f'lp/{n}.grp')]; S=open(f'lp/{n}.syl').read().split(); B={}
for l in open(f'lp/{n}.cert'):
    a,_,b=l.partition('|'); t=a.split(); B[int(t[0])]=(S[int(t[1])],int(t[2]),{int(q.split(',')[0]):tuple(map(int,q.split(',')[1:])) for q in t[4:]},[tuple(map(int,x.split(','))) for x in b.split()])
def sz(g): return len(G[g])
for w in sys.argv[2:]:
    g=[i for i,ws in enumerate(G) if w in ws][0]; bad={i for i,b in B.items() if g in b[2] and 0<=b[2][g][1]<sz(g)}
    print(w,'기대는 상자',len(bad),'/',len(B),'뿌리' , max(B) in bad)
    fst=[i for i in bad if not any(c in bad for _,c in B[i][3])]; c=collections.Counter((B[i][0],'W' if B[i][1] else 'L','단순' if not B[i][3] else '/'.join(G[B[i][3][0][0]]) if B[i][1] else '모든수') for i in fst)
    print('  처음 기대는 상자',len(fst),c.most_common(25))

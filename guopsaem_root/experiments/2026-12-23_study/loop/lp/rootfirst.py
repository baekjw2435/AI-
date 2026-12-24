"""rootfirst.py 증명 : 질문 자리를 담는 상자를 증명서 맨 앞으로 옮긴다(.fix 번호도 함께 고침)"""
import sys,lzma,os
a=sys.argv[1]; L=lzma.open(f'lp/{a}.cert.xz','rt').read().split('\n')[:-1]; G=[l.split() for l in open(f'lp/{a}.grp')]; gi={w:i for i,g in enumerate(G) for w in g}; S=open(f'lp/{a}.syl').read().split(); q=open(f'lp/{a}.q').read().split(); cap=[len(g) for g in G]; av=cap[:]
for w in q[2:]: av[gi[w]]-=1
E_=os.environ.get('SKIPBAD'); r=[]
for i,l in enumerate(L):
    f=l.split('|',1)[0].split()
    if S[int(f[1])]!=q[0] or 'LW'[int(f[2])]!=q[1]: continue
    if all((lambda g,lo,hi: lo<=av[g] and (hi<0 or av[g]<=hi) or (lo>av[g] and hi==-1 and len(set(G[g])&set(q[2:]))==len(G[g])))(*map(int,c.split(','))) for c in f[4:]): r.append(i)
print('처음 자리 상자',r[:5]); j=r[0]
if j:
    if os.path.exists(f'lp/{a}.fix'):
        x=[int(t) for t in open(f'lp/{a}.fix').read().split()]; m=lambda i:0 if i==j else i+1 if i<j else i; open(f'lp/{a}.fix','w').write(' '.join(map(str,sorted(m(i) for i in x))))
    L.insert(0,L.pop(j)); lzma.open(f'lp/{a}.cert.xz','wt',preset=1).write('\n'.join(L)+'\n')

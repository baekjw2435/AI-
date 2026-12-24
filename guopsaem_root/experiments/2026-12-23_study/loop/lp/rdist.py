"""rdist.py 증명 : 고리 규칙 상자가 어떤 글자·깊이에 있는지"""
import sys,lzma,collections,subprocess
c=sys.argv[1]; subprocess.run(['bash','-c',f'rm -f lp/t2.rule; RULEOUT=lp/t2.rule ../v4/rules dict.txt lp/{c}.grp lp/{c}.syl <(xz -dc lp/{c}.cert.xz) < lp/{c}.q | tail -n 1'])
S=open(f'lp/{c}.syl').read().split(); G=[l.split() for l in open(f'lp/{c}.grp')]; R={int(l.split()[0]) for l in open('lp/t2.rule')}; B={}
for l in lzma.open(f'lp/{c}.cert.xz','rt'):
    h,k=l.split('|',1); f=h.split(); B[int(f[0])]=(int(f[1]),int(f[2]),[tuple(map(int,t.split(','))) for t in k.split()])
r0=min(B); d={r0:(0,())}; q=[r0]
for i in q:
    for g,j in B[i][2]:
        if j not in d: d[j]=(d[i][0]+1,d[i][1]+(G[g][0],)); q.append(j)
print('규칙 상자',len(R),'/',len(B),collections.Counter(S[B[i][0]]+'LW'[B[i][1]] for i in R).most_common(12)); print('깊이',sorted(collections.Counter(d[i][0] for i in R).items()))
for i in sorted(R,key=lambda i:d[i][0])[:int(sys.argv[2])]: print(S[B[i][0]],'LW'[B[i][1]],' '.join(d[i][1])[-150:])

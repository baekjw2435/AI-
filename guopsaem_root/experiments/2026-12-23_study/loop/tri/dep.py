"""s1b_mong 증명(작은 판)에서 뿌리 글자마다: 상자 수, 지나는 글자, A가 낼 수 있지만 '지는 수'로 지운 단어와 그 까닭(상수)을 모은다."""
import sys,collections; sys.path[:0]=['.','cross','tri']; from clo import *
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; val,A,R,G=closure([w for w in W if w not in M|{'꾼둑','둑슨'}],'면',99,{'꾼':'W','둑':'L'},ban='쩍')
n='tri/s1b_mong'; GR=[l.split() for l in open(n+'.grp')]; S=open(n+'.syl').read().split(); B={}
for l in open(n+'.cert'):
    if l[0]=='R': continue
    a,_,k=l.partition('|'); a=a.split(); B[int(a[0])]=(S[int(a[1])],a[2],[tuple(map(int,x.split(','))) for x in a[4:]],[tuple(map(int,x.split(','))) for x in k.split()])
st=[w for w in W if w not in M|{'꾼둑','둑슨'}]
par={c for b in B.values() for g,c in b[3]}
for z in '맛톡똑':
    r=[i for i,b in B.items() if b[0]==z and b[1]=='0']; r=max(r,key=lambda i:len(B[i][2])); seen=set(); q=[r]
    while q:
        i=q.pop()
        if i in seen: continue
        seen.add(i); q+=[c for g,c in B[i][3]]
    use=collections.Counter(); sy=collections.Counter(B[i][0] for i in seen); clos=sum(not B[i][3] for i in seen)
    for i in seen:
        y,rs,c,k=B[i]
        for w in st:
            if (w[0]==y or w[0]==du(y)) and w not in A and w[-1] in val:
                if rs=='0' and val[w[-1]]=='W': use[w[-1]]+=1
    print(z,'상자',len(seen),'닫힌 것',clos,'글자',''.join(sy)[:120]); print('   지운 수가 기대는 승 글자:',' '.join(f'{s}{"*"+str(G[s]) if s in G else ""}' for s,_ in use.most_common()))
    print('   첫 답:',[(GR[g][0],B[c][0],B[c][1]) for g,c in B[r][3]])

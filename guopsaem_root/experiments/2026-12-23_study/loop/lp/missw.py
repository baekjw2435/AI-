import lzma,collections,sys
n=sys.argv[1]; F={int(x) for x in open(f'lp/{n}.fail')}; S=open(f'lp/{n}.syl').read().split(); G=[l.split() for l in open(f'lp/{n}.grp')]
D={'녀':'여'}
import unicodedata
def conv(c): # 두음
    i=ord(c)-0xAC00; a,b=i//588,i%588; v=b//28
    if a==5: # ㄹ
        a=11 if v in (2,3,6,7,12,17,20) else 2
    elif a==2 and v in (2,3,6,7,12,17,20): a=11   # ㄴ: 녀뇨뉴니
    return chr(0xAC00+a*588+b)
by=collections.defaultdict(list)
for g,ws in enumerate(G): by[ws[0][0]].append(g)
c=collections.Counter(); num=collections.Counter(); ex={}
for l in lzma.open(f'lp/{n}.cert.xz','rt'):
    h,k=l.split('|',1); f=h.split(); i=int(f[0])
    if i not in F or f[2]!='0' : continue
    y=S[int(f[1])]; cs={int(a):(int(b),int(d)) for a,b,d in (z.split(',') for z in f[4:])}; kk={int(z.split(',')[0]) for z in k.split()}
    m=[g for s in {y,conv(y)} for g in by[s] if cs.get(g,(0,-1))[1]!=0 and g not in kk]
    num[len(m)]+=1
    for g in m: c[(y,G[g][0],len(G[g]))]+=1; ex.setdefault((y,G[g][0]),i)
print('빠진 수의 개수 분포',num.most_common(12)); print(c.most_common(60))

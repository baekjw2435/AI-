import sys,lzma,collections
a,b=sys.argv[1:3]; G=[l.split() for l in open(f'lp/{a}.grp')]; S=open(f'lp/{a}.syl').read().split(); U=set(open(f'lp/{b}.q').read().split()[2:]); m=[sum(w not in U for w in g) for g in G]; B={}; order=[]
for l in lzma.open(f'lp/{a}.cert.xz','rt'):
    h,k=l.rstrip('\n').split('|',1); f=h.split(None,4); i=int(f[0]); order.append(i); B[i]=(S[int(f[1])],int(f[2]),[tuple(map(int,z.split(','))) for z in k.split()])
r=order[0]; seen={r}; st=[r]; kind=collections.Counter(); miss=collections.Counter(); lost=[]
for i in st:
    y,z,k=B[i]; kk=[(g,j) for g,j in k if m[g]]; kind[('잎' if not k else '수')+'LW'[z]]+=1
    if z==1 and k and not kk: miss[y+' '+G[k[0][0]][0]]+=1; lost.append(i)
    for g,j in kk:
        if j not in seen: seen.add(j); st.append(j)
print('모두',len(B),'닿음',len(seen),dict(kind),'이기는 수가 지워진 상자',sum(miss.values()),miss.most_common(12)); print('둑 상자',sum(B[i][0]=='둑' for i in seen),'못 상자',sum(B[i][0]=='못' for i in seen))

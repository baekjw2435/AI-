"""proj.py 온전한증명 줄인판증명 새이름 : 온전한 판의 증명을 줄인 판으로 내린다. 줄인 판에서 쓴 것으로 치는 단어(줄인판증명.q)를 모든 상자의 조건에 더하고, 조건이 어긋나는 상자와 뿌리에서 닿지 않는 상자를 버린다"""
import sys,lzma,shutil,collections
a,b,o=sys.argv[1:4]; assert open(f'lp/{a}.grp').read().split()==open(f'lp/{b}.grp').read().split() and open(f'lp/{a}.syl').read()==open(f'lp/{b}.syl').read()
G=[l.split() for l in open(f'lp/{a}.grp')]; assert [l.split() for l in open(f'lp/{b}.grp')]==G; q=open(f'lp/{b}.q').read().split(); U=set(q[2:]); m=[sum(w not in U for w in g) for g in G]
qa=open(f'lp/{a}.q').read().split(); print('앞 증명에서 막았으나 줄인 판에서는 산 단어',[w for w in qa[2:] if w not in U]); B={}; order=[]; n=bad=ch=0
for l in lzma.open(f'lp/{a}.cert.xz','rt'):
    h,k=l.rstrip('\n').split('|',1); f=h.split(); n+=1; c={}; ok=True
    for z in f[4:]:
        g,lo,hi=map(int,z.split(','))
        if hi<0: hi=len(G[g])
        if lo>m[g] and m[g]<len(G[g]): lo=m[g] if m[g] else 0; ch+=1  # 지운 단어가 남아야 한다는 조건은 줄인 판에서는 뜻이 없다(검사기가 다시 확인한다)
        hi=min(hi,m[g]); ok&=lo<=hi; c[g]=(lo,hi)
    order.append(int(f[0]))
    if not ok: bad+=1; continue
    B[int(f[0])]=(f[1],f[2],c,[tuple(map(int,z.split(','))) for z in k.split()])
print('바꾼 조건',ch,'상자',n,'조건이 어긋난 상자',bad); root=order[0]; assert root in B; seen={root}; st=[root]; miss=collections.Counter()
for i in st:
    y,r,c,k=B[i]
    for g,j in k:
        if m[g]==0: continue
        if j not in B: miss[r]+=1; continue
        if j not in seen: seen.add(j); st.append(j)
print('뿌리에서 닿는 상자',len(seen),'없는 근거를 가리킴',dict(miss)); D=[g for g in range(len(G)) if m[g]<len(G[g])]
with lzma.open(f'lp/{o}.cert.xz','wt',preset=1) as x:
    for i in order:
        if i not in seen: continue
        y,r,c,k=B[i]; c=dict(c)
        for g in D: lo,hi=c.get(g,(0,len(G[g]))); c[g]=(lo,min(hi,m[g]))
        x.write(f"{i} {y} {r} {len(c)} {' '.join('%d,%d,%d'%(g,lo,-1 if hi==len(G[g]) else hi) for g,(lo,hi) in c.items())} |{''.join(' %d,%d'%z for z in k if m[z[0]] and z[1] in seen)}\n")
for e in ('grp','syl'): shutil.copy(f'lp/{a}.{e}',f'lp/{o}.{e}')
open(f'lp/{o}.q','w').write(' '.join(q)+'\n')

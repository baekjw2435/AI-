import sys,os; sys.argv=['x','gr1','gp1c']; exec(open('lp/unf2.py').read().split("if __name__")[0])
K=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist()
sys.setrecursionlimit(9999); lvs=set(); st=[x for x in spl if x<n0 and V[x]<0 and L[x]]
while st:
    x=st.pop()
    if x in lvs: continue
    lvs.add(x); st+=[z for z in K(x) if V[z]<0] if x in spl else []
bad=[x for x in lvs if x in spl and (any(V[z]==0 for z in K(x)) or all(V[z]==1 for z in K(x)))]; print('산 자리',len(lvs),'아래가 정해졌는데 안 풀린 자리',len(bad),'가운데 바탕',sum(x<n0 for x in bad),'앞 물음 시간',collections.Counter(round(float(TR[x]),3) for x in bad).most_common(6))
for x in bad[:int(os.environ.get('N','4'))]:
    q=K(x)
    u=[int(g) for g in path(x)]; y=e.S[Y[x]]; cu=collections.Counter(u); mv=[g for g in OUT.get(y,()) if cu[g]<av[g]]; a=cov([(e.ix[e.g[g][0][-1]],tuple(u)+(g,)) for g in mv]); print('■',y,'LW'[R[x]],x,'tr',round(float(TR[x]),2),'낼 수 있는 말',len(mv),'나눈 답',len(q),[int(V[z]) for z in q]); kid={int(d['xpg'][z-n0]):z for z in q if z>=n0}; print('  ',{e.g[g][0]:c for g,c in zip(mv,a)})
    for l in (0.003,0.012,0.05,0.5):
        p=pre+u; w.write(f"-60 {Y[x]} {len(p)} {' '.join(map(str,p))} 0 {l} {20000+int(R[x])}\n"); w.flush(); print('   물음',l,r.readline().strip()[:120])
    for z in [z for z in q if V[z]==0]:
        g=int(d['xpg'][z-n0]) if z>=n0 else -1; pz=[int(t) for t in path(z)]; print('     ',e.S[Y[z]],e.g[g][0] if g>=0 else '','덮임',cov([(int(Y[z]),tuple(pz))]),'길',' '.join(e.g[t][0] for t in pz[-3:]),'같은 모음',sorted(pz)==sorted(u+[g]))

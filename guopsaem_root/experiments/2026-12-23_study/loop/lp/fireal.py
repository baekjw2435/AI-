import sys,subprocess as sp; sys.path.insert(0,'steal3'); P0_=sp.Popen; exec(open('lp/liv.py').read().split("eng.subprocess.Popen=lambda")[0]); sp.Popen=P0_; from fi import fi
C=[l.split() for l in open(f'lp/{A}.crits')]; C=[int(c[0]) for c in C if c[1]=='뉘']; C.sort(key=lambda x:len(path(x)))
for x in (C[0],C[len(C)//2],C[-1]):
    u=collections.Counter(pre+[int(g) for g in path(x)]); W_=[(src[g],to[g],cap[g]-u[g]) for g in range(N)]; st,how,out,loops,reach=fi(len(S),W_); print(x,len(path(x)),'W',sum(a==1 for a in st),'L',sum(a==2 for a in st),'모름',sum(a==0 for a in st),'훔치기로 정해진',[S[s] for s in range(len(S)) if how[s]=='c'],'뉘',st[ix['뉘']])
    un=[s for s in range(len(S)) if st[s]==0]; print('  모르는 글자(제자리말 수/나가는 산 말 수/들어오는 산 말 수):',' '.join(f"{S[s]}{loops[s]}/{sum(st[to[g]]==0 for g in out[s])}/{sum(to[g]==s and W_[g][2]>0 and any(st[a]==0 for a in src[g]) for g in range(N))}" for s in un))
    def show(z,t):
        p=reach(z,t)
        if not p: return '못 닿음'
        k=(t,0); r_=[]
        while p[k] is not None: u_,pl,g=p[k]; r_.append(nm(g)); k=(u_,pl)
        return ' '.join(r_[::-1])
    print('  춤→뉘:',show(ix['춤'],ix['뉘']))

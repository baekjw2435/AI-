"""고리 규칙(다) 없이 씨앗(둑=W)과 (가)(나)만으로 붙는 이름표와 남는 판"""
from clo2 import *
def static(av,cur,seed=True,kill=()):
    lab=[None]*NS
    if seed: lab[D]=True
    ex=[[(g,last[g]) for g in MV[y] if av[g]>0 and last[g]!=y] for y in range(NS)]; lo=[[g for g in LOOP[y] if av[g]>0] for y in range(NS)]; ch=True; why=[None]*NS
    while ch:
        ch=False
        for y in range(NS):
            if lab[y] is not None: continue
            v=next((g for g,z in ex[y] if lab[z] is False),None)
            if v is not None: lab[y]=True; why[y]=('나',v); ch=True
            elif all(lab[z] is True for g,z in ex[y]) and not any(ML[g] for g in lo[y]) and not lo[y]: lab[y]=False; why[y]=('가',0); ch=True
            elif all(lab[z] is True for g,z in ex[y]) and lo[y] and not any(ML[g] for g in lo[y]) and not [g for g in INN[y] if av[g]>0 and 0]:
                n=sum(av[g] for g in lo[y]); lab[y]=(n%2==1); why[y]=('고리만',n); ch=True
    R={cur}; q=[cur]
    while q:
        y=q.pop()
        if lab[y] is not None and y!=cur: continue
        for g in MV[y]:
            if av[g]>0 and lab[last[g]] is None and last[g] not in R: R.add(last[g]); q.append(last[g])
    return lab,R,why
if __name__=='__main__':
    a=[max(0,x) for x in AV]
    for nm,l in (('고리까지',closure2(a,ix['면'])[0::2]),('짧은 수순만',static(a,ix['면'])[:2])):
        lab,R=l; live=[y for y in R if lab[y] is None]; W=[g for g in range(N) if a[g]>0 and lab[last[g]] is not True and any(s in R and lab[s] is None for s in src[g])]
        print(nm,'W',sum(x is True for x in lab),'L',''.join(SL[y] for y in range(NS) if lab[y] is False),'산 글자',len(live),'산 단어',sum(a[g] for g in W)); 
        if nm[0]=='고': S1=set(live)
        else: print('늘어난 글자',''.join(SL[y] for y in live if y not in S1)); print('고리만',[(SL[y],lab[y]) for y in range(NS) if static(a,ix['면'])[2][y] and static(a,ix['면'])[2][y][0]=='고리만'][:20])

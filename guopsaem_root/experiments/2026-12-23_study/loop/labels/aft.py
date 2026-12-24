from clo2 import *; import stat3
def labs(av,cur,seeds):
    # static 과 같되 씨앗을 여러 개 받는다
    lab=[None]*NS
    for s,v in seeds.items(): lab[ix[s]]=v
    ex=[[(g,last[g]) for g in MV[y] if av[g]>0 and last[g]!=y] for y in range(NS)]; lo=[[g for g in LOOP[y] if av[g]>0] for y in range(NS)]; ch=True; why=[None]*NS
    while ch:
        ch=False
        for y in range(NS):
            if lab[y] is not None: continue
            v=next((g for g,z in ex[y] if lab[z] is False),None)
            if v is not None: lab[y]=True; why[y]=v; ch=True
            elif all(lab[z] is True for g,z in ex[y]) and not any(ML[g] for g in lo[y]): lab[y]=(sum(av[g] for g in lo[y])%2==1); ch=True
    R={cur}; q=[cur]
    while q:
        y=q.pop()
        if lab[y] is not None and y!=cur: continue
        for g in MV[y]:
            if av[g]>0 and lab[last[g]] is None and last[g] not in R: R.add(last[g]); q.append(last[g])
    return lab,R,why
W8='팡청현 춤가락 멩꽝 푼체꽝 학산꽝 꿍꽝 꿍꽝꿍꽝 또꼬냥꽝 또꼬망꽝'.split()
a=[max(0,x) for x in AV]; 
def rest(ws):
    b=list(a)
    for w in ws:
        g=gi[w]
        if b[g]>0: b[g]-=1
    return b
print('막힌 상태인지', {w:a[gi[w]] for w in W8})
def show(nm,b,cur,seeds):
    lab,R,why=labs(b,ix[cur],seeds); live=[y for y in R if lab[y] is None]; W=[g for g in range(N) if b[g]>0 and lab[last[g]] is not True and any(s in R and lab[s] is None for s in src[g])]
    print(nm,cur,{None:'?',True:'W',False:'L'}[lab[ix[cur]]],'| W',sum(x is True for x in lab),'L',sum(x is False for x in lab),'산 글자',len(live),'산 단어',sum(b[g] for g in W)); return lab,live,why
nm={None:'?',True:'W',False:'L'}
for tag,ws,cur in (('못둑 둑슨 뒤',['못둑','둑슨'],'슨'),('못둑 둑슨 슨몽 뒤',['못둑','둑슨','슨몽'],'몽'),('.. 몽둥이춤 뒤',['못둑','둑슨','슨몽','몽둥이춤'],'춤'),('.. 춤알못 뒤',['못둑','둑슨','슨몽','몽둥이춤','춤알못'],'못')):
    lab,live,why=show(tag,rest(ws),cur,{'둑':False,'꽝':True}); print('   ',' '.join(f'{SL[last[g]]}{nm[lab[last[g]]]}' for g in MV[ix[cur]] if rest(ws)[g]>0))
print('못 핀 짐',[nm[lab[ix[x]]] for x in '못핀짐슨몽춤꾼둑꽝삭싹청운젖접홍댕'])
print('L',''.join(SL[y] for y in range(NS) if lab[y] is False)); print('W',''.join(SL[y] for y in range(NS) if lab[y] is True))

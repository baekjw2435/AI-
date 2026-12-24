import pickle,collections,sys
Z=pickle.load(open('lp/pb6.av.pkl','rb')); SL,G,gi,src=Z['SL'],Z['g'],Z['gi'],Z['src']; ix={x:i for i,x in enumerate(SL)}; av0=list(Z['av']); to=[ix[G[g][0][-1]] for g in range(len(G))]
def core(av,name):
    # 정적 닫힘: 나갈 단어가 없으면 짐(L). L로 가는 단어가 있으면 이김(W) - 모든 단어가 살아 있을 때
    al={g for g in range(len(G)) if av[g]>0}; R={}
    while 1:
        ch=False
        for y in range(len(SL)):
            if y in R: continue
            o=[g for g in al if y in src[g]]
            if any(R.get(to[g])=='L' for g in o): R[y]='W'; ch=True
            elif all(R.get(to[g])=='W' for g in o): R[y]='L'; ch=True
        if not ch: break
    rem=[y for y in range(len(SL)) if y not in R]; E=[g for g in al if to[g] in rem and any(s in rem for s in src[g])]
    nw=sum(av[g] for g in E); print(name,'정해진 글자 W',sum(v=='W' for v in R.values()),'L',sum(v=='L' for v in R.values()),'남은 글자',len(rem),'남은 단어',nw)
    return R,rem,E
R1,r1,E1=core(av0,'D1')
a=list(av0)
for g in range(len(G)):
    if G[g][0][-1] in '학꿍또멩푼둑' or G[g][0] in('꽝꽝','꽝쇄'): a[g]=0
R2,r2,E2=core(a,'D2')
s=ix['쇄']
def outs(y,E): return ' '.join(f"{G[g][0]}" for g in E if y in src[g])
print('D2 쇄:',outs(s,E2)); print('D2에서 새로 정해진',{SL[y]:R2[y] for y in R2 if y not in R1})
S=set(r2)
for y in [ix['쇄']]+[to[g] for g in E2 if s in src[g]]: print('  ',SL[y],R2.get(y,'?'),':',outs(y,E2)[:230])
deg=sorted(((sum(a[g] for g in E2 if y in src[g]),SL[y]) for y in r2)); print(' '.join(f'{b}{a}' for a,b in deg))

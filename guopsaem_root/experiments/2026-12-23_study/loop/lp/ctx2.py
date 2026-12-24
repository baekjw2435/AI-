import pickle,collections,sys
O,cap,pre=pickle.load(open('lp/kkb.pkl','rb')); Z=pickle.load(open('lp/pb6.av.pkl','rb')); SL,G,gi,src=Z['SL'],Z['g'],Z['gi'],Z['src']; ix={x:i for i,x in enumerate(SL)}; av0=pickle.load(open('lp/two.pkl','rb'))['av']; last=[G[g][0][-1] for g in range(len(G))]
nm=lambda p:' '.join(G[g][0] for g in p) if p is not None else '-'
for b,(y,r,p,cs,kd,par) in O.items():
    if y=='쇄': continue
    print(y,r,'←',nm(p),'| 자식',[(G[kd[i]][0],O[kd[i+1]][:2] if kd[i+1] in O else kd[i+1]) for i in range(0,len(kd),2)][:6],'| 부모',len(par),[(a,c,nm(q)[-60:]) for a,c,q in par[:3]])
def static(a,name,start):
    al={g for g in range(len(G)) if a[g]>0}; R={}
    while 1:
        ch=False
        for y in range(len(SL)):
            if y in R: continue
            o=[g for g in al if y in src[g]]
            if any(R.get(ix[last[g]])=='L' for g in o): R[y]='W'; ch=True
            elif all(R.get(ix[last[g]])=='W' for g in o): R[y]='L'; ch=True
        if not ch: break
    ok=lambda g: R.get(ix[last[g]])!='W'
    seen={ix[start]}; st=[ix[start]]; E=set()
    while st:
        y=st.pop()
        if y in R: continue
        for g in al:
            if y in src[g] and ok(g):
                E.add(g); z=ix[last[g]]
                if z not in seen: seen.add(z); st.append(z)
    print(name,'정해짐',collections.Counter(R.values()),'쇄:',R.get(ix[start],'?'),'닿는 글자',len([y for y in seen if y not in R]),'단어',sum(a[g] for g in E),'| 첫 수',' '.join(G[g][0] for g in E if ix[start] in src[g]))
    return R,E
if __name__=='__main__':
    A='면억 억지꾼 꾼둑 둑슨 슨몽 몽둥이춤 춤알못 못둑 둑지꽝'.split(); C='면겅 겅겅 겅뚱 뚱깃 깃대춤 춤꾼 꾼둑 둑슨 슨몽 몽둥이춤 춤알못 못둑 둑지꽝'.split()
    for n,P in (('A',A),('C',C)):
        for v in (1,2):
            a=list(av0)
            for w in P+['꽝쇄']+(['꽝꽝'] if v==2 else []): a[gi[w]]-=1
            if v==2:
                for g in range(len(G)):
                    if last[g] in '멩푼꿍또학': a[g]=0
            static(a,f'{n} v{v}','쇄')

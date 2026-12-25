import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'lp'); from red10 import *
import collections
def rob(roots,U,unc,seed):
    """unc: 앞서 쓰였는지 모르는 단어. 이름표는 '남은 단어가 어떻든' 맞는 것만. 반환 lab,live"""
    lab=dict(seed); why={}; P={s:[w for w in out[s] if w not in U] for s in out}
    while True:
        live=set(r for r in roots if r not in lab); st=list(live)
        while st:
            s=st.pop()
            for w in P[s]:
                t=w[-1]
                if t in lab or t in live: continue
                live.add(t); st.append(t)
        inn=collections.defaultdict(set)
        for s in live:
            for w in P[s]:
                if w[-1]!=s and w[-1] in live: inn[w[-1]].add(w)
        ch=[]
        for s in out:
            if s in lab: continue
            safe=lambda w: w not in unc and not ((SRC[w]&live)-{s})
            r=None; lo=[w for w in P[s] if w[-1]==s]; ex=[w for w in P[s] if w[-1]!=s]
            g=[w for w in ex if lab.get(w[-1])=='L' and safe(w)]
            own=all(SRC[w]=={s} for w in lo); sl=all(w not in unc for w in lo)
            if g: r=('W',g[0])
            elif not lo and all(lab.get(w[-1])=='W' for w in ex): r=('L','모두 W')
            elif lo and own and sl and all(lab.get(w[-1])=='W' for w in ex): r=('LW'[len(lo)%2],f'고리 {len(lo)}')
            elif lo and own and sl and len(lo)%2 and s in live and s not in roots and len(inn[s])==1: r=('W',f'한 번 문 {inn[s]}')
            if r: ch.append((s,r))
        if not ch: return lab,live,why
        # 산 글자 이름표는 살아 있는 다른 글자에 의존하지 않으므로 한꺼번에 붙여도 된다
        for s,r in ch[:1] if any('한 번' in r[1] for s,r in ch) else ch: lab[s]=r[0]; why[s]=r[1]
b=red4('면',[],{'둑':'W'}); LV=set(b['live']); UNC={w for s in LV for w in out[s]}
def T(X,U): 
    d=collections.defaultdict(list); [d[s].append(w) for w in D if w[-1] in X and w not in U for s in SRC[w] if s not in X]; return d
def rep(title,y,X,U,unc,seed,extra_live=()):
    lab,live,why=rob([y],U,unc,seed); d=T(X,U); print(f'## {title}: 산 글자 {len(live)}  X={"".join(sorted(X))} 안내:',' '.join(f"{x}={lab.get(x,'산' if x in live else '-')}" for x in '둑꽝몽춤꾼못락낙팡현쇄'))
    g=collections.defaultdict(list)
    for t in d: g[lab.get(t) or ('산' if t in live else '닿지 않음')].append(t)
    for k in g: print('  ',k,':',' '.join(f"{t}[{','.join(d[t])}]" if k=='산' else t for t in g[k]))
mn=['둑슨','슨몽']; pa=mn+['몽둥이춤','춤가락','락톤','톤팡질팡']
if __name__=='__main__':
  for nm,unc in [('앞서 쓰인 단어 없음',set()),('면 판 산 글자의 단어는 쓰였을 수 있음',UNC)]:
    print('########',nm,len(unc))
    for sd in [{}, {'둑':'L','꽝':'W'},{'둑':'W','꽝':'L'}]:
        rep(f'팡 세계1(팡팡 남음), 씨앗 {sd}','현',{'팡'},pa+['팡청현'],unc,{**sd,'팡':'W'})
    for sd in [{}, {'둑':'L','꽝':'W'},{'둑':'W','꽝':'L'}]:
        rep(f'몽->락 세계1(몽글락 씀; 몽둥이춤 춤가락 남음), 씨앗 {sd}','락',{'몽','춤'},mn+['몽글락'],unc,sd)
        rep(f'몽->락 세계0(몽둥이춤 춤가락 씀), 씨앗 {sd}','락',{'몽','춤'},mn+['몽둥이춤','춤가락'],unc,sd)
    rep('둑 훔치기 꽝 세계1(둑지꽝 씀; 둑슨 남음) 씨앗 둑=W','꽝',{'둑','슨','몽','춤','꾼','못'},['둑지꽝'],unc,{'둑':'W'})
    rep('둑 훔치기 꽝 세계0(둑지꽝 둑슨 .. 씀) 씨앗 둑=L','꽝',{'둑','슨','몽','춤','꾼','못'},['둑지꽝']+mn+['몽둥이춤','춤꾼','꾼둑'],unc,{'둑':'L'})
    rep('꽝 훔치기 세계1(꽝쇄 씀; 꽝꽝 남음), 둑슨 남음 둑=W','쇄',{'꽝'},['꽝쇄'],unc,{'둑':'W','꽝':'W'})
    rep('꽝 훔치기 세계1, 둑슨 씀 둑=L','쇄',{'꽝'},mn+['꽝쇄'],unc,{'둑':'L','꽝':'W'})

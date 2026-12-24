# 내가 따로 짠 정적 닫힘. n: 묶음별 남은 수, seed: 고정 이름표. loops=True 이면 겹말만 남은 글자 처리
from base import *
K=ix['꽝'];Z=ix['쇄'];KG=[k for k in range(NG) if dst[k]==K and K not in src[k]]
def closure(n,seed=None,loops=False):
    lab=dict(seed or {}); wit={}; rank={s:0 for s in lab}
    ch=True
    while ch:
        ch=False
        for s in range(NS):
            if s in lab: continue
            ex=[k for k in OUT[s] if n[k]>0 and dst[k]!=s]; lp=[k for k in OUT[s] if n[k]>0 and dst[k]==s]
            w=[k for k in ex if lab.get(dst[k])=='L']
            if w: lab[s]='W'; wit[s]=w[0]; rank[s]=len(rank); ch=True; continue
            if all(lab.get(dst[k])=='W' for k in ex):
                if not lp: lab[s]='L'
                elif loops and all(all(t==s or t in lab for t in src[k]) for k in lp): lab[s]='W' if sum(n[k] for k in lp)%2 else 'L'
                else: continue
                rank[s]=len(rank); ch=True
    return lab,wit,rank
def live(n,lab): return [k for k in range(NG) if n[k]>0 and dst[k] not in lab and any(s not in lab for s in src[k])]
def reach(n,lab,st=Z):
    lv=set(live(n,lab)); seen={st}; q=[st]; ak=set()
    while q:
        s=q.pop()
        if s in lab: continue
        for k in OUT[s]:
            if k in lv:
                ak.add(k)
                if dst[k] not in seen: seen.add(dst[k]); q.append(dst[k])
    return seen,ak
def cap(n,lab,ak,st=Z):
    n=list(n)
    while True:
        inc=collections.Counter()
        for k in ak: inc[dst[k]]+=n[k]
        ch=False
        for k in ak:
            v=sum(inc[s]+(s==st) for s in src[k] if s not in lab)
            if n[k]>v: n[k]=v; ch=True
        if not ch: return n
def world(w,used=(),chum=0):
    n=[len(x) for x in g]; n[gi['춤가락']]=chum
    for u in used: n[gi[u]]-=1
    n[gi['꽝꽝']]=0; n[gi['꽝쇄']]=0
    if w==1:
        for k in KG: n[k]=0
    return n   # w==2: ~꽝 단어는 살아 있고 꽝은 L(낼 단어 없음)
def report(name,n,**kw):
    lab,wit,rank=closure(n,**kw); lv=live(n,lab); s,ak=reach(n,lab); c=cap(n,lab,ak)
    print(name,'| 미결 글자',NS-len(lab),'묶음',len(lv),'단어',sum(n[k] for k in lv),'| 쇄에서 글자',len(s),'묶음',len(ak),'단어',sum(n[k] for k in ak),'cap',sum(c[k] for k in ak),'쇄',lab.get(Z))
    return lab,wit,rank,s,ak
if __name__=='__main__':
    for lp in (False,True):
        print('겹말 처리',lp)
        report('D1',world(1),loops=lp)
        for u in ['꿍꽝','꿍꽝꿍꽝','멩꽝','푼체꽝','또꼬냥꽝','또꼬망꽝','학산꽝','둑지꽝']: report('D2 '+u,world(2,[u]),loops=lp)
    lab,wit,rank,s,ak=report('x',world(2,['꿍꽝']))
    print('W',sum(v=='W' for v in lab.values()),'L',''.join(sorted(SL[x] for x in lab if lab[x]=='L')))
    print('쇄 지는 수',[nm(k) for k in OUT[Z] if lab.get(dst[k])=='W'],'나머지',[nm(k) for k in OUT[Z] if lab.get(dst[k])!='W'])
    print('겹말로 새로 정해진 것',''.join(sorted(SL[x]+v for x,v in closure(world(2,['꿍꽝']),loops=True)[0].items() if x not in lab)))

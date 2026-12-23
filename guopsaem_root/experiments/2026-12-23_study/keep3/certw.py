"""증명서 검사기. 풀이기 코드를 쓰지 않는다. 규칙(단어 사용, 두음)과 아래 두 원리만으로 상자 하나하나를 확인한다.
상자 = (음절 y, 결과, 몇몇 단어묶음의 남은 개수 범위). 주장: 범위 안의 모든 국면에서 y를 받은 사람의 결과가 같다.
 1) 정리(닫힘): 범위 전체에서 늘 성립하는 것만 쓴다.
    - 낼 단어가 없거나 모두 '지는 단어'면 그 음절은 진다.  - 진 음절로 가는 단어가 반드시 있으면 이긴다.  - 이기는 음절로 넘기는 단어는 지는 단어다.
    - 문 하나: y로 끝나는 단어가 (자기에서만 낼 수 있는 고리 한 장)과 (다른 한 장)뿐이면 그 다른 한 장은 지는 단어다.
 2) 한 수: 이김 상자는 반드시 남아 있는 단어 하나로 진 상자 안에 들어간다. 짐 상자는 낼 수 있을지도 모르는 모든 단어가 지는 단어이거나 이김 상자 안으로 들어간다.
단어를 하나 쓸 때마다 남은 단어가 줄어드므로 서로 가리키는 상자들도 순환 논증이 아니다(남은 단어 수에 대한 귀납)."""
import sys, collections
def load(p):
    B={}; root=None
    for l in open(p):
        if l[0]=='R': root=int(l.split()[1]); continue
        a,_,k=l.partition('|'); a=a.split(); B[int(a[0])]=(int(a[1]),int(a[2]),{int(x):(int(lo),int(hi)) for x,lo,hi in (t.split(',') for t in a[4:])},[tuple(map(int,t.split(','))) for t in k.split()])
    return root,B
def check(words,groups,syl,path,start,used,want,conv,queries=None,worlds=()):
    """groups: 묶음 번호 -> 단어 목록 (여기서 다시 검산)"""
    N=len(syl); ix={s:i for i,s in enumerate(syl)}; allw=[w for ws in groups for w in ws]; assert sorted(allw)==sorted(w for w in words if any(w[0] in (s,conv(s)) for s in syl)) and len(set(allw))==len(allw)
    src=[];to=[];cap=[len(ws) for ws in groups]
    for ws in groups:
        k={(tuple(i for i,s in enumerate(syl) if w[0] in (s,conv(s))),ix[w[-1]]) for w in ws}; assert len(k)==1; (a,b),=k; src.append(a);to.append(b)
    E=len(groups); out=[[] for _ in syl]; inn=[[] for _ in syl]
    for g in range(E):
        inn[to[g]].append(g)
        for s in src[g]: out[s].append(g)
    root,B=load(path); gi={w:g for g,ws in enumerate(groups) for w in ws}
    for root,start,used,want in (queries if queries is not None else [(root,start,used,want)]):   # 물은 국면이 정말 그 상자 안에 있는가
        y,res,c,_=B[root]; assert y==ix[start] and res==want and len(set(used))==len(used); f=cap[:]
        for w in used: f[gi[w]]-=1
        assert all(lo<=f[g]<=(hi if hi>=0 else cap[g]) for g,(lo,hi) in c.items()) and min(f)>=0
    stat=collections.Counter()
    for bid,(y,res,c,kids) in B.items():
        lo=[0]*E; hi=cap[:]
        for g,(a,b) in c.items(): lo[g]=max(0,a); hi[g]=cap[g] if b<0 else min(b,cap[g])
        assert all(lo[g]<=hi[g] for g in range(E)),('빈 상자',bid)
        def inside(g,ch):  # 이 상자에서 g를 한 장 쓰면 늘 ch 안인가 (g가 1장 이상일 때)
            cy,cr,cc,_=B[ch]
            if cy!=to[g] or cr==res: return False
            for h,(a,b) in cc.items():
                l,u=(max(lo[h],1)-1,hi[h]-1) if h==g else (lo[h],hi[h])
                if l<a or (b>=0 and u>b): return False
            return True
        # 닫힘 계산
        WL=[None]+[w for w in worlds if y not in w['bd'] and all(a<=lo[g] and hi[g]<=b for g,(a,b) in w['c'].items())]; w=None; bd={}; sp=frozenset(); dead=[False]*E; mk=[0]*N; how='닫힘'
        def setw(x):
            nonlocal w,bd,sp,dead,mk,how
            w=x; bd=x['bd'] if x else {}; sp=frozenset(x['sp']) if x else frozenset(); dead=[bool(x) and all(q in bd for q in src[g]) for g in range(E)]; mk=[bd.get(q,0) for q in range(N)]; how='닫힘' if not x else 'world '+x['name']
            for q in bd:
                if bd[q]==1:
                    for g in inn[q]:
                        if g not in sp: dead[g]=True
        def fix():
            ch=True
            while ch:
                ch=False
                for s in range(N):
                    if mk[s]: continue
                    if all(dead[g] or hi[g]==0 for g in out[s]): mk[s]=2; ch=True
                    elif any(lo[g]>=1 and mk[to[g]]==2 and not dead[g] and g not in sp for g in out[s]): mk[s]=1; ch=True
                    if mk[s]==1:
                        for g in inn[s]:
                            if g not in sp: dead[g]=True
        def quick():
            k=dict(kids)
            if res==1: return any(lo[g]>=1 and y in src[g] and inside(g,b) for g,b in kids)
            return all(hi[g]==0 or (g in k and inside(g,k[g])) for g in out[y])
        if quick(): stat['한 수']+=1; continue
        ok=False; k=dict(kids)
        for x in WL:
         setw(x); fix()
         while True:
             if mk[y]: ok=(mk[y]==1)==(res==1); break
             if res==0 and all(hi[g]==0 or dead[g] or (g in k and inside(g,k[g])) for g in out[y]): ok=True; break
             R={y}; q=[y]
             for s in q:
                 if s in bd: continue
                 for g in out[s]:
                     if hi[g] and not dead[g] and to[g] not in R: R.add(to[g]); q.append(to[g])
             ch=False; ex=w is not None and (any(bd[q]==3 and q in R for q in bd) or any(hi[g] and not dead[g] and any(q in R and q not in bd for q in src[g]) for g in sp))
             for z in R:
                 if mk[z] and z!=y: continue
                 if ex:   # exits reachable: rule valid in the real game only if nothing else can ever enter z
                     L=[g for g in inn[z] if hi[g] and tuple(src[g])==(z,)]; D=[g for g in inn[z] if hi[g] and tuple(src[g])!=(z,)]
                     if len(L)!=1 or dead[L[0]] or lo[L[0]]!=1 or hi[L[0]]!=1 or sum(hi[g] for g in D)>1: continue
                     if not D:
                         if z==y: mk[y]=1; ch=True; break
                     elif z!=y and not dead[D[0]]: dead[D[0]]=True; ch=True; fix()
                     continue
                 L=[g for g in inn[z] if hi[g] and not dead[g] and set(src[g])&R=={z}]; D=[g for g in inn[z] if hi[g] and not dead[g] and set(src[g])&R not in (set(),{z})]
                 if len(L)!=1 or lo[L[0]]!=1 or hi[L[0]]!=1: continue
                 d=sum(hi[g] for g in D)
                 if z==y:
                     if d==0: mk[y]=1; how='고리 하나'; ch=True; break
                 elif d==1: dead[D[0]]=True; ch=True; how='문 하나'; fix()
             if not ch: break
         if ok: break
        assert ok,('확인 실패',bid,syl[y],res); stat[how]+=1
    return len(B),dict(stat)
if __name__=='__main__':
    import os,subprocess,time; sys.dont_write_bytecode=True; from bx import *
    x,_,h=sys.argv[1].partition(':'); W=pairW({nm(c) for c in x.split(',')}); h=h.split(); b=B0=None
    from bx import B as Bd
    b=Bd(W,'면'); p=sys.argv[3]; 
    if os.path.exists(p): os.remove(p)
    os.environ['DUMP']=p; o=b.run([h],'면',float(sys.argv[2]),16,3000,exe='./box11')[0]; print(sys.argv[1],o.split(' avg')[0])
    if o[0] in 'WL': t=time.time(); print('검사 통과: 상자',*check(W,[ws for _,ws in b.g],b.S,p,h[-1][-1] if h else '면',h,int(o[0]=='W'),conv),'%.1f초'%(time.time()-t))

"""dlt.py : 두 세계 이름표(Δ 규칙). 고리 ℓ이 있는 글자 s에서, 'ℓ 안 씀' 세계 P0와 'ℓ 씀' 세계 P1의 결과가 달라지려면
X(먼저 두는 쪽, P0에서 이김 P1에서 짐)와 Y가 번갈아 두는 길이 s로 되돌아와야 한다(되돌아오는 단어는 Y가 낸다). 그 길 위의 글자는 양쪽 이름표와 어긋나지 않아야 한다.
길이 없으면 'ℓ이 남아 있는 동안 s는 이기는 글자'."""
import sys,collections; sys.path[:0]=['.','lp','cross']
from minb import EX,IN,acc,SY,WW
PURE={s:[w for w in EX[s] if w[-1]==s and list(acc[w])==[s]] for s in SY}
def basic(blk,seed,door=True):
    """막은 단어 blk, 씨앗 이름표 seed에서 기본 규칙(열쇠, 다짐, 끝 고리)만으로 붙는 이름표"""
    lam=dict(seed); q=list(lam); oc={}
    for s in SY: oc[s]=sum(1 for w in EX[s] if w not in blk and lam.get(w[-1])!='W')
    ch=True
    while ch:
        ch=False
        for s in SY:
            if s in lam: continue
            n=0; r=None; al=[]
            for w in EX[s]:
                if w in blk: continue
                e=lam.get(w[-1])
                if e=='L': r='W'; break
                if e!='W': al.append(w)
            if r is None:
                if not al: r='L'
                elif all(w in PURE[s] for w in al): r='W' if len(al)&1 else 'L'
            if r: lam[s]=r; ch=True
    return lam
MEMO={}
def closure(blk,seed,depth=1,only=None):
    """기본 규칙 + Δ 규칙의 고정점. depth: P1 세계에서 Δ 규칙을 몇 겹까지 쓰는가"""
    key=(frozenset(blk),tuple(sorted(seed.items())),depth)
    if key in MEMO: return MEMO[key]
    lam=basic(blk,seed); why={}
    if depth>=0:
        ch=True
        while ch:
            ch=False
            for s in SY:
                if s in lam: continue
                lp=[w for w in PURE[s] if w not in blk]
                if len(lp)%2==0: continue
                if delta(s,lp,blk,seed,lam,depth): seed2=dict(lam); seed2[s]='W'; lam=basic(blk,seed2); why[s]=lp; ch=True
    MEMO[key]=(lam,why); return MEMO[key]
def delta(s,lp,blk,seed,lam,depth,path=False):
    ent=[w for w in IN[s] if w not in blk and w not in PURE[s] and any(lam.get(x) is None for x in acc[w])]
    if not ent: return True
    l0=basic(blk,{**lam,s:'W'})
    b1=set(blk)|set(lp)
    l1=closure(b1,seed,depth-1)[0] if depth>0 else basic(b1,seed)
    if l1.get(s)=='W': return True
    okX=lambda z: l0.get(z)!='L' and l1.get(z)!='W'
    okY=lambda z: l0.get(z)!='W' and l1.get(z)!='L'
    S=collections.deque(); seen={}
    for w in EX[s]:
        if w in blk or w in PURE[s]: continue
        z=w[-1]
        if z!=s and okX(z) and (z,0) not in seen: seen[(z,0)]=(None,w); S.append((z,0))
    while S:
        z,t=S.popleft()
        for w in EX[z]:
            if w in b1: continue
            e=w[-1]
            if e==s:
                if t==1:
                    if path:
                        p=[w]; k=(z,t)
                        while k: k,ww=seen[k]; p.append(ww)
                        return p[::-1]
                    return False
                continue # X가 s로 들어가면 P0에서 Y가 이기므로 X는 두지 않는다
            if t==0:
                if okY(e) and (e,1) not in seen: seen[(e,1)]=((z,0),w); S.append((e,1))
            else:
                if okX(e) and (e,0) not in seen: seen[(e,0)]=((z,1),w); S.append((e,0))
    return True
if __name__=='__main__':
    import time
    K8='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'.split(','); D=['춤가락','둑슨','슨몽','몽둥이춤']
    for nm,blk in [('안 막음',[]),('둑 뒤+춤가락 씀',D),('둑 뒤+춤가락 씀, ~꽝 막음',D+K8)]:
        for d in (-1,0,1):
            t=time.time(); lam,why=closure(set(blk),{},d); c=collections.Counter(lam.values()); print(nm,'깊이',d,'이름표',dict(c),'안 붙은 글자',len(SY)-len(lam),'Δ로 붙은 것',why,f'{time.time()-t:.1f}초',' '.join(s+str(lam.get(s,'-')) for s in '꽝둑몽춤락뻑팡획앙끔듬창'),flush=True)

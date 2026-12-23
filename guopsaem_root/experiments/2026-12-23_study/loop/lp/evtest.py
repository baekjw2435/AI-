"""고리 규칙 검사: 작은 무작위 놀이를 끝까지 풀어, 검사기와 같은 추론(닫힘+문+고리 홀짝)이 낸 답이 언제나 참인지 본다."""
import random,sys
from functools import lru_cache
sys.setrecursionlimit(10000); T=int(sys.argv[1]); rng=random.Random(int(sys.argv[2])); st=dict(판=0,물음=0,답=0,짝수씀=0,홀수여럿=0,틀림=0,하나규칙만=0)
def reason(W,used,y,val,multi):
    """남은 단어로 y를 받은 쪽: W/L/None. 한 수 뒤의 참값 val은 '근거 상자'로 쓸 수 있다(확률적으로만 알려 줌)"""
    al=[i not in used for i in range(len(W))]; S={}; how=set(); N=max(max(s) for s,_ in W)+1; N=max(N,max(t for _,t in W)+1)
    def settle():
        ch=True
        while ch:
            ch=False
            for s in range(N):
                if s in S: continue
                ex=[i for i,(sr,t) in enumerate(W) if al[i] and s in sr]
                if not ex: S[s]='T'; ch=True
                elif any(S.get(W[i][1])=='T' for i in ex):
                    S[s]='V'; ch=True
                    for i,(sr,t) in enumerate(W):
                        if t==s: al[i]=False
    settle()
    while True:
        if y in S: return ('W' if S[y]=='V' else 'L'),how
        if all(val.get(i)=='W' for i,(sr,t) in enumerate(W) if al[i] and y in sr): return 'L',how|{'근거'}
        R={y}; q=[y]
        for x in q:
            for i,(sr,t) in enumerate(W):
                if al[i] and x in sr and t not in R: R.add(t); q.append(t)
        ch=False
        for z in q:
            if z in S: continue
            lo=[]; d=[]
            for i,(sr,t) in enumerate(W):
                if al[i] and t==z:
                    if any(x in R and x!=z for x in sr): d.append(i)
                    elif z in sr: lo.append(i)
            if not lo or (not multi and len(lo)!=1): continue
            if len(lo)%2==0:
                if len(d)==(0 if z==y else 1):
                    for i in lo: al[i]=False
                    how.add('짝'); settle(); ch=True; break
                continue
            if z==y:
                if not d: S[z]='V'; ch=True; how|={'홀'} if len(lo)>1 else set(); break
            elif len(d)==1: al[d[0]]=False; how|={'홀'} if len(lo)>1 else set(); settle(); ch=True; break
        if not ch: return None,how
for _ in range(T):
    N=rng.randint(2,6); W=[]
    for _ in range(rng.randint(4,12)):
        t=rng.randrange(N); sr={t} if rng.random()<.45 else {rng.randrange(N)}
        if rng.random()<.25: sr.add(rng.randrange(N))
        W.append((tuple(sorted(sr)),t))
    @lru_cache(None)
    def win(m,y): return any(not m>>i&1 and y in sr and not win(m|1<<i,t) for i,(sr,t) in enumerate(W))
    st['판']+=1
    for y in range(N):
        for _ in range(3):
            m=0
            for i in range(len(W)):
                if rng.random()<rng.choice((0,.2,.5)): m|=1<<i
            u={i for i in range(len(W)) if m>>i&1}; tr='W' if win(m,y) else 'L'; val={i:('W' if win(m|1<<i,t) else 'L') for i,(sr,t) in enumerate(W) if i not in u and y in sr and rng.random()<.6}
            r,how=reason(W,u,y,val,True); r1,_=reason(W,u,y,val,False); st['물음']+=1; st['답']+=r is not None; st['하나규칙만']+=r1 is not None
            if r: st['짝수씀']+='짝' in how; st['홀수여럿']+='홀' in how
            if r and r!=tr: st['틀림']+=1; print('틀림',W,u,y,r,tr,how) if st['틀림']<4 else None
print(st)

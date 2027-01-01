"""fi.py : 첫 방문 정리(FI). 어떤 자리 S 에서, 앞으로 '처음 가는' 글자의 값(받은 쪽 W/L)을 말의 그림만으로 정한다.
규칙(가장 작은 고정점. 이미 정해진 글자는 앞으로 처음 가는 순간 그 값이다):
 (a) 나가는 말 가운데 L 글자로 가는 것이 있으면 W   (b) 나가는 말이 모두 W 글자로 가면(말이 없어도) L
 (c) 제자리말이 홀수 개 남았고, W 로 정해지지 않은 나가는 말 m 마다, to(m) 을 받은 쪽(r)이 정해진 글자를 밟지 않고 걸어서 다시 s 를 '받을' 수 없으면 W
까닭(c): 제자리말이 하나 더 있는 판 P 와 없는 판 Q 에서 r 의 값이 다르다면, r 은 P 의 이기는 말, n 은 Q 의 이기는 말을 두 판에 똑같이 둔다. 정해진 글자를 처음 밟으면 두 판의 값이 같아져 모순. 그러니 r 이 s 를 받아 제자리말을 쓰는 순간에만 갈라질 수 있다."""
import collections
def fi(nS,words,order=None):      # words: [(src 목록, to, 남은 수)]
    out=collections.defaultdict(list)
    for g,(ss,t,c) in enumerate(words):
        if c>0:
            for s in ss: out[s].append(g)
    st=[0]*nS; how=[None]*nS
    loops=[sum(words[g][2] for g in out[s] if words[g][1]==s) for s in range(nS)]
    def reach(z,s):      # r 이 z 를 받은 뒤, 정해진 글자를 밟지 않고 r 이 s 를 받을 수 있나
        if z==s: return True      # 쓰이지 않음(제자리말은 따로)
        par={(z,0):None}; q=[(z,0)]
        for u,p in q:
            for g in out[u]:
                v=words[g][1]
                if st[v]: continue
                k=(v,1-p)
                if k in par: continue
                par[k]=(u,p,g); q.append(k)
                if k==(s,0): return par
        return False
    ch=True
    while ch:
        ch=False
        for s in range(nS):
            if st[s]: continue
            T=[words[g][1] for g in out[s]]
            if any(st[t]==2 for t in T): st[s]=1; how[s]='a'; ch=True; continue
            if all(st[t]==1 for t in T): st[s]=2; how[s]='b'; ch=True; continue
        if ch: continue
        for s in range(nS):
            if st[s] or loops[s]%2==0: continue
            if all(st[words[g][1]]==1 or not reach(words[g][1],s) for g in out[s] if words[g][1]!=s): st[s]=1; how[s]='c'; ch=True; break
    return st,how,out,loops,reach

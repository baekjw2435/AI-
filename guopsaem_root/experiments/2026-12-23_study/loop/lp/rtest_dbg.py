"""coreR 전수 대조: 작은 무작위 판(역할 구별, B 금지 단어, A 카드)을 끝까지 따져 비교."""
import random,sys,subprocess,time
from functools import lru_cache
R=random.Random(int(sys.argv[1])); end=time.time()+float(sys.argv[2]); n=bB=bA=yB=yA=q=0
while time.time()<end:
    S=R.randint(3,6); G=[]; 
    for _ in range(R.randint(4,8)):
        x=R.randrange(S); src={x}
        if R.random()<.2: src.add(R.randrange(S))
        G.append((sorted(src),R.randrange(S),1 if R.random()<.7 else 2,R.random()<.75))
    card=[R.random()<.17 for _ in range(S)]; Z=2*S  # 마디: 2s=A차례, 2s+1=B차례, Z=막힌 곳
    @lru_cache(None)
    def f(y,bt,c):
        if not bt and card[y]: return True
        for i,(s,t,k,vb) in enumerate(G):
            if c[i] and y in s and (vb or not bt) and not f(t,1-bt,c[:i]+(c[i]-1,)+c[i+1:]): return True
        return False
    L=[]
    for s,t,k,vb in G: L.append(f"{len(s)} {' '.join(str(2*x) for x in s)} {2*t+1} {k} {k}"); L.append(f"{len(s)} {' '.join(str(2*x+1) for x in s)} {2*t} {k} {k}" if vb else f"0 {2*t} {k} {k}")
    for s in range(S):
        if card[s]: L.append(f"1 {2*s} {Z} 1 1"); L.append(f"0 {Z} 1 1")
    p=subprocess.Popen(['./lp/coreR_dbg','5','1','3000','0'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    c0=tuple(g[2] for g in G); Q=[]
    for y in range(S):
        for bt in (0,1): Q.append((y,bt,c0,[]))
    for _ in range(40):
        c=list(c0); u=[]
        for i in range(len(G)):
            while c[i] and R.random()<.3: c[i]-=1; u.append(2*i)
        Q.append((R.randrange(S),R.randrange(2),tuple(c),u))
    R.shuffle(Q)
    o,_=p.communicate(f"{2*S+1} {len(L)}\n"+'\n'.join(L)+'\n'+''.join(f"{2*y+bt} {len(u)} {' '.join(map(str,u))}\n" for y,bt,c,u in Q)); o=o.strip().split('\n'); assert len(o)==len(Q),(len(o),len(Q),p.returncode)
    for (y,bt,c,u),l in zip(Q,o):
        w=f(y,bt,c); r=l[0]; assert r in 'WL'; q+=1; Bwin=(r=='W')==bool(bt); tr=w==bool(bt)
        if Bwin: yB+=1; bB+=not tr
        else: yA+=1; bA+=tr
    n+=1
print(f'판 {n} 물음 {q} | B승 답 {yB} 틀림 {bB} | A승 답 {yA} 틀림 {bA}')

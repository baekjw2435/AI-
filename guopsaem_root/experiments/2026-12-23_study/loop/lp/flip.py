"""되돌리면 이기는 판에서, 앞 갈래가 미리 써 버린 단어 1~2개 때문에 답이 뒤집히는(받는 쪽 패) 경우. flip.py 글자들 총초"""
import sys,itertools,time; sys.path[:0]=['.','lp','cross']; from eng import *; from mkq import *
Fm=['면'+a for a in AL]; e=Eng(Fm,'./lp/coreP2',tt=10,opts='LIVE 200000;NOISE 3;SEED 1'); e.sett(1.0); T=float(sys.argv[2]); t0=time.time()
out=collections.defaultdict(list) if 'collections' in globals() else __import__('collections').defaultdict(list)
for y in sys.argv[1]:
    # y에서 닿는 미정 글자 안의 단어만 후보
    seen={y}; st=[y]
    while st:
        z=st.pop()
        for w in WW:
            if z in acc[w] and w not in Fm:
                t=w[-1]
                if t in e.val or t in seen: continue
                seen.add(t); st.append(t)
    cand=[w for w in WW if w not in Fm and any(z in seen for z in acc[w])]
    one=[]; un=[]
    for w in cand:
        if time.time()-t0>T: break
        r=e.ask2(Fm+[w],y)
        if r=='L': one.append(w)
        elif r=='?': un.append(w)
    print(f'{y}: 처음 {e.ask2(Fm,y)} | 닿는 미정 글자 {len(seen)} | 후보 {len(cand)} | 하나 써서 뒤집힘:',' '.join(one),'| 모름',' '.join(un),'%.0f초'%(time.time()-t0),flush=True)
e.p.kill()

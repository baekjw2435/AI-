"""t7.py k 표본 초 : 짝 14개 중 k개만 살린 1단계 판(면을 상대가 받음). 같은 판을 기존 계산기(coreZ69, 진짜 단어로)와 되돌이 묶기(rg8, 살린 짝을 V로)로 푼다"""
import sys,random; sys.path[:0]=['.','lp','cross']; from ringb import *; from concurrent.futures import ThreadPoolExecutor
base=[w for w in E['PRE'].split(',') if w]; b=ring.Board(base); nm=lambda g:b.g[g][0]; gi={w:g for g,ws in enumerate(b.g) for w in ws}; h=b.ix['면']; pr=lambda t:[tuple(gi[w] for w in q.split('→')) for q in t.split()]
O=pr('볕뉘→뉘우춤 춤가락→락면 면쟁→쟁볕 탁급→급사면 탁자볼락→낙생면 틀가락→낙생면 휼방지쟁→쟁봉틀 탁자형→형성면 탁효→효자면 면긍→긍휼 면벨벳→벳탁 면억→억탁 면쟁→쟁봉틀 면대칭→칭탁'); k,ns,secs=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); rnd=random.Random(int(E.get('SEED','1')))
def zt(b2,secs):
    m=len(b2.g); return f"{len(b2.S)} {m}\n"+'\n'.join(f"{len(b2.src[g])} {' '.join(map(str,b2.src[g]))} {b2.to[g]} {b2.cap[g]} {b2.cap[g]}" for g in range(m))+'\n'
def go(back):
    b2=ring.Board(base)
    for i,(g,v) in enumerate(O):
        if i not in back: b2.cap[g]-=1; b2.cap[v]-=1
    P=[O[i] for i in back]; S={h}; ch=True
    # 짝의 앞이 S에서 나가고 뒤가 S로 돌아오게 S를 잡는다. 안 맞는 짝은 진짜 단어로 둔다
    S|={b.to[v] for g,v in P}
    while ch:
        ch=False
        for g,v in list(P):
            if not any(x in S for x in b.src[g]) or b.to[g] in S or any(x in S for x in b.src[v]): P.remove((g,v)); ch=True
        S2={h}|{b.to[v] for g,v in P}
        if S2!=S: S=S2; ch=True
    r=[solve6(b2,S,P,h,1,secs)[0][:52] if P else '짝 없음', solve6(b2,{h},[],h,1,secs)[0][:52]]
    return ' '.join(nm(O[i][0])+'→'+nm(O[i][1]) for i in back),'V로 둔 짝',len(P),'| 묶기:',r[0],'| 그대로(rg8):',r[1]
J=[tuple(sorted(rnd.sample(range(len(O)),k))) for _ in range(ns)] if k<len(O) else [tuple(range(len(O)))]
with ThreadPoolExecutor(int(E.get('J','2'))) as ex:
    for r in ex.map(go,J): print(*r,flush=True)

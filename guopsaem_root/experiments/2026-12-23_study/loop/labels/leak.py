import sys; from clo2 import *; from stat3 import static
a=[max(0,x) for x in AV]; y0=ix['면']; lab,R,why=static(a,y0)
W=[g for g in range(N) if a[g]>0 and lab[last[g]] is not True and any(s in R and lab[s] is None for s in src[g])]; D1=set(W)
live={s for g in W for s in src[g] if s in R and lab[s] is None}|{y0}
print('산 글자',len(live),'산 묶음',len(W),'단어',sum(a[g] for g in W))
key={}
for y in range(NS):
    if lab[y] is True and why[y] and why[y][0]=='나': key.setdefault(why[y][1],[]).append(SL[y])
for w in '둑슨 슨몽 몽둥이춤 꾼둑 못둑 꽝꽝 춤알못 춤꾼 둑지꽝 꽝쇄'.split(): key.setdefault(gi[w],[]).append('씨앗')
print('열쇠 단어',len(key))
for g,z in key.items():
    s=[SL[t] for t in src[g] if t in live]
    if s: print('샘',G[g],a[g],'열쇠 노릇',z,'낼 수 있는 산 글자',s,'줄인 판에 있음',g in D1)
for w in '둑 꾼 슨 몽 춤 못 꽝 십'.split(): print(w,lab[ix[w]],why[ix[w]] and (why[ix[w]][0],G[why[ix[w]][1]][0] if why[ix[w]][0]=='나' else ''), ix[w] in live,[G[g][0] for g in W if last[g]==ix[w]][:12],'|',[G[g][0] for g in W if ix[w] in src[g]][:20])
# 고리만 이름표
for y in range(NS):
    if why[y] and why[y][0]=='고리만': print('고리만',SL[y],lab[y],[ (G[g],[SL[t] for t in src[g]]) for g in LOOP[y] if a[g]>0][:4],end=' ')

"""1단계 선택권 상수판에서 첫 단어가 하나도 없을 때(면=패 상수)와 '면=패'라고 놓았을 때 남는 작은 판(N판)의 크기"""
import sys; sys.path[:0]=['lp','cross']; from exp import *
Sy,ix,g,A=board(); val={'면':'L'}; ex=collections.defaultdict(list)
for k,L in g:
    for i in k[0]: ex[Sy[i]].append((Sy[k[1]],L))
ch=True
while ch:
    ch=False
    for s in Sy:
        if s in val: continue
        if any(val.get(t)=='L' for t,L in ex[s]): val[s]='W'; ch=True
        elif all(val.get(t)=='W' for t,L in ex[s]): val[s]='L'; ch=True
un=[s for s in Sy if s not in val]; print('면=패이면: 승',''.join(s for s in val if val[s]=='W'),'| 패',''.join(s for s in val if val[s]=='L'),'| 미정',len(un),''.join(un))
n=0
for s in un:
    e=[(t,L) for t,L in ex[s] if t in un]; n+=sum(len(L) for t,L in e); print(' ',s,'→',' '.join('/'.join(L) for t,L in e))
print('미정 글자 사이 단어',n)

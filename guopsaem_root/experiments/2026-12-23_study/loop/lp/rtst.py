import sys; sys.path[:0]=['lp']; from role import *
# 시험: 다섯 단어를 더 쓴 판의 B 승 자리들을 막음과 함께 풀고 보통 검사기로 확인
F=['팡청현','궐획','덕현','덕산현','균현']; R=Role('팡궐',['균락'],used0=NM+G+F); Q=[]
for u,y,b in [(['늠름'],'름',0),(['첩첩'],'첩',0),([],'덕',1),([],'균',1),(['늠름','늠쩍'],'쩍',1),([],'탁',0),([],'틀',0)]:
    r=R.ask(u,y,b,6); print(u,y,b,r,'%.1f초'%R.sec,flush=True)
    if r=='B': Q.append((R.id(),u,y,b))
R.save('lp/rt',Q)

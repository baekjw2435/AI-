# 진짜 단어 몇 개만 남긴 작은 판에서 조건 없는 주장의 반례를 찾는다
import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'lp'); from red10 import *
from functools import lru_cache
def val(s,ws):
    ws=tuple(sorted(ws))
    @lru_cache(None)
    def v(s,m): return any(s in SRC[ws[i]] and not v(ws[i][-1],m^(1<<i)) for i in range(len(ws)) if m>>i&1)
    return v(s,(1<<len(ws))-1)
def path(a,b,par,avoid=()): # a에서 b까지 par(1 홀,0 짝) 수
    pr={(a,0):None}; q=[(a,0)]
    for x in q:
        s,p=x
        for w in out[s]:
            if w in avoid: continue
            y=(w[-1],p^1)
            if y in pr: continue
            pr[y]=(x,w); q.append(y)
    y=(b,par); r=[]
    if y not in pr: return None
    while pr[y]: y,w=pr[y]; r.append(w)
    return r[::-1] if len(set(r))==len(r) else None
for x,base,y,zs in [('팡',['팡팡','팡청현'],'현',['궤팡','앙팡','뜰팡','뜩팡']),('꽝',['꽝꽝','꽝쇄'],'쇄',['학산꽝','둑지꽝','푼체꽝','또꼬냥꽝','멩꽝','꿍꽝']),('몽',['몽글락','몽둥이춤','춤가락'],'락',['현몽','홍몽','춘몽','멸몽','객몽','격몽','향몽'])]:
    for z in zs:
        for par in (1,0):
            p=path(y,z[0],par,set(base)|{z}) if y!=z[0] else []
            if p is None: print(x,z,'길 없음',par); continue
            ws=base+p+[z]
            if len(set(ws))<len(ws) or len(ws)>18: continue
            print(x,'=',"LW"[val(x,ws)],'짝홀',par,' '.join(ws))
# 둑 전체 꼴
base='둑슨 슨몽 둑지꽝 몽글락 몽꾼 몽둥이춤 춤가락 춤꾼 꾼둑 꽝꽝 꽝쇄'.split()
for y,z in [('락','현몽'),('락','홍몽'),('쇄','홍대둑'),('쇄','학산꽝'),('락','홍대둑'),('락','학산꽝')]:
    for par in (0,1):
        p=path(y,z[0],par,set(base)|{z}); ws=base+(p or [])+[z]
        if p and len(ws)<=18: print('둑','=',"LW"[val('둑',ws)],'짝홀',par,' '.join(ws[11:]))
print('둑 기본',val('둑',base))

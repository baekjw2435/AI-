"""고리가 타서 면이 '승'으로 바뀐 뒤의 판: 닫힘(면=승)으로 정해지지 않는 뼈대"""
import sys; sys.path[:0]=['lp','cross']; from skel import *
def show(burn,y,path=()):
    used=set(G)|set(FW)|set(burn)|set(path); v,ex=clo2(used,{'면':'W'}); 
    if v.get(y): print('==',burn,y,'닫힘으로',v[y],[w for w in ex[y] if v.get(w[-1])=='L'][:5]); return
    R=reach(v,ex,y); ws={w for s in R for w in ex[s] if v.get(w[-1]) is None}; lp=[s for s in R if any(w[-1]==s for w in ex[s])]
    print('==',burn,y,'미정 글자',len(R),'단어',len(ws),'고리 글자',len(lp),'패',''.join(s for s in v if v[s]=='L')); print('   ',y,'출구',' '.join(w for w in ex[y] if v.get(w[-1]) is None))
    return R,ex,v,ws
for S,b,y,pa in (('사포구름',['늠름'],'름',['쇄쇄','쇄겅','겅겅','겅뚱','뚱뚱','뚱그스름']),('역첩',['첩첩'],'첩',['쇄쇄','쇄겅','겅겅','겅뚱','뚱보균','균탁','탁객','객첩']),('회객',['객객'],'객',['쇄쇄','쇄겅','겅겅','겅뚱','뚱보균','균탁','탁객']),('벚',['욱욱'],'욱',['잎자욱'])):
    print(S); r=show(b,y,pa)
    if r and S=='사포구름':
        R,ex,v,ws=r
        for s in sorted(R): print('  ',s,' '.join(w for w in ex[s] if v.get(w[-1]) is None)[:150])

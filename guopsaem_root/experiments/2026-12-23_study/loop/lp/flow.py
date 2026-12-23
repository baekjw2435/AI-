"""고정 표시(산 고리=승 + 닫힘 + 작은 순환)에서, 승 글자 y마다 좋은 출구 d(y)=패 글자로 가는 단어 수, 들어오는 횟수 in(y)=패 글자에서 y로 가는 단어 수. d<in 이면 '모자란 글자'."""
import sys; sys.path[:0]=['lp','cross']; from acc import *
def flow(U0,us=()):
    e=EV(U0,'0'); v=e(us); u2=set(U0)|set(us); al=[w for w in W if w not in u2]; L={y for y in Sy if v[y]=='L'}; d=collections.Counter(); inn=collections.Counter(); 
    lp={y for y in Sy if sum(w[-1]==y and y in acc[w] for w in al)%2}
    for w in al:
        for y in acc[w]:
            if v[y]=='W' and w[-1] in L: d[y]+=1
        if v[w[-1]]=='W' and any(s in L for s in acc[w]): inn[w[-1]]+=1
    return v,L,d,inn,lp,al
if __name__=='__main__':
    for nm,U0 in (('k형',NM+G+['꾼둑꾼둑']),('a형',NM+G)):
        v,L,d,inn,lp,al=flow(U0); We=[y for y in Sy if v[y]=='W' and inn[y]]; df=[y for y in We if d[y]<inn[y]]
        end={y for y in We if any(not [w for w in al if z in acc[w]] for z in {w[-1] for w in al if y in acc[w]})}
        print(nm,'패 글자',len(L),'| 상대가 넘길 수 있는 승 글자',len(We),'| 모자란 글자',len(df),'그중 끝내는 단어 있음',len(set(df)&end),'고리로 버팀',len([y for y in df if y in lp]))
        print('   진짜 모자란(끝내는 단어도 없음):',' '.join(f"{y}{'°' if y in lp else ''}{d[y]}/{inn[y]}" for y in df if y not in end))

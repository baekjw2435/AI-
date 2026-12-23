"""문을 막 지난 뒤(꾼둑 둑슨 슨몽만 쓰임, 가정 없음), 첫 단어 S만 남은 판에서 '면=패'가 안전한 동안의 뼈대. y를 받은 쪽."""
import sys,functools; sys.path[:0]=['lp','cross']; from skel import *
sys.setrecursionlimit(100000)
class Safe:
    def __init__(s,S,used):
        s.S=S; us=set(used)|set(FW); s.v,s.ex=clo2(us,{'면':'L'}); v=s.v; s.E={x:[w for w in s.ex[x] if v.get(w[-1]) is None] for x in Sy if v.get(x) is None}; s.RS={}
        for x in s.E:
            R=[x]
            for a in R:
                for w in s.E[a]:
                    if w[-1] not in R: R.append(w[-1])
            s.RS[x]=(R,{w for a in R for w in s.E[a]})
        s.s0,s.me={'벚':('잎',1),'사포구름':('름',0),'역첩':('첩',0),'회객':('객',0)}[S]; s.mv={}; s.ms={}; s.mp={}; s.n=0
    def V(s,x,r):
        if s.v.get(x): return s.v[x]=='W'
        r=frozenset(w for w in r if w in s.RS[x][1]); k=(x,r)
        if k in s.mv: return s.mv[k]
        a=False
        for w in s.E[x]:
            if w not in r and not s.V(w[-1],r|{w}): a=True; break
        s.mv[k]=a; return a
    def safe(s,r):
        w=s.V(s.s0,r); return (not w) if s.me else w
    def P(s,x,mine,r):
        """mine: 지금 둘 사람이 '이기려는 쪽'인가. 큰 판으로 가면 실패로 친다."""
        T=s.RS[x][1]|s.RS[s.s0][1]; r=frozenset(w for w in r if w in T); k=(x,mine,r)
        if k in s.mp: return s.mp[k]
        s.n+=1; a=not mine
        for w in s.E[x]:
            if w in r: continue
            r2=r|{w}; t=w[-1]
            if not s.safe(r2): z=False
            elif s.v.get(t): z=(s.v[t]=='W')==(not mine)
            else: z=s.P(t,not mine,r2)
            if mine and z: a=True; break
            if not mine and not z: a=False; break
        s.mp[k]=a; return a
if __name__=='__main__':
    D=['꾼둑','둑슨','슨몽']
    for S in ('벚','사포구름','역첩','회객'):
        q=Safe(S,D); print('면'+S,'미정 글자',len(q.E),'|',' '.join(f"{y}:{len(q.RS[y][0])}자{len(q.RS[y][1])}단어" for y in '긍겅쟁억혜꽝몽' if y in q.E),'| 정해짐',' '.join(y+q.v[y] for y in '긍겅쟁억혜꽝몽꾼둑춤못' if y in q.v))

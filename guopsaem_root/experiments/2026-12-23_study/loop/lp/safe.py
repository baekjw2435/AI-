"""보호 고리 놀이: 첫 단어 S만 남음. 뼈대 상태 r에서 '면S가 지는 수'(안전)인 동안만 상수가 맞다. 안전이 깨지면 '큰 판'(모름)이고 B에게 불리하게 친다.
P(y,B차례?,r): 큰 판으로 가지 않고 B가 이길 수 있나. Q: 큰 판으로 가지 않고 A가 이길 수 있나."""
import sys,functools; sys.path[:0]=['lp','cross']; from ring import *
SS={'벚':('잎',1),'사포구름':('름',0),'역첩':('첩',0),'회객':('객',0)}
def make(S):
    s0,me=SS[S]; RR=set(RS[s0])
    @functools.lru_cache(None)
    def safe(r): w=V2(s0,r); return (not w) if me else w   # 면을 받은 쪽이 S를 내면 지는가
    @functools.lru_cache(None)
    def P(y,who,r,good):  # good=1: B가 큰 판 없이 이기나, 0: A가 큰 판 없이 이기나
        me_=who==good; res=False
        for w in E[y]:
            if w in r: continue
            r2=r|{w}; t=w[-1]
            if not safe(frozenset(x for x in r2 if x in RR)): x=False      # 큰 판: 확실하지 않음
            elif v.get(t): x=(v[t]=='W')==((1-who)==good)
            else: x=P(t,1-who,frozenset(z for z in r2 if z in RS[t] or z in RR),good)
            if me_ and x: return True
            if not me_ and not x: return False
        return not me_
    return safe,P
if __name__=='__main__':
    for S in SS:
        safe,P=make(S); o=[]
        for y in '쇄겅뚱름균탁객첩섭꽂룩잎욱':
            t=''
            for who in (1,0): b=P(y,who,frozenset(),1); a=P(y,who,frozenset(),0); t+='B' if b else 'A' if a else '?'
            o.append(y+t)
        print('면'+S,'처음 안전',safe(frozenset()),'| 글자(B가 받음, A가 받음):',' '.join(o),flush=True)

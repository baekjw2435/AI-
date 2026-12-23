"""a판의 뼈대를 정확히 센다. 2막: 첫 단어가 하나도 없음(면=패가 정확히 참). 어느 뼈대 단어들이 쓰이면 '면S'가 이기는 수가 되는가."""
import sys,functools,itertools; sys.path[:0]=['lp','cross']; from skel import *
used=set(G)|set(FW); v,ex=clo2(used,{'면':'L'})
E={s:[w for w in ex[s] if v.get(w[-1]) is None] for s in Sy if v.get(s) is None}
def comp(y):
    R=[y]; 
    for s in R:
        for w in E[s]:
            if w[-1] not in R: R.append(w[-1])
    return R
sys.setrecursionlimit(10000)
@functools.lru_cache(None)
def V(s,u):
    """s를 받은 쪽이 이기나. u: 쓰인 뼈대 단어. (닿지 않는 단어는 미리 지운다)"""
    for w in E[s]:
        if w not in u and not V2(w[-1],u|{w}): return True
    return False
def V2(s,u):
    if v.get(s): return v[s]=='W'
    R=RS[s]; return V(s,frozenset(w for w in u if w in R))
RS={s:{w for t in comp(s) for w in E[t]} for s in E}
if __name__=='__main__':
    print('미정 글자 전체',len(E)); print('잎',ex['잎'][:12],'| 미정 출구',E.get('잎'),'| 닿는 글자',''.join(comp('잎')),len(RS['잎']))
    for s in '쇄겅뚱름균탁객첩섭꽂땜촉뿍톤팡룩눅잎': print(s,'승' if V2(s,frozenset()) else '패',end='  ')
    print(); print('면벚(→벚꽃잎) 뒤 둔 쪽이 잎:', '승' if V2('잎',frozenset()) else '패','| 면사포구름 받은 쪽 름:','승' if V2('름',frozenset()) else '패','| 역첩:','승' if V2('첩',frozenset()) else '패','| 회객:','승' if V2('객',frozenset()) else '패')
    # 첫 단어 S가 뒤집히는 가장 작은 쓰인 단어 모음
    for S,s,want in (('벚','잎',True),('사포구름','름',False),('역첩','첩',False),('회객','객',False)):
        ws=sorted(RS[s]); out=[]
        for k in range(0,4):
            for c in itertools.combinations(ws,k):
                if any(set(o)<=set(c) for o in out): continue
                if V2(s,frozenset(c))==want: out.append(c)
        print('면'+S,'가 이기는 수가 되는 최소 모음(3개까지)',len(out),[' '.join(c) for c in out[:14]])

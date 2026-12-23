"""a판에서 '면=패'를 놓았을 때 남는 뼈대"""
import sys; sys.path[:0]=['lp','cross']; from acore import *
def clo2(used,fix):
    al=[w for w in W if w not in used]; ex={s:[w for w in al if s in acc[w]] for s in Sy}; val=dict(fix); ch=True
    while ch:
        ch=False
        for s in Sy:
            if s in val: continue
            if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'; ch=True
            elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; ch=True
    return val,ex
if __name__=='__main__':
    used=set(G)|set(FW); v,ex=clo2(used,{'면':'L'}); y=sys.argv[1] if len(sys.argv)>1 else '쇄'; print('쇄',v.get('쇄'),'몽',v.get('몽'),'잎',v.get('잎'),'객',v.get('객'),'첩',v.get('첩'),'름',v.get('름'),'벚',v.get('벚')); R=reach(v,ex,y); print('미정 글자',len(R),'단어',len({w for s in R for w in ex[s] if v.get(w[-1]) is None}))
    seen=[y]; q=[y]
    while q:
        s=q.pop(0); print(s,':',' '.join(w for w in ex[s] if v.get(w[-1]) is None))
        for w in ex[s]:
            if v.get(w[-1]) is None and w[-1] not in seen: seen.append(w[-1]); q.append(w[-1])

"""춤알못 길 뒤(꾼=승 상수, 둑=패, 꽝=죽음)에서 첫 단어 S만 남긴 판의 뼈대: 닫힘으로 정해지지 않는 글자와 단어"""
import sys; sys.path[:0]=['lp','cross']; from eo import W,Sy,acc,du,collections
G=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','꽝꽝','춤알못','못둑']; FW=[w for w in W if w[0]=='면']
def clo(used):
    al=[w for w in W if w not in used]; ex={s:[w for w in al if s in acc[w]] for s in Sy}; val={}; ch=True
    while ch:
        ch=False
        for s in Sy:
            if s in val: continue
            if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'; ch=True
            elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; ch=True
    return val,ex
def reach(val,ex,y):
    R={y}; q=[y]
    while q:
        for w in ex[q.pop()]:
            t=w[-1]
            if t not in val and t not in R: R.add(t); q.append(t)
    return R
if __name__=='__main__':
    for S in sys.argv[1:]:
        used=set(G)|{w for w in FW if w[1:]!=S}; v,ex=clo(used); R=reach(v,ex,'쇄'); print('==',S,'면',v.get('면'),'쇄',v.get('쇄'),'몽',v.get('몽'),'미정 글자',len(R),'단어',len({w for s in R for w in ex[s] if v.get(w[-1])!='W'}),'패 글자',''.join(s for s in v if v[s]=='L'))
        if S==sys.argv[1]:
            for s in sorted(R,key=lambda s:len({w[-1] for w in ex[s] if v.get(w[-1])!='W'}))[:45]:
                o=collections.OrderedDict(); [o.setdefault(w[-1],[]).append(w) for w in ex[s] if v.get(w[-1])!='W']; print('  ',s,' '.join(t+(str(len(q)) if len(q)>1 else '') for t,q in o.items()))

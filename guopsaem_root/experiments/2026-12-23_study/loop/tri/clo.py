"""선택권 상수(받은 쪽 승)를 넣고 1단계 판을 줄인다. 상수 판정은 그 판에서 남은 단어로 되풀이."""
import sys; sys.path.insert(0,'cross'); from rf import *
W=open('dict.txt').read().split()
def closure(st,y0,maxent=99,force={},ban=''):
    Sy={w[-1] for w in W}|{'면'}; ex={s:[w for w in st if w[0]==s or w[0]==du(s)] for s in Sy}; val=dict(force); G={}
    while True:
        A={w for w in st if val.get(w[-1])!='W' and any(s not in val for s in Sy if s==w[0] or du(s)==w[0])}
        R={y0}; q=[y0]
        for s in q:
            if s in val: continue
            for w in ex[s]:
                if w in A and w[-1] not in R: R.add(w[-1]); q.append(w[-1])
        A={w for w in A if any((s==w[0] or du(s)==w[0]) and s in R for s in R)}
        n=len(val)
        for s in R|{'몽','락','춤','셸'}:
            if s in val or s==y0: continue
            if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'
            elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'
        if len(val)>n: continue
        c=[]
        for s in R:
            if s in val or s==y0 or s in ban: continue
            lo=[w for w in ex[s] if w[-1]==s]; ot={w[-1] for w in ex[s] if w[-1]!=s and val.get(w[-1])!='W'}
            if len(lo)==1 and lo[0][0]==s:
                e=sum(1 for w in A if w[-1]==s and w!=lo[0])
                if len(ot)<=1 and e<=maxent: c.append((e,s))
                elif e<=1: c.append((e,s))
        if not c: return val,A,R,G
        e,s=min(c); val[s]='W'; G[s]=e

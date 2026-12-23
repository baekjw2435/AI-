"""1단계 판(진짜 상수만 + 꽝=승·꾼=승·둑=패)과 선택권 상수판에서, 전용 왕복 짝(a:s→t, b:t→s)과 전용 고리 짝을 지우면 얼마나 줄어드는가"""
import sys,collections; sys.path[:0]=['.','cross','tri']; from clo import closure; from rf import du
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; FW=[w for w in W if w[0]=='면' and w not in M]
def shrink(A,y0,val,pairs=True):
    A=set(A); val=dict(val); np=0
    while True:
        Sy={w[-1] for w in A}|{y0}; S={w:[s for s in Sy if s not in val and (w[0]==s or w[0]==du(s))] for w in A}
        R={y0}; q=[y0]; out=collections.defaultdict(list)
        for w in A:
            for s in S[w]: out[s].append(w)
        for s in q:
            for w in out[s]:
                if w[-1] not in R and w[-1] not in val: R.add(w[-1]); q.append(w[-1])
        A={w for w in A if any(s in R for s in S[w])}; S={w:[s for s in S[w] if s in R] for w in A}; out=collections.defaultdict(list); n=len(val)
        for w in A:
            for s in S[w]: out[s].append(w)
        for s in R:
            if any(val.get(w[-1])=='L' for w in out[s]): val[s]='W'
            elif all(val.get(w[-1])=='W' for w in out[s]): val[s]='L'
        if y0 in val: return A,val,np,R
        if len(val)>n: A={w for w in A if val.get(w[-1])!='W'}; continue
        if not pairs: return A,val,np,R
        G=collections.defaultdict(list)
        for w in A:
            if len(S[w])==1: G[S[w][0],w[-1]].append(w)
        ch=0
        for (s,t),L in list(G.items()):
            if s==t:
                k=len(L)//2*2
                for w in L[:k]: A.discard(w)
                ch+=k
            elif s<t and (t,s) in G:
                k=min(len(L),len(G[t,s]))
                for w in L[:k]+G[t,s][:k]: A.discard(w)
                ch+=2*k
        np+=ch
        if not ch: return A,val,np,R
if __name__=='__main__':
    for keep in (['회객','역첩'],[w[1:] for w in FW]):
        st=[w for w in W if w not in M|{'꾼둑','둑슨'} and (w[0]!='면' or w[1:] in keep)]
        for nm,base in (('진짜 상수',{'꾼':'W','둑':'L'}),('선택권 상수',None)):
            if base is None: val,A0,R0,G=closure(st,'면',99,{'꾼':'W','둑':'L'},ban='쩍')
            else: val,A0=base,st
            for p in (False,True):
                A,v,np,R=shrink(A0,'면',val,p); print(len(keep),nm,'짝 지우기' if p else '그대로','단어',len(A),'글자',len(R),'지운 단어',np,v.get('면'))

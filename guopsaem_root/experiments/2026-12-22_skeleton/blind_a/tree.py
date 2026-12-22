# static proof tree printer (independent python version). rank-ordered retrograde with loop parity
from base import *
import sys
SY=sorted(set(w[-1] for w in W)|{'면'}|set(w[0] for w in W))
OUT={x:out(x) for x in SY}
def stat(U):
    st={};why={}
    rk=0
    while True:
        ch={}
        for x in SY:
            if x in st: continue
            q=[w for w in OUT[x] if w not in U]
            L=[w for w in q if st.get(w[-1],'?')[0]=='L']
            if L: ch[x]=('W',rk,min(L,key=lambda w:(st[w[-1]][1],w))); continue
            loops=[w for w in q if w[-1]==x]; o=[w for w in q if w[-1]!=x]
            if all(st.get(w[-1],'?')[0]=='W' for w in o):
                ch[x]=('W',rk,loops[0]) if len(loops)%2 else ('L',rk,None)
        if not ch: return st
        st.update(ch); rk+=1
def tree(x,U,d=0,seen=None):
    st=stat(U); s=st.get(x)
    if s is None: print('  '*d+x,'undecided'); return
    if s[0]=='W':
        w=s[2]; print('  '*d+f'[{x}] W plays {w}'); tree(w[-1],U|{w},d+1)
    else:
        q=[w for w in OUT[x] if w not in U]
        print('  '*d+f'({x}) L replies: {len(q)}')
        for w in q: print('  '*d+' -',w); tree(w[-1],U|{w},d+1)
if __name__=='__main__':
    seq=sys.argv[1].split(','); x='면';U=set()
    for w in seq: assert w in OUT[x] and w not in U; U.add(w); x=w[-1]
    st=stat(U); print({k:v for k,v in st.items()} if len(st)<60 else len(st)); tree(x,frozenset(U))

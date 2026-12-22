from g import *
Sall=set(End)|set(B)|{'면'}
def closure(used,verbose=False):
    """permanent retrograde: status W/L with word sets; returns dict status, reason"""
    st={};why={};order=[]
    mv={s:[w for w in moves(s) if w not in used] for s in Sall}
    ch=True
    while ch:
        ch=False
        for s in Sall:
            if s in st: continue
            k=[w for w in mv[s] if st.get(w[-1])=='L']
            if k: st[s]='W';why[s]=k;order.append(s);ch=True;continue
            if all(st.get(w[-1])=='W' for w in mv[s]): st[s]='L';why[s]=mv[s];order.append(s);ch=True
    return st,why,order,mv
def rest(used,s):
    st,why,order,mv=closure(used)
    seen={s};q=[s];words=set()
    if s in st: return st,why,order,mv,set(),set()
    while q:
        x=q.pop()
        for w in mv[x]:
            y=w[-1]
            if y in st: continue
            words.add(w)
            if y not in seen: seen.add(y);q.append(y)
    return st,why,order,mv,seen,words
if __name__=='__main__':
    print({s:moves(s) for s in ['넬','슨','벚']})
    for first in ['면플란넬','면후란넬']:
        used={first,moves('넬')[0],moves('슨')[0]}
        st,why,order,mv,seen,words=rest(used,'몽')
        print(first,used,'몽',st.get('몽'),len(st),collections.Counter(st.values()),'remaining syll',len(seen),'words',len(words))
        for s in order: print(' ',s,st[s],why[s][:6])
    for s in ['면']:
        for w in moves('면'):
            st,why,order,mv,seen,words=rest({w},w[-1])
            print(w,len(st),st.get(w[-1]),len(seen),len(words),order)

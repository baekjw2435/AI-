import collections
def cascade2(words,start,starts,log=None):
    """words: dict id->(first,last). Outcome-preserving deletion for a game begun at `start`; returns (status of start or None, alive, st)"""
    al=set(words); syl={start}|{w[1] for w in words.values()}
    can=lambda s,i: words[i][0] in starts(s)
    M={s:{i for i in al if can(s,i)} for s in syl}; src={i:[s for s in syl if i in M[s]] for i in al}
    st={}
    def note(*a):
        if log is not None: log.append(a)
    while True:
        ch=False
        inn={s:set() for s in syl}
        for i in al: inn[words[i][1]].add(i)
        for s in syl:
            if s in st: continue
            m=M[s]&al
            w=[i for i in m if st.get(words[i][1])=='L']
            if w: st[s]='W'; note('W',s,'by',w[0]); ch=True; continue
            if not m: st[s]='L'; note('L',s,'all exits lose or none'); ch=True; continue
            # loop l at s playable from s only, returning to s
            lp=[i for i in m if words[i][1]==s and src[i]==[s]]
            if len(lp)==1:
                if m=={lp[0]}: st[s]='W'; note('W',s,'loop only',lp[0]); ch=True; continue
                o=inn[s]-{lp[0]}
                if (s==start and not o) or (s!=start and len(o)==1): st[s]='W'; note('W',s,'steal loop',lp[0],'only other in-word',list(o)); ch=True; continue
        if start in st: return st[start],al,st
        # delete words into W syllables, words playable only from decided / unreachable syllables
        d={i for i in al if st.get(words[i][1])=='W'}
        d|={i for i in al if st.get(words[i][1])!='L' and all(s in st or (s!=start and not (inn[s]-{i})) for s in src[i])}
        if d: al-=d; ch=True; note('del',len(d))
        if not ch: return None,al,st

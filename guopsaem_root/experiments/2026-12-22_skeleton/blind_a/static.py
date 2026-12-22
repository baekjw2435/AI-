from base import *
assert len(set(W))==2280
print('nonNFC',[w for w in W if unicodedata.normalize('NFC',w)!=w][:5],'len1',[w for w in W if len(w)<2])
syl=set(w[-1] for w in W)|{'면'}
syl|=set(w[0] for w in W)
st={}
rank=0
while True:
    ch={}
    for x in syl:
        if x in st: continue
        o=out(x)
        if any(st.get(w[-1],('',))[0]=='L' for w in o): ch[x]=('W',rank)
        elif all(st.get(w[-1],('',))[0]=='W' for w in o): ch[x]=('L',rank)
    if not ch: break
    # process: L and W at the same round
    st.update(ch); rank+=1
    print(rank,collections.Counter(v[0] for v in ch.values()))
core=[x for x in syl if x not in st]
print('syl',len(syl),'core',len(core),''.join(sorted(core)))
cw=[w for w in W if w[-1] in core and any(w in out(x) for x in core)]
print('core words',len(cw))
if __name__=='__main__':
  for x in sorted(core):
    o=[w for w in out(x) if w[-1] in core]
    print(x,conv(x) or '',len(o),' '.join(o[:40]))

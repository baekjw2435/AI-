"""upper bound when B never plays a loop word (w: y->y); consumption ignored, so 'no' is a proof for loop-free B lines."""
from facts2 import *; from dead2 import reduce
def closure(W,label):
    by={}
    for w in W: by.setdefault(w[0],[]).append(w)
    S={w[-1] for w in W}|{'면'}; out={s:[w for a in {s,conv(s)} for w in by.get(a,())] for s in S}; ret=set()
    while True:
        new={y for y in out if y!='면' and y not in ret and any(w[-1]=='면' or (w[-1]!=y and all(z[-1] in ret or z[-1]=='면' for z in out[w[-1]])) for w in out[y])}
        if not new: break
        ret|=new
    print(label,len(ret),'/',len(S)-1,'못 되돌림:',[w for w in W if w[0]=='면' and w[-1] not in ret],'되돌림:',[w for w in W if w[0]=='면' and w[-1] in ret])
W=reduce(F,'면')[1]; closure(W,'처음'); closure(F,'줄이지 않은 사전')
closure([w for w in W if w not in '면억 억지꾼 꾼둑 둑슨 슨몽 몽탄면'.split()],'꾼 길(둑슨·슨몽)을 쓴 뒤')
# the lines themselves, by raw rules on the full list
R=dict(x.split(':') for x in '긍:긍휼 혜:혜휼 쟁:쟁기꾼 억:억지꾼 험:험담꾼 객:객꾼 착:착즙 청:청기면 넬:넬슨 둑:둑슨 몽:몽탄면 형:형성면'.split())
def walk(x):
    st=[((x,),x[-1])]; L=[]
    while st:
        h,y=st.pop(); r=R[y]; assert r in play(y,h); h2=h+(r,)
        if r[-1]=='면': L.append(' '.join(h2)); continue
        A=play(r[-1],h2); assert A
        for z in A: st.append((h2+(z,),z[-1]))
    return L
for x in '면착 면억 면쟁 면접시험 면회객 면긍 면혜 면플란넬'.split(): print(x,walk(x))

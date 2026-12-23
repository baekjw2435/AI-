"""고리 정리의 힘: 1단계(문 지난 뒤)·0단계 진짜 판의 처음과 무작위 자리에서 정해지는 글자 수를 옛 닫힘과 비교"""
import sys,random,collections,time; sys.path[:0]=['.','cross']; from rf import du
W=open('dict.txt').read().split(); Sy=sorted({w[-1] for w in W}|{'면'}); ix={s:i for i,s in enumerate(Sy)}
acc=[[ix[s] for s in Sy if s==w[0] or du(s)==w[0]] for w in W]; to=[ix[w[-1]] for w in W]; OUT=[[] for _ in Sy]; IN=[[] for _ in Sy]
for i,w in enumerate(W):
    for s in acc[i]: OUT[s].append(i)
    IN[to[i]].append(i)
def reach(al,C,y):
    R={y}; q=[y]
    for s in q:
        if s in C and s!=y: continue
        for i in OUT[s]:
            if al[i] and to[i] not in R: R.add(to[i]); q.append(to[i])
    return R
def clo(al,GS,unk,base=None):
    val={s:'W' for s in GS if s!=unk}; cnt=[0]*len(Sy); q=[]
    for s in range(len(Sy)):
        cnt[s]=sum(al[i] for i in OUT[s])
        if s!=unk and s not in val and cnt[s]==0: val[s]='L'; q.append(s)
    q+= [s for s in GS if s!=unk]
    while q:
        t=q.pop()
        if val[t]=='W':
            for i in IN[t]:
                if al[i]:
                    for s in acc[i]:
                        cnt[s]-=1
                        if cnt[s]==0 and s!=unk and s not in val: val[s]='L'; q.append(s)
        else:
            for i in IN[t]:
                if al[i]:
                    for s in acc[i]:
                        if s!=unk and s not in val: val[s]='W'; q.append(s)
    return val
def leak(al,GS,s,h,R):
    C=clo(al,GS,s); T=[to[i] for i in OUT[s] if al[i] and i!=h]
    B={t for t in T if t not in C}; A=set(); 
    if s in B: return True
    qb=list(B); qa=[]
    while qb or qa:
        if qb:
            b=qb.pop()
            for i in OUT[b]:
                if al[i]:
                    t=to[i]
                    if t!=s and t not in C and t not in A: A.add(t); qa.append(t)
        else:
            a=qa.pop()
            for i in OUT[a]:
                if al[i]:
                    t=to[i]
                    if t==s: return True
                    if t not in C and t not in B: B.add(t); qb.append(t)
    return False
def loops(al): # 전용 고리
    H={}
    for i,w in enumerate(W):
        if al[i] and to[i] in acc[i]:
            H.setdefault(to[i],[]).append(i)
    return H
def strat(al,y):
    GS=set(); 
    while True:
        val=clo(al,GS,None); R=reach(al,val,y); H=loops(al); add=False
        for s,L in H.items():
            if s in val or s not in R or len(L)!=1 or any(x in R and x!=s and x not in val for x in acc[L[0]]): continue
            if not leak(al,GS,s,L[0],R): GS.add(s); add=True; break
        if not add: return GS,val,R
if __name__=='__main__':
    random.seed(int(sys.argv[1])); T=float(sys.argv[2]); end=time.time()+T; mode=sys.argv[3]
    B0={w for w in W if w in ('꾼둑','둑슨','슨몽')} if mode=='1' else set(); 
    if mode=='1m': B0={w for w in W if w[-1]=='몽'}|{'꾼둑','둑슨'}
    st=collections.defaultdict(lambda:[0,0,0,0,0])
    while time.time()<end:
        tgt=random.choice([0,20,40,80,120,160]); u=[]; us=set(B0); y='면'
        while len(u)<tgt:
            o=[w for w in (W[i] for i in OUT[ix[y]]) if w not in us and w[-1] not in '꾼둑꽝']
            if not o: break
            w=random.choice(o); u.append(w); us.add(w); y=w[-1]
        al=[w not in us for w in W]; yy=ix['면']; v0=clo(al,set(),None); R0=reach(al,v0,yy); GS,v1,R1=strat(al,yy); z=st[tgt]; z[0]+=1; z[1]+=len([s for s in R0 if s not in v0]); z[2]+=len([s for s in R1 if s not in v1]); z[3]+=len(GS); z[4]+=len([s for s in loops(al) if s in R0 and s not in v0])
        if tgt==0 and z[0]==1: print('처음 GS',''.join(Sy[s] for s in GS))
    for t in sorted(st): z=st[t]; print(mode,'쓴 단어',t,'자리',z[0],'| 안 정해진 글자: 옛 닫힘 %.0f → 고리 정리 %.0f'%(z[1]/z[0],z[2]/z[0]),'| 고리 남은 글자 %.0f 가운데 정리로 승 %.0f'%(z[4]/z[0],z[3]/z[0]))

"""two.py x 1 증명서 0 도는이름 바탕 : 두 세계 정리로 ~꽝을 잰다. 증명의 지는 자리 가운데 ~꽝을 낼 수 있는 곳마다
 v1 = 꽝쇄만 쓴 뒤의 쇄(~꽝이 없는 사전), v2 = 꽝꽝 꽝쇄를 쓴 뒤의 쇄(~꽝을 낼 수 있는 글자로 끝나는 단어까지 없는 사전)를 도는 묶음에서 찾는다. 꽝 = W <=> v1=L 또는 v2=W"""
import sys,struct,mmap,os
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
big=sys.argv[5]; pf=parse(cert0); K7=[w for w in '멩꽝 푼체꽝 학산꽝 꿍꽝 꿍꽝꿍꽝 또꼬냥꽝 또꼬망꽝'.split()]; k7={gi[w] for w in K7}; dj=gi['둑지꽝']; kk,ks=gi['꽝꽝'],gi['꽝쇄']
av=cap.copy()
for g in pf.pre: av[g]-=1
cnt={g:sum(gi[w]==g for w in K7) for g in k7}; P('막힌 ~꽝 수',cnt,[int(av[g]) for g in k7])
KY={y for g in k7|{dj} for y in src[g]}; P('글자',[SL[y] for y in KY]); XG=[g for g in range(len(B.g)) if B.ix[B.g[g][0][-1]] in KY]; P('없앨 묶음',len(XG))
fd=os.open(f'/dev/shm/{big}.lib',os.O_RDONLY); m=mmap.mmap(fd,0,prot=mmap.PROT_READ); e=64+4*struct.unpack('<Q',m[0:8])[0]; o=64; H=struct.Struct('<3I'); sy=B.ix['쇄']; T=([],[])
while o<e:
    i,yr,k=H.unpack_from(m,o)
    if yr&0xffff==sy: T[yr>>16].append(np.frombuffer(m,dtype='<u4',count=k,offset=o+12).copy())
    o+=12+4*k
P('쇄 상자 L',len(T[0]),'W',len(T[1]))
def pack(L):
    n=max(map(len,L)) if L else 1; a=np.zeros((len(L),n),dtype=np.int64); a[:]=0|(0<<16)|(255<<24)
    for i,x in enumerate(L): a[i,:len(x)]=x
    return (a&0xffff).astype(np.int32),(a>>16&255).astype(np.int16),(a>>24).astype(np.int16)
M=[pack(T[0]),pack(T[1])]
def val(a):
    r=''
    for k in (0,1):
        g,lo,hi=M[k]; v=a[g]
        if len(g) and ((v>=lo)&(v<=hi)).all(1).any(): r+='LW'[k]
    return r or '?'
a16=av.astype(np.int16); C1=collections.Counter(); seen={}; N=0; OUT=[]; EX=collections.defaultdict(list); par0=0
for b in range(len(pf.Y)):
    if pf.R[b] or pf.p[b] is None: continue
    y=pf.Y[b]
    if y not in KY: continue
    p=pf.p[b]; a=a16.copy()
    for g in p: a[g]-=1
    op=[w for w in K7 if y in src[gi[w]]]; j=y in src[dj] and a[dj]>0
    if not op and not j: continue
    if ks in p: C1['꽝쇄 이미 쓰임']+=1; continue
    N+=1
    u=a.copy(); u[ks]-=1; v1=val(u)
    u=a.copy(); u[ks]-=1; u[kk]=0; u[XG]=0; v2=val(u); u[dj]=0
    C1[SL[y],v1,v2]+=1; EX[v1,v2].append(b); OUT.append((SL[y],tuple(p),v1,v2,op,j))
P('지는 자리',N); T2=collections.Counter()
for (y,*v),n in ((k,n) for k,n in C1.items() if isinstance(k,tuple)): T2[tuple(v)]+=n
P('v1,v2별',dict(T2)); P(dict(C1)); ok=sum(n for (a,b),n in T2.items() if a=='L' or b=='W'); P('바로 답이 나온 곳',ok,'/',N)
pickle.dump(dict(pos=OUT,L=T[0],W=T[1],av=a16.tolist(),XG=XG,k7=list(k7),dj=dj,kk=kk,ks=ks),open('lp/two.pkl','wb')); P('저장')

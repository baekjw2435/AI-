"""rebaselib.py 묶음 옛바탕 새바탕 새묶음 모르는단어들 : 규칙 없이 푼 상자 묶음을 모르는 자리(HOLE) 판으로 옮긴다.
못(모르는 단어를 가진 글자)이 진다고 하는 상자와, 못핀이 쓰였다는 조건(못에 낼 단어가 없다는 근거일 수 있다)을 가진 상자, 그리고 그것에 기대는 상자를 버린다"""
import sys,json,lzma,pickle,struct,array
L,a,b,o,M,P=sys.argv[1:7]; A=json.load(open(f'lp/{a}.frame.json')); B=json.load(open(f'lp/{b}.frame.json')); w={x:i for i,g in enumerate(B['G']) for x in g}; si={x:i for i,x in enumerate(B['SL'])}
to=[]
for g in A['G']:
    s={w.get(x) for x in g}; assert len(s)==1,(g,s); j=s.pop(); assert j is None or len(B['G'][j])==len(g),(g,B['G'][j]); to.append(j)
print('없어진 묶음',[g for g,j in zip(A['G'],to) if j is None][:5]); ts=[si.get(x) for x in A['SL']]; pin=[i for i,g in enumerate(A['G']) if P in g][0]; my=A['SL'].index(M)
Y,R,CS,KD=pickle.load(lzma.open(f'lp/{L}.lib.xz')); n=len(Y); bad=bytearray(n); par=[[] for _ in range(n)]; NC=[None]*n; NK=[None]*n
for i in range(n):
    c=struct.unpack('<%dI'%(len(CS[i])//4),CS[i]); k=struct.unpack('<%dI'%(len(KD[i])//4),KD[i]) if isinstance(KD[i],(bytes,bytearray)) else tuple(KD[i])
    if (Y[i]==my and R[i]==0) or any((x&0xffff)==pin and (x>>24)==0 for x in c) or ts[Y[i]] is None or any(to[x&0xffff] is None for x in c) or any(to[g] is None for g in k[0::2]): bad[i]=1; continue
    NC[i]=struct.pack('<%dI'%len(c),*[to[x&0xffff]|(x&0xffff0000) for x in c]); NK[i]=k
    for x in k[1::2]: par[x].append(i)
st=[i for i in range(n) if bad[i]]; n0=len(st)
while st:
    for p in par[st.pop()]:
        if not bad[p]: bad[p]=1; st.append(p)
I=[i for i in range(n) if not bad[i]]; ix={i:j for j,i in enumerate(I)}
K=[struct.pack('<%dI'%len(NK[i]),*[ix[v] if z&1 else to[v] for z,v in enumerate(NK[i])]) for i in I]
with lzma.open(f'lp/{o}.lib.xz','wb',preset=0) as h: pickle.dump(([ts[Y[i]] for i in I],[R[i] for i in I],[NC[i] for i in I],K),h,4)
print('상자',n,'바로 버린 것',n0,'남은 것',len(I))

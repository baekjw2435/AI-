"""mv.py 새이름 옛증명 : 옛 증명을 쓴 단어가 다른 판(PRE)으로 옮길 밑그림을 만든다. 떼어 낸 가지는 '그 단어가 이미 없음' 조건으로 적어 위로 올리고,
못 쓰게 된 상자(우리 수가 없어짐, 조건이 어긋남)에는 '가짜 단어가 막혀 있음' 조건을 달아, 그 단어를 되살리는 첫 단계에서 반드시 다시 풀리게 한다"""
import sys,os,struct,collections; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); n,b=sys.argv[1:3]; L='lp/'
st=[l.split()[1:] for l in open(f'{L}{b}.st') if len(l.split())>1]; rs=[int(i) for i in open(f'{L}{b}.ck.rest').read().split()]; G=[g for i in rs for g in st[i-1]]; blk={e.gi[g.split('/')[0]] for g in G}
left=[len(g) for g in e.g]
for w in os.environ['PRE'].split(','): left[e.gi[w]]-=1
assert min(left)>=0
for g in blk: left[g]=0
d=open(f'{L}{b}.ck','rb').read(); m=struct.unpack_from('<i',d,0)[0]; root=struct.unpack_from('<2i',d,4)[1]; p=4+8*m; nb=struct.unpack_from('<i',d,p)[0]; p+=4; B={}
for _ in range(nb):
    x,y,r,k=struct.unpack_from('<4i',d,p); p+=16; t=struct.unpack_from('<'+'HBB'*k,d,p); p+=4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; z=struct.unpack_from(f'<{2*q}i',d,p); p+=8*q
    B[x]=[y,r,{t[i]:[t[i+1],t[i+2]] for i in range(0,3*k,3)},list(zip(z[::2],z[1::2]))]
used={root:()}; q=collections.deque([root]); par=collections.defaultdict(list); seen=set()
for v,(y,r,c,K) in B.items():
    for g,z in K: seen.add(g); g>=0 and z in B and par[z].append((v,g))
    seen.update(c)
S={e.S[B[v][0]] for v in B}; ends=collections.Counter(g[0][-1] for i,g in enumerate(e.g) if left[i]>0); cz=[(sum(ends[c] for c in eng.acc[g[0]]),i) for i,g in enumerate(e.g) if i not in seen and left[i]==len(g)==1 and not any(c in S for c in eng.acc[g[0]]) and g[0][-1] in S]
# 가짜 단어는 새 증명에서도 낼 수 없어야 한다(그 글자로 끝나는 남은 단어가 없는 것). 낼 수 있으면 그 단어가 쓰인 뒤에 가짜 상자가 진짜처럼 쓰인다
tr=min(cz)[1]; print('가짜 단어로 오는 남은 단어 수',min(cz)[0],'후보',len(cz))
print('가짜 단어',e.g[tr][0],'뿌리 조건',len(B[root][2]))
cut=[0,0]; bad=set()
while q:      # 뿌리에서 가는 대표 길에서 원래 조건이 어긋나는 상자만 고른다. 원본 상자는 모두 그대로 둔다(조건이 적혀 있어 늘 맞다)
    v=q.popleft(); u=used[v]; y,r,c,K=B[v]
    for g,(lo,hi) in c.items():
        a=left[g]-u.count(g)
        if a<lo or a>hi: bad.add(v); break
    if v not in bad: continue
    for g,z in K:
        if g>=0 and u.count(g)<left[g] and z in B and z not in used: used[z]=u+(g,); q.append(z)
nx=max(B)+1; new={v:nx+i for i,v in enumerate(sorted(bad))}; out=[]
def put(v,y,r,c,K): out.append(struct.pack('<4i',v,y,r,len(c))+b''.join(struct.pack('<HBB',g,*x) for g,x in sorted(c.items()))+struct.pack(f'<{1+2*len(K)}i',len(K),*[t for gz in K for t in gz]))
for v,(y,r,c,K) in B.items(): put(v,y,r,c,K)
for v in sorted(bad):   # 어긋난 상자의 복사본: 맞는 조건만 남기고 '가짜 단어가 막힘' 조건을 단다 → 첫 단계에서 다시 풀린다
    y,r,c,K=B[v]; u=used[v]; c2={g:x for g,x in c.items() if x[0]<=left[g]-u.count(g)<=x[1]}; c2[tr]=[0,0]; K2=[]
    for g,z in K:
        if g>=0 and u.count(g)>=left[g]: cut[r]+=1; continue
        K2.append((g,new.get(z,z) if used.get(z)==u+(g,) else z))
    put(new[v],y,r,c2,K2)
hd_=struct.unpack_from('<2i',d,4); root2=new.get(root,root)
open(f'{L}{n}.ck','wb').write(struct.pack('<3i',1,hd_[0],root2)+struct.pack('<i',len(out))+b''.join(out)+struct.pack('<i',0x5A5A))
G.append(e.g[tr][0]); open(f'{L}{n}.st','w').write('\n'.join(f'{i+1} {g}' for i,g in enumerate(G))+'\n'); open(f'{L}{n}.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(G)))+'\n'); al=open(f'{L}{b}.all').read().split(); open(f'{L}{n}.all','w').write('\n'.join(al+[e.g[tr][0]]))
print(n,'상자',nb,'→',len(out),'뗀 가지(상대,우리)',cut,'망가진 상자',len(bad),'TR='+e.g[tr][0])

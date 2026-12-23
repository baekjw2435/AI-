"""몽을 뺀 판의 증명서(gp.cert)에서 A 차례(패 상자)와 B 차례(승 상자)를 뿌리부터 따라가며: A가 몽 입구 글자에 서는 상자 수, 한 길에서 최대 몇 번 서는가, 가장 얕은 곳."""
import sys,collections,time
R=sys.argv[1]; G=[l.split() for l in open(R+'/certs/groups.txt')]; S=open(R+'/certs/syllables.txt').read().split()
B={}; first=None; t=time.time()
for l in open('cross/gp.cert'):
    a,_,k=l.partition('|'); a=a.split(' ',4); B[int(a[0])]=(int(a[1]),int(a[2]),[tuple(map(int,x.split(','))) for x in k.split()])
print('읽음',len(B),'%.0f'%(time.time()-t),flush=True)
ent=collections.defaultdict(list)
for g,ws in enumerate(G):
    if ws[0][-1]=='몽' and ws[0]!='몽중설몽':
        for w in ws: ent[w[0]].append(w)
yn={i for i,s in enumerate(S) if s in ent}; my=S.index('면')
roots=[i for i,b in B.items() if b[0]==my and b[1]==0]; print('면 패 상자',len(roots))
par=set(c for b in B.values() for g,c in b[2]); r0=[i for i in roots if i not in par]; print('부모 없는 면 패 상자',len(r0))
seen={}; q=collections.deque((r,0) for r in r0)
while q:
    i,d=q.popleft()
    if i in seen: continue
    seen[i]=d
    for g,c in B[i][2]: q.append((c,d+1))
L=[i for i in seen if B[i][1]==0]; en=[i for i in L if B[i][0] in yn]
print('도달 상자',len(seen),'A 차례',len(L),'A가 몽 입구에 선 상자',len(en),collections.Counter(S[B[i][0]] for i in en).most_common())
print('가장 얕은 입구 상자 깊이',sorted((seen[i],S[B[i][0]]) for i in en)[:12])
sys.setrecursionlimit(1000000); m={}
order=[]; st=[(r,0) for r in r0]; vis=set()
while st:
    i,f=st.pop()
    if f: order.append(i); continue
    if i in vis: continue
    vis.add(i); st.append((i,1)); st+=[(c,0) for g,c in B[i][2]]
for i in order: m[i]=max((m[c] for g,c in B[i][2]),default=0)+(B[i][1]==0 and B[i][0] in yn)
print('한 길에서 A가 입구에 서는 최대 횟수(자식이 있는 상자만)',max(m[r] for r in r0)); print(collections.Counter(m[i] for i in seen if i in m))

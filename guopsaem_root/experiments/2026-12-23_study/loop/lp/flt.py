"""flt.py 새이름 옛증명 [살릴척할단어] : PRE(쓴 단어)가 다른 판에 옛 증명을 바탕으로 쓰기 위해, 뿌리에서 가는 대표 길에서 낼 수 없는 단어의 가지를 뗀다. 길잡이로만 쓰고 상자로 빌려 주면 안 된다"""
import sys,os,struct,collections; sys.path[:0]=['.','lp','cross']; import eng,base
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); n,b=sys.argv[1:3]; trig=sys.argv[3] if len(sys.argv)>3 else '뉘우춤'
B,root,_=base.load(f'lp/{b}.ck'); left=[len(g) for g in e.g]
for w in os.environ['PRE'].split(','): left[e.gi[w]]-=1
assert min(left)>=0,'쓴 단어가 남은 수보다 많음'
used={root:()}; q=collections.deque([root]); cut=0; keep={}
while q:
    v=q.popleft(); u=used[v]; K=[]
    for g,z in B[v][2]:
        if u.count(g)>=left[g]: cut+=1; continue
        K.append((g,z))
        if z not in used: used[z]=u+(g,); q.append(z)
    keep[v]=K
d=open(f'lp/{b}.ck','rb').read(); m=struct.unpack_from('<i',d,0)[0]; p=4+8*m; nb=struct.unpack_from('<i',d,p)[0]; p+=4; out=[]; 
for _ in range(nb):
    x,y,r,k=struct.unpack_from('<4i',d,p); q0=p; p+=16+4*k; h=d[q0:p]; c=struct.unpack_from('<i',d,p)[0]; p+=4+8*c
    if x in keep: K=keep[x]; out.append(h+struct.pack(f'<{1+2*len(K)}i',len(K),*[t for gz in K for t in gz]))
open(f'lp/{n}.ck','wb').write(struct.pack('<3i',1,*struct.unpack_from('<2i',d,4))+struct.pack('<i',len(out))+b''.join(out)+struct.pack('<i',0x5A5A))
st=[l.split()[1:] for l in open(f'lp/{b}.st') if len(l.split())>1]; rs=[int(i) for i in open(f'lp/{b}.ck.rest').read().split()]; G=[g for i in rs for g in st[i-1]]
if not any(trig in g.split('/') for g in G): G.append('/'.join(e.g[e.gi[trig]]))
open(f'lp/{n}.st','w').write('\n'.join(f'{i+1} {g}' for i,g in enumerate(G))+'\n'); open(f'lp/{n}.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(G)))+'\n')
al=[l for l in open(f'lp/{b}.all').read().split()]; t='/'.join(e.g[e.gi[trig]]); open(f'lp/{n}.all','w').write('\n'.join(al+([] if t in al else [t])))
print(n,'상자',nb,'→',len(out),'뗀 가지',cut,'막은',[g.split('/')[0] for g in G])

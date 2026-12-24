"""top.py 도는이름 gen이름 일꾼수 깊이 [단어..] : 도는 계산이 지금까지 푼 상자로 처음 자리(또는 단어들을 낸 뒤 자리)의 나무를 위에서부터 훑어, 무엇이 풀렸고 무엇이 남았는지 본다"""
import sys,os
big,gen,NW,DP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); path=sys.argv[5:]; blk=[w for w in os.environ['QB'].split(',') if w]; sys.argv=['x','ztop','1',os.environ.get('CERT0','sa_0'),'1','zz',os.environ.get('BASE0',os.environ.get('BASE','lp/rsh.txt'))]
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
S=list(B.S); rows=[]
if gen!='-': a,b,c,_=pickle.load(open(f'lp/{gen}.gen','rb')); rows=list(zip(a,b,c))
for j in range(NW):
    m=np.memmap(f'/dev/shm/{big}.{j}',dtype=np.uint32,mode='r'); e=int(m[0])|int(m[1])<<32; m=np.array(m[16:16+e]); i=0
    while i<e: yr=int(m[i+1]); n=int(m[i+2]); rows.append((yr&0xffff,yr>>16&1,m[i+3:i+3+n].tobytes())); i+=3+n
P('상자',len(rows)); T_={}
for y in range(len(S)):
    for r in (0,1): T_[y,r]=[c for a,b,c in () ]
for y,r,c in rows: T_[y,r&1].append(c)
for k,v in T_.items():
    if v: f=np.frombuffer(b''.join(v),dtype=np.uint32); ow=np.repeat(np.arange(len(v)),[len(c)//4 for c in v]); hi=(f>>24).astype(int); hi[hi==255]=999; T_[k]=(len(v),ow,(f&0xffff).astype(int),(f>>16&255).astype(int),hi)
    else: T_[k]=None
def look(y,av):
    for r in (1,0):
        t=T_[y,r]
        if t is None: continue
        n,ow,g,lo,hi=t; bad=np.zeros(n,dtype=bool); a=av[g]; bad[ow[(a<lo)|(a>hi)]]=True
        if not bad.all(): return 'LW'[r]
    return '?'
memo={}; hole=B.ix.get(os.environ.get('HOLE',''),-1)
def val(y,av,d):
    if y==hole: return '?',[]
    k=(y,av.tobytes(),d)
    if k in memo: return memo[k]
    r=look(y,av); ch=[]
    if r=='?' and d>0:
        ex=[g for g in range(NL) if av[g]>0 and y in src[g]]
        for g in ex: av[g]-=1; z=B.ix[B.g[g][0][-1]]; v=val(z,av,d-1)[0]; av[g]+=1; ch.append((B.g[g][0],v))
        r='W' if any(v=='L' for _,v in ch) else 'L' if all(v=='W' for _,v in ch) else '?'
    memo[k]=(r,ch); return memo[k]
av=cap.astype(int).copy()
for w in blk+path:
    if w in gi: av[gi[w]]-=1
qu=[w for w in dict.fromkeys(os.environ.get('QU','').split(',')) if w and w in gi and w not in path]; [av.__setitem__(gi[w],av[gi[w]]-1) for w in qu]; y=path[-1][-1] if path else os.environ.get('QY','면'); r,ch=val(B.ix[y],av,DP); print(y,'쓴',' '.join(path),'→',r)
for w,v in sorted(ch,key=lambda z:z[1]):
    av[gi[w]]-=1; c2=val(B.ix[w[-1]],av,DP-1)[1]; av[gi[w]]+=1; print('  ',w,v,'|',' '.join(a+b for a,b in c2)[:300] if v=='?' else '')

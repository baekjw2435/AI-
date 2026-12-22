import sys, time, subprocess; from cmp import text, grow, ModelV3; from pynorm import norm
sys.setrecursionlimit(200000)
class Bad(Exception): pass
def check(m,v,c0,proof,edges):
    P={}; root=None
    for l in open(proof):
        x=l.split()
        if root is None: root=int(x[0]); continue
        P[int(x[0])]=(x[1],[int(y) for y in x[2:]])
    memo={}; t0=time.time(); avail=m.available
    def child(v,c,g): d=dict(c); d[g]-=1; d={h:k for h,k in d.items() if k}; return m.edges[g][1],*norm(m.edges,avail,m.edges[g][1],d)
    def ver(v,c,i):
        k=(v,frozenset(c.items()))
        if k in memo: return memo[k]
        kind,a=P[i]
        if kind=='W':
            g=edges[a[0]]
            if g not in c or v not in m.edges[g][0]: raise Bad(('move not available',i))
            t,d,s=child(v,c,g)
            if s==-1:
                if a[1]<0: raise Bad(('claimed decided at once',i))
                s=ver(t,d,a[1])
            if s!=0: raise Bad(('winning move fails',i))
            r=1
        else:
            H={edges[a[j]]:a[j+1] for j in range(1,len(a),2)}
            for g in avail[v]:
                if g in c:
                    t,d,s=child(v,c,g)
                    if s==-1:
                        if g not in H: raise Bad(('reply missing',i))
                        s=ver(t,d,H[g])
                    if s!=1: raise Bad(('losing side has a winning move',i))
            r=0
        memo[k]=r; return r
    c,s=norm(m.edges,avail,v,c0)
    if s==-1: s=ver(v,c,root)
    return 'LW'[s],'checked',len(memo),'sec',round(time.time()-t0,1)
def run(words,s,h,secs,tag,extra=('16','80')):
    m=ModelV3('\n'.join(words).encode(),len(words)); v,c,_=m.position({'initial_syllable':s,'history':list(h)}); c2,x=m.normalize(v,c)
    if x!=-1: return 'LW'[x],'decided by the old rules'
    gs=[g for g in range(len(m.edges)) if c2[g]]
    o=subprocess.run(['./t8',str(secs),'40000000',*extra,tag],input=text(m,v,c2),capture_output=True,text=True).stdout.strip()
    if o[0]=='?': return o[:60],
    if 'static' in o: return o,'checker says','LW?'[norm(m.edges,m.available,v,c)[1]]
    return o.replace('1000000000','INF'),check(m,v,c,tag,gs)
if __name__=='__main__':
    for k in (24,28,32,44):
        for s in '면꾼균틀': print(k,s,*run(grow.sub(k),s,[],10,f'pf_{k}.txt'),flush=True)

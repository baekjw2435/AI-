"""N판에서 산 고리 글자마다: 상수가 아닌 글자로 홀수 번에 되돌아오는 가장 싼 길. 값 = 길 중간에서 먼저 태워야 하는 산 고리 수"""
import sys,heapq; sys.path[:0]=['lp','cross']; from naive import *
def cost(used):
    _,b,_,ex=pred(used,{},loops=False); un=[s for s in Sy if s not in b]; pl={}
    for s in un: pl[s]=sum(1 for w in ex[s] if w[-1]==s and [x for x in Sy if x in un and w in ex[x]]==[s])
    live={s for s in un if pl[s]%2==1}; out={}
    adj={s:{w[-1] for w in ex[s] if w[-1] in pl and w[-1]!=s} for s in un}
    for s in live:
        d={(s,0):0}; h=[(0,0,s,0)]; r=None
        while h:
            c,n,y,o=heapq.heappop(h)
            if d.get((y,o),9e9)<c: continue
            if y==s and o==1: r=c; break
            for t in adj[y]:
                k=(t,1-o); c2=c+(1 if t in live and t!=s else 0)
                if c2<d.get(k,9e9): d[k]=c2; heapq.heappush(h,(c2,n+1,t,1-o))
        out[s]=r
    return out,un,live
q=[l.split() for l in open('lp/nk.q').read().split('\n') if l]; T={l[0]:l[1] for l in q}
for nm,u in (('k형',NM+G+['꾼둑꾼둑']),('a형',NM+G)):
    o,un,live=cost(u); c=collections.Counter(str(x) for x in o.values()); print(nm,'정해지지 않은 글자',len(un),'산 고리',len(live),'| 되돌이에 태워야 할 고리 수:',dict(sorted(c.items())))
    if nm=='k형':
        t=collections.defaultdict(collections.Counter); [t[str(o[s])].update([T[s]]) for s in o]; print('   진짜 값:',{k:dict(x) for k,x in sorted(t.items())},'지는 산 고리',[(s,o[s]) for s in o if T[s]=='L'])

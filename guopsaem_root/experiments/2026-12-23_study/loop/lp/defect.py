"""닫힘과 정리를 쓴 뒤 남은 글자들의 가장 큰 덩어리를 두 색으로 칠할 때, 같은 색끼리 잇는(홀짝을 깨는) 단어를 최소로 하는 근사(국소 탐색)"""
import sys,random,time; sys.path[:0]=['lp','cross']; from bip2 import *
def run(nm,used,sec,seed):
    us=set(used); ex={s:[w for w in W if w not in us and s in SRC[w]] for s in Sy}; val={}; closure(ex,val)
    while True:
        n=sum(lemma(ex,val,y) for y in list(Sy) if y not in val)
        if not n: break
        closure(ex,val)
    un=[s for s in Sy if s not in val]; us_=set(un); adj={s:{w[-1] for w in ex[s] if w[-1] in us_} for s in un}; c=max(scc(un,adj),key=len); cs=set(c)
    E=[(s,w[-1],w) for s in c for w in ex[s] if w[-1] in cs and w[-1]!=s]; nb=collections.defaultdict(list)
    for a,b,w in E: nb[a].append(b); nb[b].append(a)
    rnd=random.Random(seed); best=None; t=time.time()
    while time.time()-t<sec:
        col={s:rnd.randrange(2) for s in c} if best is None or rnd.random()<.1 else dict(best[1])
        for s in rnd.sample(c,min(len(c),rnd.choice([3,6,12]))): col[s]^=1
        ch=True
        while ch:
            ch=False
            for s in rnd.sample(c,len(c)):
                same=sum(col[t]==col[s] for t in nb[s]); 
                if 2*same>len(nb[s]) or (2*same==len(nb[s]) and rnd.random()<.05): 
                    ch=ch or 2*same>len(nb[s]); col[s]^=1
        k=sum(col[a]==col[b] for a,b,_ in E)
        if best is None or k<=best[0]: best=(k,col)
    k,col=best; D=[w for a,b,w in E if col[a]==col[b]]; lv=[s for s in c if any(w[-1]==s for w in ex[s])]
    print(nm,'| 남은 글자',len(un),'가장 큰 덩어리',len(c),'글자',len({w for *_,w in E}),'단어, 고리 있는 글자',len(lv),'| 홀짝을 깨는 단어',len(set(D)),':',' '.join(sorted(set(D)))[:700],flush=True)
v=sys.argv[1]; run({'k':'k형','a':'a형'}[v],NM+G+(['꾼둑꾼둑'] if v=='k' else []),35,int(sys.argv[2]))

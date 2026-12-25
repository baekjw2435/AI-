"""R7(세기 정리): 들어오는 단어 수 <= (깨끗한 겹치지 않는 짝 수) + (제자리 단어 하나면 1) 이면 그 글자 = W"""
import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/wf/b'); from r6 import *
def units(x,U,lab,live):
    P=lambda s:[w for w in out[s] if w not in U and lab.get(w[-1])!='W']
    own=lambda w,s:(SRC[w]&live)=={s}
    inn=lambda t:[w for s in live for w in P(s) if w[-1]==t]
    lo=[w for w in P(x) if w[-1]==x]; eps=int(len(lo)==1 and own(lo[0],x))
    give=collections.defaultdict(list)
    for w in P(x):
        if w[-1]!=x and own(w,x): give[w[-1]].append(w)
    cand=[]
    for u in list(give):
        if u not in live or any(not own(w,x) for w in inn(u)) : continue
        N=set(); ok=True
        for w in P(u):
            if not own(w,u) or w[-1] in (x,u): ok=False;break
            N.add(w[-1])
        if ok and all(give.get(y) for y in N): cand.append((give[u][0],N))
    cand.sort(key=lambda c:len(c[1])); left={k:list(v) for k,v in give.items()}; got=[]
    for w,N in cand:
        if w in left[w[-1]] and all(left[y] for y in N):
            left[w[-1]].remove(w); g=[]
            if all(left[y] for y in N): got.append((w,[left[y].pop() for y in N]))
            else: left[w[-1]].append(w)
    into=sorted(set(w for w in inn(x) if w[-1]==x and w not in lo))
    return eps,got,into
if __name__=='__main__':
    pa=['둑슨','슨몽','몽둥이춤','춤가락']
    for nm,root,U,seed in [('면, 둑=W','면',[],{'둑':'W'}),('둑슨 슨몽 뒤 몽, 둑=W 꽝=L','몽',pa[:2],{'둑':'W','꽝':'L','꾼':'W'}),('둑슨 슨몽 뒤 몽, 둑=L 꽝=W','몽',pa[:2],{'둑':'L','꽝':'W'}),('둑슨 뒤 락, 둑=L 꽝=W','락',pa,{'둑':'L','꽝':'W'}),('둑슨 뒤 락, 둑=W 꽝=L','락',pa,{'둑':'W','꽝':'L'}),('둑슨 뒤 락, 씨앗 없음','락',pa,{})]:
        seed=dict(seed); new=[]
        while True:
            lab,live=closure([root],set(U),seed,set()); hit=None; near=[]
            for x in sorted(live):
                e,g,i=units(x,set(U),lab,live)
                if x==root: print('   뿌리',x,'고리',e,'짝',g,'들어오는',i); continue
                if e+len(g)==0: continue
                d=len(i)-e-len(g)
                if d<=0: hit=x; break
                near.append((d,x,e,g,i))
            if hit: new.append((hit,e,g,i)); seed[hit]='W'; continue
            break
        near.sort(key=lambda t:t[:2]); print('##',nm,'산 글자',len(live),'새 이름표',new); print('   모자란 수:',' | '.join(f"{x}:-{d}(고리{e} 짝{len(g)}) {','.join(i[:5])}" for d,x,e,g,i in near[:22])); print('   짝 있는 글자:',[(x,g) for d,x,e,g,i in near if g][:12])

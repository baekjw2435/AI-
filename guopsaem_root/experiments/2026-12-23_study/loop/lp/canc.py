"""돌림단어 상쇄(엄밀 조건)를 구없샘 판에 적용해 몇 단어가 빠지는지. 조건: a 를 낼 수 있는 모든 글자 X 에 대해 b 로 돌아온 글자의 선택지가 X 의 선택지에 포함"""
import sys,time,collections; sys.path[:0]=['.','lp','cross']; from naive import NM,G,W as WW,acc
def reduce(Cur,y,verbose=False):
    log=[]; Cur=list(Cur)
    while True:
        U={w[-1] for w in Cur}|{y}; v={}; out=collections.defaultdict(list)
        for w in Cur:
            for x in acc[w]:
                if x in U: out[x].append(w)
        while True:
            new={}
            for x in U:
                if x in v: continue
                o=[v.get(w[-1]) for w in out[x]]
                if 'L' in o: new[x]='W'
                elif all(q=='W' for q in o): new[x]='L'
            if not new: break
            v.update(new)
        if y in v: return log,[],v[y]
        U-=set(v); Cur=[w for w in Cur if w[-1] in U and any(x in U for x in acc[w])]; S={y}; q=[y]; out=collections.defaultdict(list)
        for w in Cur:
            for x in acc[w]: out[x].append(w)
        while q:
            x=q.pop()
            for w in out[x]:
                if w[-1] not in S: S.add(w[-1]); q.append(w[-1])
        U=S; Cur=[w for w in Cur if any(x in U for x in acc[w])]; fa=collections.defaultdict(set); use={}
        for w in Cur:
            use[w[0]]=[x for x in acc[w] if x in U]
            for x in use[w[0]]: fa[x].add(w[0])
        by=collections.defaultdict(list)
        for w in Cur: by[w[0]].append(w)
        ok1=lambda a,b: all(fa[b[-1]]<=fa[x] for x in use[a[0]])
        gone=set(); st=[]
        for a in Cur:
            if a in gone: continue
            for b in sorted({w for h in fa[a[-1]] for w in by[h]}):
                if b in gone or b==a or a[0] not in fa[b[-1]]: continue
                if ok1(a,b) and ok1(b,a): gone|={a,b}; st.append((a,b)); break
        if not st: return log,Cur,None
        log.append(st); Cur=[w for w in Cur if w not in gone]
if __name__=='__main__':
    for nm,us in (('처음 판',[]),('a형 객객',NM+G+['객객']),('a형 늠름',NM+G+['늠름']),('a형 첩첩',NM+G+['첩첩']),('NM만',list(NM))):
        for y in (us[-1][-1] if us and us[-1] in ('객객','늠름','첩첩') else '면',):
            Z=[w for w in WW if w not in set(us)]; t=time.time(); log,R,r=reduce(Z,y); print(nm,'단어',len(Z),'→',len(R),'결과',r,'상쇄 짝',sum(map(len,log)),'단계',len(log),[p for s in log for p in s][:12],'%.1f초'%(time.time()-t))

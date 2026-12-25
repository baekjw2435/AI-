"""R6(훔치기 규칙)을 단어표에 대 본다. s의 제자리 단어 l (s에서만 냄, 하나만 남음). 가정: s=W (l이 남은 모든 뒤 상태). 확인: 사슬이 (s,A차례)에 닿지 않는다."""
import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'lp'); from red10 import *
import collections,time
def closure(roots,U,seed,mv,door=True):
    lab=dict(seed); P={s:[w for w in out[s] if w not in U] for s in out}; 
    while True:
        live=set(r for r in roots if r not in lab); st=list(live)
        while st:
            s=st.pop()
            for w in P[s]:
                t=w[-1]
                if t in lab or t in live: continue
                live.add(t); st.append(t)
        act=live|mv; inn=collections.defaultdict(set)
        for s in act:
            for w in P[s]:
                if w[-1]!=s: inn[w[-1]].add(w)
        ch=[]; late=[]
        for s in out:
            if s in lab or s in mv: continue
            safe=lambda w: not ((SRC[w]&act)-{s})
            r=None; lo=[w for w in P[s] if w[-1]==s]; ex=[w for w in P[s] if w[-1]!=s]; own=all(SRC[w]=={s} for w in lo)
            if any(lab.get(w[-1])=='L' and safe(w) for w in ex): r='W'
            elif all(lab.get(w[-1])=='W' for w in ex) and (not lo or own): r='LW'[len(lo)%2]
            elif door and lo and own and len(lo)%2 and s in live and s not in roots and len(inn[s])==1: late.append(s)
            if r: ch.append((s,r))
        if ch:
            for s,r in ch: lab[s]=r
        elif late: lab[late[0]]='W'
        else: return lab,live
def R6(root,U,seed,s,extra1=()):
    lo=[w for w in out[s] if w[-1]==s and w not in U]
    if len(lo)!=1 or SRC[lo[0]]!={s}: return None
    ex=[w for w in out[s] if w!=lo[0] and w not in U]; mv=set(); 
    while True:
        roots=[root]+[w[-1] for w in ex]
        L0,_=closure(roots,U,seed,mv|{s}); L1,lv1=closure(roots,U,{**seed,s:'W',**dict(extra1)},mv)
        seen=set(); st=[]; bad=[]
        def pA(e):  # A가 받음: v1=L 또는 v0=W 면 끝
            if L1.get(e)=='L' or L0.get(e)=='W': return
            if (e,0) not in seen: seen.add((e,0)); st.append((e,0))
        def pB(e):
            if L1.get(e)=='W' or L0.get(e)=='L': return
            if (e,1) not in seen: seen.add((e,1)); st.append((e,1))
        for w in ex: pA(w[-1])
        while st:
            e,t=st.pop()
            for w in out[e]:
                if w in U or w==lo[0]: continue
                if t==0: pB(w[-1])
                elif w[-1]==s: bad.append(w)
                else: pA(w[-1])
        m2=mv|{e for e,_ in seen}
        if m2==mv: return bad,len(mv)
        mv=m2
if __name__=='__main__':
    pa=['둑슨','슨몽','몽둥이춤','춤가락']
    for nm,root,U,seed in [('면, 둑=W','면',[],{'둑':'W'}),('둑슨 뒤 락, 둑=L 꽝=W','락',pa,{'둑':'L','꽝':'W'}),('둑슨 뒤 락, 둑=W 꽝=L','락',pa,{'둑':'W','꽝':'L'}),('둑슨 뒤 락, 씨앗 없음','락',pa,{})]:
        t0=time.time(); seed=dict(seed); 
        while True:
            lab,live=closure([root],set(U),seed,set()); print('##',nm,'산 글자',len(live)); new=None; res=[]
            for s in sorted(live):
                if s==root: continue
                r=R6(root,set(U),seed,s)
                if r is None: continue
                if not r[0]: new=s; print('   새 이름표',s,'=W'); break
                res.append((s,sorted(set(r[0]))))
            if new: seed[new]='W'; continue
            res.sort(key=lambda x:len(x[1])); print('   남은 막힘:',' | '.join(f"{s}: {' '.join(b[:7])}{'..' if len(b)>7 else ''}" for s,b in res[:40])); break
        print('   초',round(time.time()-t0,1))

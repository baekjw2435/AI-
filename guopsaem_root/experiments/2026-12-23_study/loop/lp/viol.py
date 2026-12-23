"""최소 반례 판별: 산 고리 t마다 N0(산 고리로 가는 단어 없음)과 N1(N0 + t로 가는 단어, t의 고리는 없음)을 끝까지 풀어, N0에서 t가 패이고 N1에서 t가 승이면 '지는 고리'로 본다.
지는 고리가 나오면 그 글자는 산 고리 대접을 빼고(지는 글자로) 다시. python3 lp/viol.py"""
import sys,json,time; sys.path[:0]=['lp','cross']; from naive import *
sys.setrecursionlimit(100000)
class Bd:
    def __init__(s,used):
        us=set(used); s.ex={y:[w for w in W if w not in us and y in acc[w]] for y in Sy}
        s.live={y for y in Sy if sum(1 for w in s.ex[y] if w[-1]==y and len(acc[w]&set(Sy) if isinstance(acc[w],set) else [x for x in acc[w] if x in Sy])==1)%2==1}
    def val(s,y,W0,cap=20000):
        """W0: 받으면 승으로 칠 글자. y에서 시작한 고리 없는 판의 정확한 값(닫힘 + 남은 순환은 직접 탐색). None=너무 큼"""
        v={t:'W' for t in W0}; ex=s.ex; todo=True
        while todo:
            todo=False
            for t in Sy:
                if t in v: continue
                o=[v.get(w[-1]) for w in ex[t] if not (w[-1]==t and t in s.live)]
                if 'L' in o: v[t]='W'; todo=True
                elif all(x=='W' for x in o): v[t]='L'; todo=True
        if y in v: return v[y],v
        m={}; s.n=0
        def f(t,u):
            if t in v: return v[t]=='W'
            k=(t,u)
            if k in m: return m[k]
            s.n+=1
            if s.n>cap: raise OverflowError
            r=False
            for w in ex[t]:
                if w not in u and v.get(w[-1])!='W' and not (w[-1]==t and t in s.live) and not f(w[-1],u|{w}): r=True; break
            m[k]=r; return r
        try: return ('W' if f(y,frozenset()) else 'L'),v
        except OverflowError: return None,v
    def solve(s):
        bad=set(); hist=[]
        for it in range(12):
            T=s.live-bad; new=set(); unk=set()
            for t in sorted(T):
                a,_=s.val(t,T-{t}|set()); 
                # N0: t로 가는 단어도 못 씀 → t를 승 상수로 둔 판에서 t의 출구만 본다
                o=[s.val(w[-1],T)[0] for w in s.ex[t] if w[-1]!=t]; n0='W' if 'L' in o else None if None in o else 'L'
                if n0=='L':
                    if a is None: unk.add(t)
                    elif a=='W': new.add(t)
                elif n0 is None: unk.add(t)
            hist.append((''.join(sorted(new)),''.join(sorted(unk))))
            if not new: break
            bad|=new
        T=s.live-bad; r={}
        for y in Sy: r[y]='L' if y in bad else 'W' if y in T else s.val(y,T)[0]
        return r,bad,hist
if __name__=='__main__':
    q=[l.split() for l in open('lp/nk.q').read().split('\n') if l]; TV={l[0]:l[1] for l in q}; t0=time.time(); b=Bd(NM+G+['꾼둑꾼둑']); r,bad,h=b.solve(); print('k형: 지는 고리',bad,'단계',h,'%.1f초'%(time.time()-t0)); c=collections.Counter('?' if r[y] is None else '맞음' if r[y]==TV[y] else '틀림' for y in TV); print(dict(c),'틀린 글자',[(y,TV[y]) for y in TV if r[y] and r[y]!=TV[y]])

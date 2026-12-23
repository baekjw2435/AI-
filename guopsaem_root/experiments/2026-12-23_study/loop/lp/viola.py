"""viol.py의 판별을 a형과 온 판에 적용. 산 고리를 승으로 놓은 뒤 닫힘으로 안 정해지는 부분의 크기도 적는다."""
import sys; sys.path[:0]=['lp','cross']; from viol import *
S0=lambda f:{l.split()[0]:l.split()[1] for l in open(f).read().split('\n') if l}
for nm,U0,T in (('k형',NM+G+['꾼둑꾼둑'],S0('lp/nk.q')),('a형',NM+G,S0('lp/na_1.q')),('온 판',[],{})):
    t0=time.time(); b=Bd(U0); r,bad,h=b.solve(); Tl=b.live-bad; v={t:'W' for t in Tl}; ex=b.ex; todo=True
    while todo:
        todo=False
        for t in Sy:
            if t in v: continue
            o=[v.get(w[-1]) for w in ex[t] if not (w[-1]==t and t in b.live)]
            if 'L' in o: v[t]='W'; todo=True
            elif all(x=='W' for x in o): v[t]='L'; todo=True
    un=[t for t in Sy if t not in v]; n0={t:'WL'['L' not in [r[w[-1]] for w in ex[t] if w[-1]!=t]] for t in Tl}
    print(nm,'산 고리',len(b.live),'지는 고리',''.join(sorted(bad)),'단계',h,'| 고리=승 뒤 닫힘이 못 정한 글자',''.join(un),'| 고리 아니면 질 산 고리',sum(x=='L' for x in n0.values()),'| 승',sum(x=='W' for x in r.values()),'패',sum(x=='L' for x in r.values()),'모름',''.join(y for y in Sy if r[y] is None),'| 아는 값과 틀림',[y+T[y] for y in T if r[y] and r[y]!=T[y]],'%.1f초'%(time.time()-t0),flush=True)
    if nm=='온 판': print('면',r.get('면'),'몽',r.get('몽'),'면에서 가는 첫 단어 가운데 상대가 지는 것',[w for w in ex['면'] if r[w[-1]]=='L'][:30])

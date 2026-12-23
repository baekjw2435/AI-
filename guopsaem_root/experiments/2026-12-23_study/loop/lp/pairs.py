"""처음 판에서 바로 지는 네 단어 + 첫 단어 둘만 남겼을 때. pairs.py 물음초 [씨앗]"""
import sys,itertools,time; sys.path[:0]=['.','lp','cross']; from eng import *; from mkq import *
q=float(sys.argv[1]); sd=sys.argv[2] if len(sys.argv)>2 else '1'; tr='흉 벨벳 플란넬 후란넬'.split(); C='착 접시험 억 쟁 절정쟁 회객 긍 혜 겅 역첩 대칭 벚 사포구름'.split()
e=Eng([],'./lp/coreP2',tt=12,opts=f'LIVE 400000;NOISE 3;SEED {sd}'); e.sett(q); un=[]; t0=time.time()
for a,b in itertools.combinations(C,2):
    S=tr+[a,b]; r=e.ask2(['면'+x for x in AL if x not in S],'면'); print(f'{a}+{b} {r} {e.sec:.2f}',flush=True)
    if r=='?': un.append(a+'+'+b)
print('끝 %.0f초 못 푼 짝 %d: %s'%(time.time()-t0,len(un),' '.join(un)),flush=True); e.p.kill()

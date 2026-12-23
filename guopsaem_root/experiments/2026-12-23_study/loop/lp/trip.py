"""첫 단어 셋씩(부딪치는 짝은 빼고). trip.py 물음초 나눔 몇째"""
import sys,itertools,time; sys.path[:0]=['.','lp','cross']; from eng import *; from mkq import *
q=float(sys.argv[1]); n,k=int(sys.argv[2]),int(sys.argv[3]); tr='흉 벨벳 플란넬 후란넬'.split(); C='착 접시험 억 쟁 절정쟁 회객 긍 혜 겅 역첩 대칭 벚 사포구름'.split(); K=set('겅 대칭 벚 사포구름'.split())
e=Eng([],'./lp/coreP2',tt=11,opts='LIVE 300000;NOISE 3;SEED 1'); e.sett(q); un=[]; sl=[]; t0=time.time(); m=0
L=[t for t in itertools.combinations(C,3) if len(K&set(t))<2][k::n]
for t in L:
    if time.time()-t0>float(sys.argv[4] if len(sys.argv)>4 else 52): break
    m+=1; r=e.ask2(['면'+x for x in AL if x not in tr+list(t)],'면')
    if r=='?': un.append('+'.join(t))
    elif r=='W': print('!! 첫 사람 승',t)
    elif e.sec>.05: sl.append('+'.join(t)+' %.1f'%e.sec)
print(f'{m}/{len(L)}개 봄, 모름 {len(un)}:',' '.join(un),'| 0.05초 넘은 것:',' '.join(sl),flush=True); e.p.kill()

"""H0 계단: 면 첫 단어를 0개부터 늘리며 락의 두 차례를 묻는다"""
import sys,time,itertools; sys.path[:0]=['lp']; from hr import *
T=float(sys.argv[1]); t=float(sys.argv[2]); card=int(sys.argv[3]); C={'1':C1,'2':{'꾼':'L','둑':'L'}}[sys.argv[4]]; Q=HR(C,card=card,live=100000); FW=[w for w in W if w[0]=='면' and w in Q.cw]; print('카드' if card else '카드 없음','단계',sys.argv[4],'첫 단어',len(FW),' '.join(FW)); t0=time.time(); c=collections.defaultdict(collections.Counter)
for k in (0,1,2,3):
    for Y in itertools.combinations(FW,k):
        if time.time()-t0>T: break
        u=[w for w in FW if w not in Y]; r=''.join(Q.ask(u+['셸락']*b,'락',b,t) for b in (0,1)); m=''.join(Q.ask(u,'면',b,t) for b in (0,1)); c[k][r+' 면'+m]+=1
        if k<2: print(' ',k,' '.join(Y),'락(A받음,B받음)',r,'면',m,'%.0f'%(time.time()-t0),flush=True)
for k in c: print(k,dict(c[k]))

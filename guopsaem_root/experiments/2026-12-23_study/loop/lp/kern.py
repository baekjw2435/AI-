"""부딪치는 짝의 병목 확인: 자리별로 물음초 안의 답. kern.py 물음초"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from mkq import *
q=float(sys.argv[1]); tr='흉 벨벳 플란넬 후란넬'.split(); e=Eng([],'./lp/coreP2',tt=11,opts='LIVE 300000;NOISE 3;SEED 1'); e.sett(q)
def ask(S,seq,y,extra=()): r=e.ask2(['면'+x for x in AL if x not in tr+S and '면'+x not in seq]+list(seq)+list(extra),y); return f'{r}{e.sec:.1f}'
R2=['팡청현','궐획']
for nm,S,seq,y in [('벚·사포구름',['사포구름'],'면벚 벚꽃잎 잎덧거름 늠름'.split(),'름'),('겅·대칭',['겅'],'면대칭 칭칭 칭겅 겅겅'.split(),'겅'),('겅·벚',['벚'],'면겅 겅겅 겅뚱 뚱뚱 뚱그스름 늠름'.split(),'름')]:
    print(nm,'그 자리',ask(S,seq,y),'| 두 단어 빼면',ask(S,seq,y,R2),flush=True)
    for i in range(2,len(seq)): # 바로 앞 자리에서 받는 쪽의 다른 답
        pass
    y0=seq[-1]; z=[c for c in acc[y0]][0]
    for w in WW:
        if (seq[-2][-1] in acc[w]) and w!=y0 and w not in seq: print('   다른 답',w,ask(S,seq[:-1]+[w],w[-1]),end='')
    print(flush=True)

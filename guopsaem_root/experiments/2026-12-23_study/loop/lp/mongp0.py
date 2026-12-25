"""mongp.py 씨앗 개수 초 뿌리 '더한단어' '가정' : 앞선 상태 표본에서 둑슨 슨몽 뒤 몽(또는 뿌리)의 답을 줄인 판에서 빨리 구해 본다"""
import sys,random,pickle,time,os; sys.path.insert(0,'lp'); 
from red10 import *; import eng
def small(r,U,lab0):
    b=red4(r,U,lab0)
    if b['ans']: return b,None
    T={s for s,v in b['why'].items() if '한 번' in str(v) or '두 번' in str(v)}|{s for s,v in lab0.items() if v=='W'}; E={w for k in b['why'] if str(k).startswith('지움 ') for w in k[3:].split(',')}
    while True:
        a=red4(r,U+sorted(E),{},None,()); L=a['words']; m={w for w in L if w[-1] in T and any(s in a['live'] and s not in T for s in SRC[w])}
        if m<=E: return b,E
        E|=m
if __name__=='__main__':
    for p in X:
        U=list(dict.fromkeys(list(p[0])+[p[2]]+list(p[4])+['둑슨','슨몽']+add)); t=time.time()
        try:
            b,E=small(root,U,A)
            if E is None: print(len(U),'규칙만으로',b['ans'],b['why'].get(root),flush=True); continue
            e=eng.Eng(U+sorted(E),'./lp/coreP12j',secs=sec,tt=18,opts='SEMI 0'); r=e.ask2([],root); print(len(U),'죽죽' in U,'판',len(b['live']),len(b['words']),'답',r,f'{e.sec:.1f}초','상자',e.nb,f'모두 {time.time()-t:.0f}초',' '.join(U[-8:]),flush=True); e.p.kill()
        except Exception as x: print('오류',repr(x)[:200],flush=True)

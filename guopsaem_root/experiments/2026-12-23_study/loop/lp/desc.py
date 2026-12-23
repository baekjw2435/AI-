"""막힌 줄 따라가기. desc.py 아랫단막음,.. 윗단막음,.. 물음초 총초 줄 [이길쪽이 받는 차례면 1]  (면 없는 판)"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM
f=lambda s:[w for w in s.split(',') if w and w!='-']; S,T,q,TT=f(sys.argv[1]),f(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); P=f(sys.argv[5]); b0=int(sys.argv[6]) if len(sys.argv)>6 else 1; D=[w for w in S if w not in T]
e=Eng(list(dict.fromkeys(NM+T)),'./lp/coreP2',tt=12,opts='LIVE 500000;NOISE 3;SEED 1'); t0=time.time()
def ask(X,y,low,t): e.sett(t); return e.ask2(X+([w for w in D if w not in X] if low else []),y)
def mv(X,y): return [w for w in WW if y in acc[w] and w not in X and w not in NM+T]
def go(X,b,d):
    y=X[-1][-1]
    if time.time()-t0>TT: print('  '*d+'(시간)'); return
    if b:
        L=[w for w in mv(X,y) if ask(X+[w],w[-1],True,q)=='L']; r={w:ask(X+[w],w[-1],False,q) for w in L}
        print('  '*d+f'{X[-1]} → B({y}) 아랫단 이기는 답:',' '.join(w+{'L':'✔','?':'?','W':'✘'}[r[w]] for w in L),flush=True)
        if any(v=='L' for v in r.values()): return
        for w in [w for w in L if r[w]=='?'][:2]: go(X+[w],0,d+1)
    else:
        M=mv(X,y); r={w:ask(X+[w],w[-1],False,q) for w in M}; u=[w for w in M if r[w]!='W']
        print('  '*d+f'{X[-1]} → A({y}) 안 풀린 수 {len(u)}/{len(M)}:',' '.join(u[:12])+(' !!A승 '+' '.join(w for w in M if r[w]=='L') if 'L' in r.values() else ''),flush=True)
        for w in u[:2]: go(X+[w],1,d+1)
go(P,b0,0); e.p.kill()

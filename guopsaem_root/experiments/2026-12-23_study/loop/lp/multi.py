"""거점으로 여러 번 보낼 때: ~락 ~현을 막은 판에서 앞 답들이 쓰인 뒤에도 거점을 받은 쪽이 이기나"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM,G
R=[w for w in open('lp/rak.txt').read().strip().split(',') if w!='셸락']; H=open('lp/hyn.txt').read().strip().split(','); T=float(sys.argv[1])
e=Eng(list(dict.fromkeys(NM+G+R+H)),'./lp/coreP2',tt=12,opts='LIVE 400000;NOISE 3;SEED 1'); t0=time.time()
def win(U,y,q=1.5):
    o=[]; un=[]
    for w in WW:
        if y in acc[w] and w not in U and w not in NM+G+R+H:
            e.sett(q); r=e.ask2(U+[w],w[-1])
            if r=='L': o.append(w)
            elif r=='?': un.append(w)
    return o,un
for y in '락현':
    for st in ([],['늠름']):
        U=list(st)
        for k in range(7):
            if time.time()-t0>T: break
            o,un=win(U,y); print(y,f'{k+1}번째 받음','앞서 쓴 답',' '.join(U) or '-','→ 이기는 답',' '.join(o) or '없음',('모름 '+' '.join(un)) if un else '',flush=True)
            if not o: break
            U.append(o[0])
e.p.kill()

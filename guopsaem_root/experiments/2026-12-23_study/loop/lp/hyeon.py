"""현을 막은 판에서: 현을 받은 쪽의 이기는 답, 그 답을 지운 뒤의 이기는 답... / 현으로 끝나는 23단어의 출발 글자 승패"""
import sys,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc
U0=NM+G; B=[w for w in WW if w[-1]=='현' and w not in U0]; C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=18); C.vb=0; V={l.split()[0]:l.split()[1] for l in open('lp/nx_b.q')}
print('현으로 끝나는 단어',[(w,[(s,V.get(s,'?')) for s in SRC_(w)] if 0 else V.get(w[0],'?')) for w in B]); H=[w for w in WW if '현' in acc[w] and w not in U0 and w[-1]!='현']; us=[]; t0=time.time()
for i in range(8):
    if time.time()-t0>50: break
    g=[];q=[]
    for w in H:
        if w in us: continue
        C.L.sett(2); r=C.L.ask2(U0+B+us+[w],w[-1])
        if r=='L': g.append(w)
        elif r=='?': q.append(w)
    print('쓴 답',us,'→ 이기는 답',g,'모름',q,'%.0f초'%(time.time()-t0),flush=True)
    if not g: break
    us+=g

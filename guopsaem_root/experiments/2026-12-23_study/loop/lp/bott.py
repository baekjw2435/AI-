"""병목 찾기: 면=패(B 승)를 기대하고 못 푼 자리를 외길로 따라 내려간다. A 차례: 안 풀린 수 모두 / B 차례: 반박 안 된 답 모두. bott.py 묶음(.) 물음초 총초 깊이"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from mkq import *
tr='흉 벨벳 플란넬 후란넬'.split(); S=sys.argv[1].split('.'); q=float(sys.argv[2]); T=float(sys.argv[3]); D=int(sys.argv[4])
e=Eng([],'./lp/coreP2',tt=11,opts='LIVE 300000;NOISE 3;SEED 1'); e.sett(q); B0=['면'+x for x in AL if x not in tr+S]; t0=time.time(); seen={}
def ask(u,y): return e.ask2(B0+u,y)
def mv(u,y): return [w for w in WW if y in acc[w] and w not in u and w not in B0]
def uniq(L):
    o={}
    for w in L: o.setdefault(w[-1],w)
    return L
def A(u,y,d): # A 차례, 기대 패
    if time.time()-t0>T: print('  '*d+'(시간)'); return
    un=[]
    for w in mv(u,y):
        r=ask(u+[w],w[-1])
        if r=='L': print('  '*d+'!! A가 이기는 수',w); return
        if r=='?': un.append(w)
    print('  '*d+f'A {y}: 안 풀린 수 {len(un)}: '+' '.join(un[:14]),flush=True)
    if d>=D: return
    for w in un[:3 if d<4 else 1]: B(u+[w],w[-1],d+1)
def B(u,y,d):
    if time.time()-t0>T: print('  '*d+'(시간)'); return
    un=[]
    for w in mv(u,y):
        r=ask(u+[w],w[-1])
        if r=='L': print('  '*d+f'{u[-1]} -> 풀림 {w}'); return
        if r=='?': un.append(w)
    print('  '*d+f'{u[-1]} -> B 남은 답 {len(un)}: '+' '.join(un[:12]),flush=True)
    if d>=D: return
    if len(un)==1: A(u+un,un[0][-1],d+1); return
    best=[]
    for w in un:
        if time.time()-t0>T: return
        c=[x for x in mv(u+[w],w[-1]) if ask(u+[w,x],x[-1])!='W']; best.append((len(c),w,c))
        if len(c)==0: break
    best.sort(key=lambda z:z[0]); print('  '*d+'   답별 안 풀린 상대 수: '+' | '.join(f'{w}:{n}('+' '.join(c[:4])+')' for n,w,c in best[:5]),flush=True)
    n,w,c=best[0]
    for x in c[:2]: B(u+[w,x],x[-1],d+2)
A([],'면',0); e.p.kill()

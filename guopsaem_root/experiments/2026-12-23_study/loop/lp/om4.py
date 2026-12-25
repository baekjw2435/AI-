"""om4.py 초 뿌리 가정 쓴단어 깊이 [첫수] : 줄인 판에서 이기는 쪽의 가장 작은 줄기를 보여 준다(지는 쪽 수는 모두)"""
import sys,time; sys.path.insert(0,'lp'); A=sys.argv[1:]; sys.argv=['x']
from mongp0 import *
r0=A[1]; U=[w for w in A[3].split(',') if w]; lab={c:'W' for c in A[2]}; b,E=small(r0,U,lab); e=eng.Eng(U+sorted(E),'./lp/coreP12j',secs=float(A[0]),tt=14,opts='SEMI 0'); fw=A[5].split(',') if len(A)>5 else []
def show(y,used,d,ind):
    if y in e.val: return
    r=e.ask2(used,y); mv=[w for w in out[y] if w in e.gi and w not in used]; seen=set(); res=[]
    for w in mv:
        k=e.gi[w]
        if k in seen: continue
        seen.add(k); s=e.ask2(used+[w],w[-1]); res.append((s,w,e.nodes))
    if r=='W':
        L=[(n,w) for s,w,n in res if s=='L']; print(' '*ind+f'{y} 이김: '+' '.join(w for n,w in sorted(L)[:8]))
        if not L or d<=0: return
        w=next((w for w in fw if w in [x for _,x in L]),min(L)[1]); print(' '*ind+'→ '+w); show(w[-1],used+[w],d-1,ind+2)
    elif r=='L':
        print(' '*ind+f'{y} 짐: 남은 수 '+' '.join(w for s,w,n in res))
        if d>0:
            for s,w,n in res: print(' '*ind+'· '+w); show(w[-1],used+[w],d-1,ind+2)
    else: print(' '*ind+y+' ?')
show(r0,[],int(A[4]),0)

"""되돌리기 제한: B는 면을 돌려주거나, 상대가 면을 되돌릴 수 없는 글자만 준다. 진짜 판에서 첫 단어 모임을 늘려 가며 A가 면을 받을 때 B가 이기는지. ret1.py 총초 물음초 허용글자들|- [씨앗]"""
import sys,time; sys.path[:0]=['.','lp']; from role import *; from mkq import *
T,q,al_=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3].strip('-'); sd=sys.argv[4] if len(sys.argv)>4 else '1'
R면={y for w in WW if w[-1]=='면' for y in acc[w]}; ban={w for w in WW if w[-1]!='면' and w[-1] in R면 and w[-1] not in al_}
ok=sorted({w[-1] for w in WW}-R면); print('B가 줄 수 있는 글자',len(ok),''.join(ok),'| 막은 단어',len(ban),flush=True)
R=Role('',ban,used0=[],tt=13,live=400000,opts=f'NOISE 3;SEED {sd}'); t0=time.time(); A='벨벳 흉 플란넬 후란넬'.split()
AL_=A+'착 접시험 억 쟁 절정쟁 회객 긍 혜 겅 벚 대칭 역첩 사포구름'.split()
def ask(S,t): return R.ask(['면'+x for x in AL_ if x not in S],'면',0,t)
print('하나씩:',end=' ')
for x in AL_[4:]: print(x+{'B':'승','A':'짐','?':'?'}[ask(A+[x],q)]+'%.1f'%R.sec,end=' ',flush=True)
print(); C=[x for x in AL_ if x not in A]
while C and time.time()-t0<T:
    g=None
    for x in list(C):
        if time.time()-t0>T: break
        r=ask(A+[x],q); 
        if r=='B': g=x; break
        if r=='A': print('   막으면 짐(어림): +',x,flush=True)
    if g: A.append(g); C.remove(g); print('%4.0f초 %d개 B 승(진짜): %s  %.1f초 노드 %dk'%(time.time()-t0,len(A),' '.join(A[4:]),R.sec,R.nodes//1000),flush=True)
    else: q*=2; print('   못 늘림, 물음 %.0f초로'%q,flush=True)

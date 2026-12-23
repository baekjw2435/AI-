"""되돌리기 제한으로 첫 단어 모임 키우기. retn.py 총초 물음초 풀어준단어,..|- 시작모임(.) 후보(.) [씨앗]"""
import sys,time; sys.path[:0]=['.','lp']; from role import *; from retb import *
T,q=float(sys.argv[1]),float(sys.argv[2]); fr=[w for w in sys.argv[3].split(',') if w!='-']; A=[x for x in sys.argv[4].split('.') if x!='-']; C=sys.argv[5].split('.'); sd=sys.argv[6] if len(sys.argv)>6 else '1'
R=Role('',ban(fr),used0=[],tt=14,live=600000,opts=f'NOISE 3;SEED {sd}'); t0=time.time(); bad={}
def ask(S,t): return R.ask(['면'+x for x in AL if x not in S],'면',0,t)
if A: print('시작',ask(A,30),'%.1f초'%R.sec,flush=True)
while C and time.time()-t0<T:
    g=None; nb=0
    for x in list(C):
        if time.time()-t0>T: break
        r=ask(A+[x],q)
        if r=='B': g=x; break
        if r=='A': nb+=1; bad[x]=len(A)
    if g: A.append(g); C.remove(g); print('%4.0f초 %d개 B 승(진짜): %s  %.1f초 노드 %dk'%(time.time()-t0,len(A),' '.join(A),R.sec,R.nodes//1000),flush=True)
    else:
        q*=2; print('%4.0f초 못 늘림 (지는 것으로 나온 것 %s), 물음 %.0f초로'%(time.time()-t0,' '.join(bad),q),flush=True)
        if nb==len(C): print('모두 막힘(어림)'); break
R.p.kill()

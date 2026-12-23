"""차례 구별 풀이기로 되살리기 계단: B에게 막은 단어를 끝까지 유지. rcl.py 막은단어+.. 항상뺀단어,.. 총초 목표초 [씨앗]"""
import sys,time; sys.path[:0]=['.','lp']; from role import *
ban=set(sys.argv[1].split('+')); fix=[w for w in sys.argv[2].split(',') if w not in('','-')]; T=float(sys.argv[3]); q=float(sys.argv[4]); sd=sys.argv[5] if len(sys.argv)>5 else '1'
H=['균현','덕산현','덕현','팡청현','궐획']; H=[w for w in H if w not in fix]; t0=time.time(); R=Role('',ban,used0=NM+G+fix,tt=12,live=350000,opts=f'SEED {sd}')
def go(rm,w,t):
    r=R.ask(rm+[w],w[-1],0,t); print('%4.0f 뺀 %s | %s %s %.1f초 노드 %dk'%(time.time()-t0,','.join(fix+rm) or '-',w,{'B':'B 승(진짜)','A':'깨짐(어림)','?':'?'}[r],R.sec,R.nodes//1000),flush=True); return r
for k in range(len(H)+1):
    rm=H[k:]; ok=0
    for w in ('늠름','첩첩','객객'):
        if time.time()-t0>T: break
        if go(rm,w,min(q,T-(time.time()-t0)+.1))=='B': ok+=1
    if not ok or time.time()-t0>T: break

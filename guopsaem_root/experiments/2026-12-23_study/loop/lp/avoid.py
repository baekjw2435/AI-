"""B(이기려는 쪽)가 상대에게 정한 글자들을 주지 않고 이기는가. avoid.py 총초 피할글자들 더쓴단어 목표..   (목표: 쓴단어>글자:차례)"""
import sys,time; sys.path[:0]=['.','lp']; from role import *
T,av,F,Q=float(sys.argv[1]),sys.argv[2].strip('-'),[w for w in sys.argv[3].split(',') if w not in('','-')],sys.argv[4:]; B0=NM+G+F; bs=set(B0)
bw={w for w in WW if (w[-1] in av and w[0]!=w[-1]) or (w[-1]=='팡' and w!='팡팡') or w in ('팡청현','궐획')}
R=Role('',bw,used0=B0,tt=12,live=300000); t0=time.time(); res={}; t=1.5
while time.time()-t0<T and len(res)<len(Q):
    for q in Q:
        if q in res or time.time()-t0>T: continue
        a,y=q.split('>'); y,b=y.split(':'); r=R.ask([w for w in a.split(',') if w],y,int(b=='B'),min(t,T-(time.time()-t0)+.1))
        if r!='?': res[q]=r; print('피함',av,'|',q,{'B':'B 승(진짜)','A':'못 이김(어림)'}[r],'%.1f초 노드 %dk (%.0f초)'%(R.sec,R.nodes//1000,time.time()-t0),flush=True)
    t*=2
print('피함',av,'모름',[q for q in Q if q not in res])

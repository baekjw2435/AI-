"""om5.py 씨앗 개수 초 : 표본 P마다 락에서 두 갈래(가: 상대가 면 / 나: 내가 현)를 이름표 짐작을 넣어 줄인 판에서 풀어 본다"""
import sys,time,random,pickle; sys.path.insert(0,'lp'); A=sys.argv[1:]; sys.argv=['x']
from mongp0 import *
PS=pickle.load(open('../../wf/c/P13.pkl','rb')); random.seed(int(A[0])); X=random.sample(PS,int(A[1])); sec=float(A[2]); G=A[3] if len(A)>3 else '꽝궤창락낙윤륜곤겸빠빙웅억촉현격객꽂'; tot={}
for p in X:
    P=list(dict.fromkeys(list(p[0])+[p[2]]+list(p[4])+['둑슨','슨몽','몽둥이춤','춤가락'])); o=[]
    for nm,add,r in (('가',['낙타사슴','슴뻑','뻑하면'],'면'),('나',['락톤','톤팡질팡','팡팡','팡청현'],'현')):
        if any(w in P for w in add): o.append(f'{nm} 못 씀'); continue
        U=P+add; lab={c:'W' for c in G if c!=r}; b,E=small(r,U,lab); w='L' if nm=='가' else 'W'
        if E is None: o.append(f"{nm} 규칙 {b['ans']}"+('◎' if b['ans']==w else '✗')); continue
        e=eng.Eng(U+sorted(E),'./lp/coreP12j',secs=sec,tt=10,opts='SEMI 0'); x=e.ask2([],r); o.append(f"{nm} {len(b['live'])}/{len(b['words'])} {x}{'◎' if x==w else '✗' if x!='?' else ''} {e.sec:.1f}초 {e.nb}"); e.p.kill()
    k='◎' if any('◎' in z for z in o) else '✗'; tot[k]=tot.get(k,0)+1
    print(k,len(P)-4,' | '.join(o),'|',' '.join(p[0][-3:]),p[2],' '.join(p[4]),flush=True)
print(tot)

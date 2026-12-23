"""문 뒤 두 단어 판에서 안 풀리는 자리를 따라 내려간다: 각 자리의 모든 수를 t초씩 묻고, 안 풀린 수로 내려간다."""
import sys,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from rf import du
W=open('dict.txt').read().split(); S,Y,t,T=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); C=Climb('./core','LIVE 100000',tt=8); C.vb=0; D=['꾼둑','둑슨','슨몽']; base=[w for w in FW if w[1:] not in (S,Y)]+D; t0=time.time()
C.ask(base+['면'+S],'면',3); C.ask(base+['면'+Y],'면',3)
line=['면'+S]; who=1 # 다음에 둘 사람: 1=B
def outs(y,us): return [w for w in W if (w[0]==y or w[0]==du(y)) and w not in us]
while time.time()-t0<T:
    y=line[-1][-1]; us=set(base+line); res={}
    for w in outs(y,us):
        if w[-1] in res and res[w[-1]][0]!='?': continue
        r=C.ask(base+line+[w],w[-1],t); res[w[-1]]=(r,w)
        if r=='L': break
    L=[w for r,w in res.values() if r=='L']; q=[w for r,w in res.values() if r=='?']; nW=sum(r=='W' for r,w in res.values())
    print('%3.0f'%(time.time()-t0),'B' if who else 'A',' '.join(line[-9:]),'|',y,'이기는 수',L,'지는 수',nW,'모름',q,flush=True)
    if L or not q: break
    # 가장 가망 있어 보이는(도착 글자 출구가 적은) 모름으로 내려감
    q.sort(key=lambda w:len(outs(w[-1],us))); line.append(q[0]); who^=1

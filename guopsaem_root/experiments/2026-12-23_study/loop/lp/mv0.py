"""mv0.py 이름 일꾼수 증명서 총초 새묶음 바탕 : 표준입력 "글자 쓴단어,.." 한 자리를, 비슷한 아는 증명 가운데 고칠 양이 적은 것을 골라 제대로(깊이 0 고치기) 옮긴다.
환경변수 LIVEW=살릴단어 NK=후보수 ONLY=L|W PT=후보마다 초"""
import sys,pickle
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; a_='if b in R or time.time()>te: continue'; assert a_ in s; s=s.replace(a_,'if b in R or time.time()>te or (mv is not None and dp==0 and b==rt): continue'); exec(s)
seed(); pf=parse(cert0); EXT=pf; ws=[w for w in ev('LIVEW','').split(',') if w]; cnt={g:len(pf.ws[g]) for g in {gi[w] for w in ws if w in pf.U}}; pre=collections.Counter(pf.pre); pre.subtract(cnt); pre=list(pre.elements()); C=Cores(pf,bytearray(len(pf.Y))); got=[]; NR[0]=Near(EXT); NR[0].a.r='?'; P('시작',len(pf.Y),len(Lib.Y),'막음',len(pre))
NS=len(Lib.Y)
for l in sys.stdin:
    if not l.strip(): continue
    y,u=l.split(); us=[gi[w] for w in u.split(',')]; ids=pre+us; t=time.time(); y=B.ix[y]; x=team(y,ids,4,t0+T)
    if not x:
        c=[]
        for b in NR[0].best(y,ids,int(ev('NK','12'))):
            if ev('ONLY') and 'LW'[NR[0].a.R[b]]!=ev('ONLY'): continue
            D,pp=plan(NR[0].a,ids,b,None); bot=0 if D is None else len(D); c.append((bot+30*(holes(NR[0].a,ids,D,pp) if D else 0),b,D,pp))
        c.sort(key=lambda z:z[0]); P('  후보',[(len(z[2] or ()),(z[0]-len(z[2] or ()))//30,'LW'[NR[0].a.R[z[1]]]) for z in c][:40])
        for n,b,D,pp in c:
            if time.time()>t0+T: break
            LAST[0]={}; x=repair(NR[0].a,None,min(t0+T,time.time()+float(ev('PT','600'))),0,name='옮김'+'LW'[NR[0].a.R[b]],mv=ids,pl=(b,D,pp))
            if x and x[1]>=0: break
            n0=len(Lib.Y); a=Lib.put(dump(NR[0].a,[(j,i) for _,j,i in LAST[0].values() if j>=0],True,True)[0],True) if LAST[0] else 0; push(n0); P('  실패, 남긴 상자',a); x=None
            if len(Lib.Y)-NS>500 and out!='-': P('  작은 묶음 저장',tailsave(NS,out))
    P(SL[y],u,'→',x and x[0],f'{time.time()-t:.1f}초',dict(SUB)); x and got.append((x[1],x[2]))
if got: Lib.put(dump(pf,got,True,True)[0],True)
if out!='-': P('저장',tailsave(NS,out))
C.stop()

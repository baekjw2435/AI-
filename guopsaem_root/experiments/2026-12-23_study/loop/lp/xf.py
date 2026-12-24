"""xf.py 이름 일꾼수 증명서 총초 새묶음 바탕 : 표준입력 "글자 쓴단어,.." 여러 줄을 '증명 옮기기'로 푼다. 살릴단어는 환경변수 LIVEW"""
import sys,pickle
s=open('lp/climb11.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); pf=parse(cert0); EXT=pf; ws=ev('LIVEW','').split(','); cnt={g:len(pf.ws[g]) for g in {gi[w] for w in ws if w in pf.U}}; skip=bytearray(len(pf.Y))
for b in deps(pf,cnt).tolist(): skip[b]=1
pre=collections.Counter(pf.pre); pre.subtract(cnt); pre=list(pre.elements()); C=Cores(pf,skip); NR[0]=None; got=[]; P('시작',len(pf.Y),len(Lib.Y),'막음',len(pre))
for l in sys.stdin:
    y,u=l.split(); ids=pre+[gi[w] for w in u.split(',')]; t=time.time(); y=B.ix[y]
    x=team(y,ids,3,t0+T); h='바로'
    if not x: NRB=NR[0] or Near(EXT); NR[0]=NRB; k=NRB.best(y,ids,int(ev('NK','4'))); P('  후보',[(SL[NRB.a.Y[b]]+'LW'[NRB.a.R[b]],len(D or ()) if (D:=plan(NRB.a,ids,b,60000)[0]) is not None else '큼') for b in k]); x=xfer(y,ids,min(t0+T,time.time()+float(ev('XT','60'))),0); h='옮김'
    P(SL[y],u,'→',x and x[0],h,f'{time.time()-t:.1f}초',dict(SUB)); x and got.append((x[1],x[2]))
if got and out!='-': a=Lib.put(dump(pf,got,True)[0]); pickle.dump((Lib.Y,Lib.R,Lib.CS,Lib.KD),open(f'lp/{out}.pkl','wb')); P('저장',a)
C.stop()

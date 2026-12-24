"""subq.py 이름 일꾼수 증명서 총초 새묶음 바탕 : 표준입력 "글자 쓴단어,.." 를 '거점 막고 풀어 되살리기'(sub)로 푼다"""
import sys,pickle
s=open('lp/climb12.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); pf=parse(cert0); EXT=pf; ws=[w for w in ev('LIVEW','').split(',') if w]; cnt={g:len(pf.ws[g]) for g in {gi[w] for w in ws if w in pf.U}}; skip=bytearray(len(pf.Y))
pre=collections.Counter(pf.pre); pre.subtract(cnt); pre=list(pre.elements()); C=Cores(pf,skip); NR[0]=None; got=[]; P('시작',len(pf.Y),len(Lib.Y),'막음',len(pre))
_r=repair; TM=float(ev('TM','8')); STALL=int(ev('STALL0','1'))
def repair(q,S,te,dp,*a,**k):
    t=time.time(); x=_r(q,S,te,dp,*a,**k)
    if dp>int(ev('DP','1')) or not S: return x
    P('  되살리기 단계',len(S) if S else '옮김',' '.join(B.g[g][0] for g in list(S)[-3:]),'기댐',len(deps(q,S)),'상자',len(q.Y),'→',x and x[0],f'{time.time()-t:.1f}초 메모리 {C.mem():.1f}G'); return x
for l in sys.stdin:
    y,u=l.split(); ids=pre+[gi[w] for w in u.split(',')]; t=time.time(); y=B.ix[y]
    x=team(y,ids,3,t0+T) or sub(y,ids,t0+T,int(ev('DP','1'))); P(SL[y],u,'→',x and x[0],f'{time.time()-t:.1f}초',dict(SUB)); x and got.append((x[1],x[2]))
if got and out!='-': a=Lib.put(dump(pf,got,True)[0]); pickle.dump((Lib.Y,Lib.R,Lib.CS,Lib.KD),open(f'lp/{out}.pkl','wb')); P('저장',a)
C.stop()

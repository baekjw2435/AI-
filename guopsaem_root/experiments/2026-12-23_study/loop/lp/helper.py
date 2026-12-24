"""helper.py 이름 일꾼수 증명서 총초 큰계산이름 바탕 : 큰 계산이 막힌 자리(lp/큰계산.stuck)를 받아 본떠 풀고, 푼 상자를 lp/큰계산.add.N.pkl로 놓는다.
환경변수 LIVEW=살릴단어 LIB=작은묶음 NK=후보수 PT=후보마다 초"""
import sys,pickle
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; a_='if b in R or time.time()>te: continue'; assert a_ in s; s=s.replace(a_,'if b in R or time.time()>te or (mv is not None and dp==0 and b==rt): continue'); exec(s)
seed(); pf=parse(cert0); EXT=pf; ws=[w for w in ev('LIVEW','').split(',') if w]; cnt={g:len(pf.ws[g]) for g in {gi[w] for w in ws if w in pf.U}}; pre=collections.Counter(pf.pre); pre.subtract(cnt); pre=list(pre.elements()); C=Cores(pf,bytearray(len(pf.Y))); got=[]; NR[0]=Near(EXT); NR[0].a.r='?'; P('시작',len(pf.Y),len(Lib.Y),'막음',len(pre))
big=out; tried=collections.Counter(); nf=0; blk=None
def give(rows):
    global nf
    if not rows: return
    nf+=1; f=f'lp/{big}.add.{nf:05d}'; pickle.dump(rows,open(f+'.tmp','wb'),4); os.replace(f+'.tmp',f+'.pkl')
def alive(): return subprocess.run(['pgrep','-f',f'climb1[0-9].py {big} '],stdout=subprocess.DEVNULL).returncode==0
while time.time()<t0+T and alive():
    try:
        z=open(f'lp/{big}.blk').read()
        if z!=blk: blk=z; pre=[gi[w] for w in z.split(',') if w in gi]; tried.clear(); P('막은 단어',len(pre),z[:80])
    except OSError: pass
    try: L=[l.strip() for l in open(f'lp/{big}.stuck') if l.strip()]
    except OSError: L=[]
    L=[l for l in L if tried[l]<2]; L.sort(key=lambda l:(tried[l],-l.count(',')))
    if not L: time.sleep(3); continue
    l=L[0]; tried[l]+=1; k=tried[l]; e=l[1]; u=l[3:].split(',') if len(l)>3 else []; y=B.ix[l[0]]; ids=pre+[gi[w] for w in u]; t=time.time(); x=team(y,ids,4*k,t0+T); best=NR[0]
    if not x:
        c=[]
        for b in best.best(y,ids,int(ev('NK','40'))):
            D,pp=plan(best.a,ids,b,None); bot=0 if D is None else len(D); c.append((bot+30*(holes(best.a,ids,D,pp) if D else 0),b,D,pp))
        c.sort(key=lambda z:z[0])
        for n,b,D,pp in c[:4*k]:
            if time.time()>t0+T or not alive(): break
            try:
                if l not in open(f'lp/{big}.stuck').read().split('\n'): break # 큰 계산이 그 사이에 풀었다
            except OSError: pass
            LAST[0]={}; x=repair(best.a,None,min(t0+T,time.time()+float(ev('PT','60'))*k),0,name='옮김'+'LW'[best.a.R[b]],mv=ids,pl=(b,D,pp))
            if x and x[1]>=0: break
            if LAST[0]: give(dump(best.a,[(j,i) for _,j,i in LAST[0].values() if j>=0],True)[0])
            x=None
    P(l[:2],'←',' '.join(u),'→',x and x[0],f'{time.time()-t:.1f}초'); x and give(dump(pf,[(x[1],x[2])],True)[0])
    if C.mem()>MEM: P('메모리 한도'); break
C.stop(); P('끝')

"""ringr.py 초 [증명파일] : 되돌이 묶기 판을 전용 풀이기 rg 로 푼다. 환경: PRE 바탕, BAN/MUST 짝 고르기, KEEP 짝을 지우지 않을 글자, EPS SUM LG"""
import sys,os,time,subprocess; sys.path[:0]=['.','lp','cross']; import ring; E=os.environ
def setup(base,home='면',ban='',must='',keep='',wS=.01,tl=20):
    b=ring.Board(base); r=ring.canon(b,home,tl,ban,must,wS)
    if r is None: return None
    f,S,P,rest,stt=r; K={b.ix[x] for x in keep if x in b.ix}; P2=[(g,v) for g,v in P if b.to[g] not in K]; rest=rest+[g for g,v in P if b.to[g] in K]; h=b.ix[home]; N=ring.check(b,home,S,P2,rest)-S; return b,S,P2,rest,N
def text(b,S,P,N,y,side,secs,fn='-'):
    left=list(b.cap)
    for g,v in P: left[g]-=1; left[v]-=1
    return f"{len(b.S)} {len(b.g)}\n"+'\n'.join(f"{len(b.src[g])} {' '.join(map(str,b.src[g]))} {b.to[g]} {left[g]}" for g in range(len(b.g)))+f"\n{len(N)} {' '.join(map(str,sorted(N)))}\n{len(S)} {' '.join(map(str,sorted(S)))}\n{y} {side} {secs} {fn}\n"+qe(b,P)
def qe(b,P):
    q=sorted({(s,b.to[g]) for p in P for g in p for s in b.src[g]}); return f"{len(q)} "+' '.join(f'{a} {z}' for a,z in q)+'\n'
def solve(b,S,P,N,y,side,secs,fn='-'):
    return subprocess.run([E.get('RG','lp/rg'),E.get('EPS','1.25'),E.get('SUM','0'),E.get('LG','23'),E.get('PC','15'),E.get('LOOP','1'),E.get('LA','1')],input=text(b,S,P,N,y,side,secs,fn),capture_output=True,text=True).stdout.strip().split('\n')
if __name__=='__main__':
    base=[w for w in E.get('PRE','').split(',') if w]; t=time.time(); r=setup(base,E.get('HOME_','면'),E.get('BAN',''),E.get('MUST',''),E.get('KEEP',''),float(E.get('WS','.01'))); b,S,P,rest,N=r; nm=lambda g:b.g[g][0]; print('글자',len(b.S),'묶음',len(b.g),'짝',len(P),'S',''.join(b.S[x] for x in S),'| N',''.join(b.S[x] for x in sorted(N)),'| 남은 갈림',' '.join(map(nm,rest)),f'{time.time()-t:.0f}초'); print('  짝',' '.join(nm(g)+'→'+nm(v) for g,v in P),flush=True)
    for l in solve(b,S,P,N,b.ix[E.get('HOME_','면')],1,float(sys.argv[1]),sys.argv[2] if len(sys.argv)>2 else '-'): print(l if not l.startswith('줄') else '줄 '+' '.join(('상' if q[-1]=='o' else '우')+':'+nm(int(q[:-1])) for q in l.split()[1:]))

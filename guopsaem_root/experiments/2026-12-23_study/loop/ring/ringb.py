"""ringb.py : 짝 깨기까지 넣은 되돌이 묶기(풀이기 rg6). setup6(바탕,홈,뺄 S,꼭 S,남길 글자,wS) → b,S,P,rest"""
import sys,os,time,subprocess,collections; sys.path[:0]=['.','lp','cross']; import ring; E=os.environ
def setup6(base,home='면',ban='',must='',keep='',wS=.01,tl=20,b=None):
    b=b or ring.Board(base); r=ring.canon(b,home,tl,ban,must,wS)
    if r is None: return None
    f,S,P,rest,stt=r; K={b.ix[x] for x in keep if x in b.ix}; P2=[(g,v) for g,v in P if b.to[g] not in K]; rest=rest+[g for g,v in P if b.to[g] in K]; ring.check(b,home,S,P2,rest); return b,S,P2,rest
def text6(b,S,P,y,side,secs,fn='-',used=()):
    st=list(b.cap); 
    for g in used: st[g]-=1
    for g,v in P: st[g]-=1; st[v]-=1
    assert min(st)>=0; vc=collections.Counter(P)
    return f"{len(b.S)} {len(b.g)} {len(vc)}\n"+'\n'.join(f"{len(b.src[g])} {' '.join(map(str,b.src[g]))} {b.to[g]} {b.cap[g]} {st[g]}" for g in range(len(b.g)))+'\n'+''.join(f"{g} {v} {c}\n" for (g,v),c in vc.items())+f"{len(S)} {' '.join(map(str,sorted(S)))}\n{y} {side} {secs} {fn}\n"
def solve6(b,S,P,y,side,secs,fn='-',used=()):
    q=subprocess.run([E.get('RG6','lp/rg7'),E.get('EPS','1.25'),E.get('SUM','0'),E.get('LG','23'),E.get('PC','15'),E.get('LOOP','1'),E.get('SPC','2')],input=text6(b,S,P,y,side,secs,fn,used),capture_output=True,text=True)
    if q.returncode or q.stderr: return ['!'+str(q.returncode)+q.stderr[-200:]]
    return q.stdout.strip().split('\n')
def line(b,l):
    m=len(b.g); o=[]
    return ' '.join(('상' if q[-1]=='o' else '우')+':'+(b.g[int(q[:-1])][0] if int(q[:-1])<m else ('깨기','깨기','없음','있음','나누기')[(int(q[:-1])-m)%5]) for q in l.split()[1:])
if __name__=='__main__':
    base=[w for w in E.get('PRE','').split(',') if w]; t=time.time(); h=E.get('HOME_','면'); b,S,P,rest=setup6(base,h,E.get('BAN',''),E.get('MUST',''),E.get('KEEP',''),float(E.get('WS','.01'))); nm=lambda g:b.g[g][0]; print('글자',len(b.S),'묶음',len(b.g),'짝',len(P),'S',''.join(b.S[x] for x in S),'| 남은 갈림',' '.join(map(nm,rest)),f'{time.time()-t:.0f}초'); print('  짝',' '.join(nm(g)+'→'+nm(v) for g,v in P),flush=True)
    for l in solve6(b,S,P,b.ix[h],1,float(sys.argv[1]),sys.argv[2] if len(sys.argv)>2 else '-'): print(l if not l.startswith('줄') else '줄 '+line(b,l))

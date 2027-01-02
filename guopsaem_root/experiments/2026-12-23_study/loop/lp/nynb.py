"""nynb.py 잎번호 [몇] : 방금 풀린 잎과 쓴 말이 가장 비슷한(같은 글자를 같은 쪽이 받은) 아직 안 풀린 잎을 가까운 순서로 적는다. 비는 마지막으로 잰 가까움 비"""
import json,collections,sys
x0=sys.argv[1]; K=int(sys.argv[2]) if len(sys.argv)>2 else 12; LF={str(d[0]):d for d in map(json.loads,open('lp/gr2.one'))}; Sy=json.load(open('lp/nylite.json'))['Sy']; PN={l.split()[0]:l.split() for l in open('lp/nyleaf.pn')}
no=set(open('lp/nyleaf.no').read().split()); cr={l.split()[0] for l in open('lp/gr2.crits')}; ok=set(open('lp/n2.ok').read().split()); d0=LF[x0]; c0=collections.Counter(d0[4]); R=[]
for x,d in LF.items():
    if x==x0 or x in no or d[1]!=d0[1] or d[3]!=d0[3] or not any(str(q[0]) in cr and str(q[0]) not in ok for q in d[5]): continue
    c=collections.Counter(d[4]); k=PN.get(x); R.append((sum((c-c0).values())+sum((c0-c).values()),x,len(d[4])-len(d0[4]),round((int(k[2])+1)/(int(k[1])+1),2) if k else None,float(k[3]) if k else 0,d[5][0][3]))
R.sort(key=lambda r:r[0]); print(Sy[d0[1]],d0[3],len(d0[4]),'같은 글자 잎',len(R)); [print(r) for r in R[:K]]

"""line.py : 빈 계산기로 줄기의 자리마다 2초씩 묻는다"""
import os,sys,subprocess; sys.path[:0]=['.','lp','cross']; import eng
E=os.environ; e=eng.Eng([],'./lp/coreZ64',secs=2,tt=6,opts='')
pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in E['BLK'].split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
e.p.stdin.write('-20 PNS 1 -20 PNQ 2000\n') if 0 else None
T=float(E.get('T','2'))
def ask(line,want=0):
    y=line[-1][-1]; u=pre+[e.gi[w] for w in line]; e.p.stdin.write(f"-60 {e.ix[y]} {len(u)} {' '.join(map(str,u))} 0 {T} {20000+want}\n"); e.p.stdin.flush(); r=e.p.stdout.readline().split(); return r[0],r[3]
for a in sys.argv[1:]:
    l=a.split(',')
    for i in range(int(E.get('FROM','6')),len(l)+1):
        p=l[:i]
        if p[-1][-1] not in e.ix: print(' '.join(p[-3:]),'→',p[-1][-1],'정해진 글자',e.val.get(p[-1][-1])); continue
        print(' '.join(p[-3:]),'→',p[-1][-1],*ask(p),flush=True)

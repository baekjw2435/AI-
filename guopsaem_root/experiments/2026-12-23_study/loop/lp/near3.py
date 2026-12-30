"""near2.py 상자파일들 줄기.. : 줄기(쉼표) 끝 자리의 가장 가까운 상자와 하나·둘만 어긋난 묶음"""
import sys,os,subprocess; PP=subprocess.Popen; sys.path[:0]=['.','lp','cross']; import eng,hl
eng.subprocess.Popen=hl.P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=PP; E=os.environ; F=sys.argv[1].split(',')
pre=[e.gi[w] for w in E['PRE'].split(',')]; bl=[e.gi[w] for w in E['BLK'].split(',') if w]; Q=[]
for l in sys.argv[2:]:
    ws=l.split(','); a=[len(g) for g in e.g]
    for g in pre+[e.gi[w] for w in ws]: a[g]-=1; assert a[g]>=0,(l,e.g[g][0])
    for g in bl: a[g]=0
    for r in (1,0): Q.append((l,r,f"{e.ix[ws[-1][-1]]} {r} {' '.join(map(str,a))}"))
fn=f'lp/near_{os.getpid()}.in'; open(fn,'w').write(f'{len(Q)} {len(e.g)}\n'+'\n'.join(q[2] for q in Q)+'\n')
R=subprocess.run(['lp/near3',fn,*F],capture_output=True,text=True).stdout.splitlines(); os.remove(fn)
for (l,r,_),s in zip(Q,R):
    print(l.split(',')[-1][-1],'이김' if r else '짐','…'+' '.join(l.split(',')[-4:]))
    for x in s.split('|')[1:]:
        t=x.split(); print('    ',t[0],t[1],t[2],'첫 수 '+e.g[int(t[3][1:])][0] if t[3]!='M-1' else '','어긋남:',' '.join(('없음:' if q[0]=='-' else '남음:')+e.g[int(q[1:])][0] for q in t[4:]))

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
R=subprocess.run(['lp/near1',fn,*F],capture_output=True,text=True).stdout.splitlines(); os.remove(fn)
for (l,r,_),s in zip(Q,R):
    a,b=s.split('||'); print(l.split(',')[-1][-1],'이김' if r else '짐','…'+' '.join(l.split(',')[-4:]),'|',' / '.join(x.strip() for x in a.split('|')[1:])); b=sorted(b.split(),key=lambda q:-int(q.split(':')[2]))[:8]
    if b: print('     하나만:',' '.join(('없음:' if q.split(':')[0]=='0' else '남음:')+e.g[int(q.split(':')[1])][0]+'×'+q.split(':')[2] for q in b))

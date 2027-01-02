"""sxtest.py 상자이름 : 계산기 하나를 따로 켜 상자를 걸고 색인을 만들어, 걸린 시간과 내용의 지문(SXH)을 적는다. SXMB=0 이면 옛 방법"""
import sys,os,time,re
sys.argv,ar=[sys.argv[0]],sys.argv[1:]
src=open('lp/hub6.py').read().split('\n')[:22]
sys.argv=['hub6.py',ar[0],'1']; open('/proc/self/oom_score_adj','w').write('900'); os.environ['SXH']='1'
code='\n'.join(src); i=code.index("SF=f'{L}{A}.hs.npz'"); head=code[:i]
t=time.time(); exec(compile(head.replace('#!','#'),'hub6머리','exec'))
allw={e.gi[w] for w in BLK}
for l in open(f'{L}{BN}.all'): allw|={e.gi[w.split('/')[0]] for w in l.split()}
def say(s): M.stdin.write(s+'\n'); M.stdin.flush()
import bxf
say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}"); f_,big=bxf.share(ar[1]); say(f'-61 {f_}'); print(M.stdout.readline().strip(),f'{time.time()-t:.0f}초',flush=True); big or os.remove(f_)
say('-76 lp/gr2.pv.ur 1000 48'); print('SXMB',os.environ.get('SXMB'),M.stdout.readline().strip(),M.stdout.readline().strip(),flush=True)
print(''.join(l for l in open(f'/proc/{M.pid}/status') if l.startswith(('VmHWM','RssAnon')))); print([l.strip() for l in open(f'/proc/{M.pid}/io') if l.startswith('read_bytes')]); M.kill()

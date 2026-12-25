"""stk.py 이름 [줄] : 마지막 진행 줄의 자리(수순)를 낱말로 적는다"""
import sys,re; sys.path.insert(0,'lp'); import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0
e=eng.Eng([],'x',secs=1,tt=6,opts=''); inv={}
for w,g in e.gi.items(): inv.setdefault(g,[]).append(w)
L=[l for l in open(f'lp/{sys.argv[1]}.err') if '초 증명상자' in l and '깊이 0/' not in l]; l=L[int(sys.argv[2]) if len(sys.argv)>2 else -1]
print(l.split(' 닫힘')[0]); print(' '.join('/'.join(inv[int(t.split(':')[0])][:2])+('*' if t.endswith('/-1') else '') for t in l.split(' :')[1].split()))

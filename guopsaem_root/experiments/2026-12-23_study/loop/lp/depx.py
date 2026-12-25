"""depx.py 증명.ck 목록이름 : 남은 단어마다 다시 풀어야 할 상자 수(전체, 처음 생긴 곳)를 적은 차례로 보인다"""
import sys,subprocess; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=_P
st=[l.split()[1] for l in open(f'lp/{sys.argv[2]}.st')]; rs=[st[int(i)-1] for i in open(f'lp/{sys.argv[2]}.ck.rest').read().split()]
o=subprocess.run(['lp/dep','lp/meta.txt',sys.argv[1]]+[str(e.gi[w.split('/')[0]]) for w in rs],capture_output=True,text=True).stdout.split('\n'); L=[]
for w,l in zip(rs,o): t=l.split(); L.append((int(t[2]),int(t[1]),int(t[3]),w.split('/')[0],' '.join(e.S[int(x.split(':')[0])]+'LW'[int(x.split(':')[1])]+x.split(':')[2] for x in t[4:])))
for x in sorted(L): print(f'{x[3]} 처음 {x[0]} (규칙 {x[2]}) 모두 {x[1]} | {x[4]}')

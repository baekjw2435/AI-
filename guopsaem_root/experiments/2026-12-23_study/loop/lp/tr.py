"""tr.py 이름 "수 수 .." 깊이 : 증명에서 그 길 뒤의 나무를 얕게 펼친다(이기는 쪽 답은 하나)"""
import sys; sys.path[:0]=['.','lp','cross']; import eng,base
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); B,root,par=base.load(f'lp/{sys.argv[1]}.ck'); x=root
for w in sys.argv[2].split():
    n=[z for g,z in B[x][2] if w in e.g[g]]
    if not n: print('없음',w,'여기서',e.S[B[x][0]]+'LW'[B[x][1]],[e.g[g][0] for g,z in B[x][2]]); sys.exit()
    x=n[0]
def go(x,d,ind):
    y,r,ks=B[x]
    if not ks: print(ind+'  (규칙)'); return
    for s,g,z in sorted(((base.size(B,z,20000),g,z) for g,z in ks),reverse=True):
        print(f"{ind}{'우리' if r else '상대'} {e.g[g][0]} ({s})"+('' if d>1 else ' …')); d>1 and go(z,d-1,ind+'  ')
go(x,int(sys.argv[3]),'')

"""triv.py 이름.. : 증명의 상자 수와 뿌리에서의 큰 줄기(가장 큰 갈래)를 보인다. 빈 증명을 가려내는 용도"""
import sys; sys.path[:0]=['.','lp','cross']; import eng,base
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts='')
for n in sys.argv[1:]:
    B,root,par=base.load(f'lp/{n}.ck'); x=root; L=[]
    while B[x][2] and len(L)<14: g,x=max(B[x][2],key=lambda t:base.size(B,t[1],3000)); L.append(e.g[g][0])
    print(n,'상자',len(B),'이길 쪽','우리' if B[root][1] else '상대','받은 글자',e.S[B[root][0]],'첫 갈래',len(B[root][2]),'| 줄기',' '.join(L),flush=True)

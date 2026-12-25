"""bxs.py 상자파일 글자 답(1/0) [몇개] : 그 글자의 상자들을 조건 수로 정렬해 보인다"""
import sys,struct,collections; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); G=e.g
def boxes(fn,y0=None,r0=None):
    d=open(fn,'rb').read(); m=struct.unpack_from('<i',d,0)[0]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4
    for _ in range(n):
        x,y,r,k=struct.unpack_from('<4i',d,p); p+=16; c=struct.unpack_from(f'<{k}i',d,p); p+=4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; K=struct.unpack_from(f'<{2*q}i',d,p); p+=8*q
        if (y0 is None or y==y0) and (r0 is None or r==r0): yield x,y,r,c,K
if __name__=='__main__':
    y=e.ix[sys.argv[2]]; r=int(sys.argv[3]); L=[(len(c),c,K) for x,_,_,c,K in boxes(f'lp/{sys.argv[1]}.ck',y,r)]; print('상자',len(L)); L.sort(key=lambda t:t[0]); h=collections.Counter(t[0]//5*5 for t in L); print('조건 수',sorted(h.items()))
    if L: print('보기',L[0][1][:12])

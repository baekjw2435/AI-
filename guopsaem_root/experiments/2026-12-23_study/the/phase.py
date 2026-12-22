"""위상 계단: 되돌리기 문을 쓴 뒤(P1)의 판을 먼저 풀고 처음 판(P0)을 푼다.
phase.py 글자들 P1초 P0초 총초 [K]"""
from sup import *
GK={'객':'객꾼','억':'억지꾼','쟁':'쟁기꾼','험':'험담꾼','긍':'긍휼 휼방지쟁 쟁기꾼','혜':'혜휼 휼방지쟁 쟁기꾼'}
G='둑슨 슨몽 몽탄면 꾼둑'
def run(letters,t1,t0,tot,K):
    T=time.time(); A=letters; left=lambda: tot-(time.time()-T); res={}
    def ask(X,D,t,tag,quiet=False):
        L.sett(t); r=L.ask2(U(','.join(X),D),'면'); res[(X,tag)]=r
        if not quiet or r=='W' : print(f'{time.time()-T:5.0f}s {tag:8} {",".join(X):12} {r} {L.sec:.1f}s 노드 {L.nodes} 규칙 {L.nb}',flush=True)
        return r
    for k in range(1,K):   # P1: 문 쓴 뒤
        for X in itertools.combinations(A,k):
            for z in [z for z in A if z not in X and z in GK]:
                if left()<0: return res
                D=' '.join(dict.fromkeys((G+' '+GK[z]).split())).split()
                ask(X,D,t1,'문:'+z,quiet=k==1)
    for k in range(1,K+1):
        for X in itertools.combinations(A,k):
            if left()<0: return res
            ask(X,[],t0,'처음',quiet=k==1)
    return res
if __name__=='__main__': run(sys.argv[1].split(','),float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]) if len(sys.argv)>5 else 3)

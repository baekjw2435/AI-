"""python3 lp/lem.py 이름 k|a [글자들] → 입력 파일. N판(면 단어 없음)"""
import sys; sys.path[:0]=['lp','cross']; from naive import *
def wr(fn,used,ys):
    us=set(used); al=[w for w in W if w not in us]; ix={s:i for i,s in enumerate(Sy)}; c=collections.Counter((tuple(sorted(ix[s] for s in acc[w] if s in ix)),ix[w[-1]]) for w in al); c={k:n for k,n in c.items() if k[0]}
    with open(fn,'w') as f:
        print(len(Sy),len(c),file=f); [print(len(s),*s,t,n,file=f) for (s,t),n in c.items()]; print(len(ys),file=f); [print(ix[y],y,file=f) for y in ys]
if __name__=='__main__':
    fn,v=sys.argv[1:3]; u=NM+G+(['꾼둑꾼둑'] if v=='k' else []); 
    if len(sys.argv)>3: ys=list(sys.argv[3])
    else: _,b,_,_=pred(u,{},loops=False); ys=[s for s in Sy if s not in b]
    wr(fn,u,ys); print(len(Sy),len(ys))

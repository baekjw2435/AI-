from pos import *
from lat import climb
def pdx(L): return L.last[L.last.index(' p '):].split(' rootbox')[0]
def kernel(L,U,S,Z,say=print):
    """푼 음절의 값으로 핵을 만든다: 이기는 음절로 가는 말을 지운다."""
    L.sett(0.05); val={y:L.ask2(U,y) for y in S if y not in Z}; Us=set(U)
    dele=[w for w in F if w not in Us and val.get(w[-1])=='W']; return val,dele
if __name__=='__main__':
    L=start(1,'1 5 1 1',exe='./rep3',tt=20); S=[s for s in L.b.S if s!='면']; t=time.time()
    k,h,ex=sys.argv[1],sys.argv[2].split(),sys.argv[3].split(); pre=float(sys.argv[4]); u,s=P[k]; U=REM+u+h+ex
    Z=climb(L,U,S,pre,0.4,t+999); print('%.0f'%(time.time()-t),'모름',len(Z),''.join(Z),flush=True)
    val,dele=kernel(L,U,S,Z); Us=set(U)|set(dele); print('지운 말',len(dele),'진 음절',''.join(y for y in val if val[y]=='L'))
    n=0
    for y in Z:
        o=[w for w in F if w[0] in (y,conv(y)) and w not in Us]; n+=len(o); print(y,'%d들어옴'%len([w for w in F if w[-1]==y and w not in Us]),' '.join(o))
    print('핵 단어',n)
    r=climb(L,list(Us),Z,20,2,time.time()+20); print('핵 판 모름',len(r),''.join(r),'%.0f'%(time.time()-t))
    L.sett(1); print(' '.join(y+L.ask2(list(Us),y)+(pdx(L) if y in r else '') for y in Z))

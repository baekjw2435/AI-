import sys; from c2 import *; from dead2 import reduce; from facts2 import play as pl0
_a=sys.argv; sys.argv=['x']; from cmp import *; sys.argv=_a
D=open('dict.txt').read().split(); M=ModelV3('\n'.join(D).encode(),len(D)); wg={}
for w in D: wg.setdefault(M.word_group(w),w)
def pred(s,U):
    """skeleton prediction for the receiver of s when U is used: 'L','W','고리','?' or decided; plus skeleton-good replies"""
    W=[w for w in D if w not in U]; v,W,_=reduce(W,s)
    if v!='?': return '확정'+v,[]
    m=ModelV3('\n'.join(W).encode(),len(W)); x,c,_=m.position({'initial_syllable':s,'history':[]}); c,st=m.normalize(x,c)
    if st!=-1: return '확정'+'LW'[st],[]
    g={}; 
    for w in W: g.setdefault(m.word_group(w),w)
    gs=[i for i in range(len(m.edges)) if c[i]]
    o=subprocess.run(['./play','1','9','1','1'],input=text(m,x,c),capture_output=True,text=True).stdout.split('\n')
    return {'0':'패','1':'승','2':'?','3':'고리(승)'}.get(o[0].split()[-1],o[0]),[g[gs[int(i)]] for i in o[1].split() if i.isdigit()]
if __name__=='__main__':
    secs=float(sys.argv[1]); k=int(sys.argv[2]); ban=tuple(sys.argv[3]) if len(sys.argv)>3 else ()
    W=reduce(D,'면')[1]; p=plan(W,'면',k,secs,3,ban)
    if not p or p=='time': print('모자란 수',k,'금지',ban,'불가능' if p is None else '시간 초과'); sys.exit()
    g,n=replay(W,'면',p[0],p[1]); print('모자란 수',k,'예약',len(p[0]),' '.join(f'{y}:{w}' for w,y in sorted(p[0],key=lambda t:t[1])),'| 모자람',p[2],'| 목표 자리',len(g))
    seen={}
    for y,U in sorted(g,key=lambda t:(t[0],len(t[1]))): seen.setdefault(y,[]).append(U)
    for y,L in seen.items(): r,go=pred(y,L[0]); print('  ',y,len(L),'자리 | 뼈대 예측',r,'권하는 응수',go,'| 예:',' '.join(sorted(L[0])))

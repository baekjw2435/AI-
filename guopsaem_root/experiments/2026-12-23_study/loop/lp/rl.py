import sys,time; sys.path[:0]=['lp']; from exp import *
class Rel(Duo):
    def __init__(s,B,VB=None,XA=(),tb=24):
        s.Sy,s.ix,s.g,s.A=B; g2=[]
        for k,L in s.g:   # 허용 단어와 아닌 단어를 다른 묶음으로
            for v in (1,0):
                for x in (1,0):
                    a=[w for w in L if (VB is None or w in VB)==bool(v) and (w in XA)==bool(x)]
                    if a: g2.append((k,a,(v,x)))
        s.g2=g2; s.gi={w:i for i,(k,L,v) in enumerate(g2) for w in L}; s.p=subprocess.Popen(['./lp/rel',str(tb)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
        s.p.stdin.write(f'{len(s.Sy)} {len(g2)}\n'+''.join(f"{len(k[0])} {' '.join(map(str,k[0]))} {k[1]} {len(L)} {v[0]} {v[1]}\n" for k,L,v in g2)); s.p.stdin.flush()
    def askb(s,used,y,bt,t):
        u=[s.gi[w] for w in used if w in s.gi]; s.p.stdin.write(f"{t} {s.ix[y]} {bt} {len(u)} {' '.join(map(str,u))}\n"); s.p.stdin.flush(); s.last=s.p.stdout.readline().strip(); return s.last.split()[0]
if __name__=='__main__':
    B=board(); A=B[3]; F1=[w for w in W if w in A and w[0]=='면']; mode=sys.argv[2]
    if mode=='all': VB=None
    else: # 고리, 면으로 가는 단어, 고리 없는 글자로 가는 단어
        lp={w[-1] for w in A if w[0]==w[-1] or du(w[-1])==w[0]}; VB={w for w in A if w[-1]=='면' or w[0]==w[-1] or du(w[-1])==w[0] or w[-1] not in lp}
    lo={w for w in A if w[0]==w[-1] or du(w[-1])==w[0]}; ls={w[-1] for w in lo}; ex=sys.argv[4]; XA={w for w in A if w[0]=='면'}
    if 'l' in ex: XA|=lo
    if 'm' in ex: XA|={w for w in A if w[-1]=='면'}
    if 'n' in ex: XA|={w for w in A if w[-1] not in ls}
    if 'a' in ex: XA=set(A)
    R=Rel(B,VB,XA); print(mode,ex,'허용 단어',sum(len(L) for k,L,v in R.g2 if v[0]),'/',len(A))
    for p in sys.argv[3].split(','):
        Y=['면'+x for x in p.split('+')]; r=R.askb([w for w in F1 if w not in Y],'면',0,float(sys.argv[1])); print('  ',p,R.last,flush=True)

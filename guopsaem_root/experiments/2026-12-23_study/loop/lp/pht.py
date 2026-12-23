import sys; sys.path[:0]=['lp','cross']; from naive import *; import subprocess,os; EXE=os.environ.get('PH','lp/ph')
def run(nm,U0,D,TL,ys,T,lim=50):
    AL=[w for w in W if w not in set(U0)]; IX={x:i for i,x in enumerate(Sy)}; inp=f'{len(Sy)} {len(AL)}\n'+'\n'.join(f"{len(x)} {' '.join(str(IX[y]) for y in x)} {IX[w[-1]]}" for w in AL for x in [[y for y in Sy if y in acc[w]]])+'\n'+'\n'.join(f'{IX[y]} {y}' for y in ys)+'\n'
    o=subprocess.run(['timeout',str(lim),EXE,str(D),str(TL)],input=inp,capture_output=True,text=True).stdout.strip().split('\n'); R=[l.split() for l in o if l]
    p=[r for r in R if int(r[2])>=0]; print(nm,'물음',len(R),'증명',len(p),'깊이별',dict(sorted(collections.Counter(int(r[2]) for r in p).items())),'이 방법으로 안 됨(끝까지 봄)',sum(r[2]=='-2' for r in R),'| 확인된 값과 어긋남',[r[0]+r[1]+T[r[0]] for r in p if r[0] in T and T[r[0]]!=r[1]],'| 새로 얻은 것',''.join(r[0] for r in p if r[0] not in T)[:200]); return R
if __name__=='__main__':
    S0=lambda f:{l.split()[0]:l.split()[1] for l in open(f).read().split('\n') if l}; K=S0('lp/nk.q'); A=S0('lp/na_1.q'); D,TL=int(sys.argv[1]),float(sys.argv[2])
    run('k형',NM+G+['꾼둑꾼둑'],D,TL,list(K),K); run('a형',NM+G,D,TL,list(K),A)

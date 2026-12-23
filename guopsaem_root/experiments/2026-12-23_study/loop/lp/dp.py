import sys,time; sys.path[:0]=['lp']; from exp import *
class Dfs(Duo):
    def __init__(s,B,exe='./lp/dfs'):
        s.Sy,s.ix,s.g,s.A=B; s.gi={w:i for i,(k,L) in enumerate(s.g) for w in L}; s.p=subprocess.Popen([exe,str(s.ix['면'])],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
        s.p.stdin.write(f'{len(s.Sy)} {len(s.g)}\n'+''.join(f"{len(k[0])} {' '.join(map(str,k[0]))} {k[1]} {len(L)}\n" for k,L in s.g)); s.p.stdin.flush()
if __name__=='__main__':
    B=board(); D=Dfs(B); F1=[w for w in W if w in B[3] and w[0]=='면']
    for p in sys.argv[2].split(','):
        Y=['면'+x for x in p.split('+')]; r=D.ask([w for w in F1 if w not in Y],'면',float(sys.argv[1])); print(p,D.last,flush=True)

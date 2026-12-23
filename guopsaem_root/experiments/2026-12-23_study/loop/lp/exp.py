"""선택권 상수판(1단계)을 duo 입력으로. python3 lp/exp.py 첫단어들 > 파일 ; 물음은 duoq()"""
import sys,collections,subprocess; sys.path[:0]=['.','cross','tri']; from clo import closure; from rf import du
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}
def board(keep=None,y0='면',ban='쩍'):
    import pickle,os
    f=f"lp/b_{'all' if keep is None else '_'.join(sorted(keep))}_{y0}_{ban}.pkl"
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    r=board_(keep,y0,ban); pickle.dump(r,open(f,'wb')); return r
def board_(keep=None,y0='면',ban='쩍'):
    st=[w for w in W if w not in M|{'꾼둑','둑슨'} and (keep is None or w[0]!='면' or w[1:] in keep)]
    val,A,R,G=closure(st,y0,99,{'꾼':'W','둑':'L'},ban=ban); Sy=sorted({s for s in R if val.get(s)!='W'}|{w[-1] for w in A})
    ix={s:i for i,s in enumerate(Sy)}; g=collections.OrderedDict()
    for w in W:
        if w in A:
            k=(tuple(ix[s] for s in Sy if (s==w[0] or s==du(w[0]) or du(s)==w[0]) and (s==w[0] or du(s)==w[0]) and val.get(s) is None),ix[w[-1]])
            if k[0]: g.setdefault(k,[]).append(w)
    return Sy,ix,list(g.items()),A
class Duo:
    def __init__(s,B,tb=23,duo=1,stat=1,gs=0,exe='./lp/duo_n'):
        s.Sy,s.ix,s.g,s.A=B; s.gi={w:i for i,(k,L) in enumerate(s.g) for w in L}
        s.p=subprocess.Popen([exe,str(tb),str(duo),str(stat),str(gs)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
        s.p.stdin.write(f'{len(s.Sy)} {len(s.g)}\n'+''.join(f"{len(k[0])} {' '.join(map(str,k[0]))} {k[1]} {len(L)}\n" for k,L in s.g)); s.p.stdin.flush()
    def ask(s,used,y,t):
        u=[s.gi[w] for w in used if w in s.gi]; s.p.stdin.write(f"{t} {s.ix[y]} {len(u)} {' '.join(map(str,u))}\n"); s.p.stdin.flush(); s.last=s.p.stdout.readline().strip(); return s.last.split()[0]
if __name__=='__main__':
    import itertools,time
    d,st,gs,T,t=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); B=board(); D=Duo(B,24,d,st,gs); F1=[w for w in W if w in B[3] and w[0]=='면']; print('글자',len(B[0]),'묶음',len(B[2]),'첫 단어',len(F1)); t0=time.time(); c=collections.Counter(); bad=[]; tt=0
    for k in (1,2,3):
        for Y in itertools.combinations(F1,k):
            if time.time()-t0>T: break
            t1=time.time(); r=D.ask([w for w in F1 if w not in Y],'면',t); c[k,r]+=1
            if r=='?' and k<3: bad.append(''.join(w[1:] for w in Y))
    print('두 판',d,'정적',st,'차례',gs,dict(c),'안 풀림',bad[:30],'%.0f초'%(time.time()-t0),D.last)

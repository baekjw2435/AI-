import sys; sys.path[:0]=['lp','cross']; from naive import *; import subprocess
def why(U0,used,y,D=14):
    AL=[w for w in W if w not in set(U0)]; IX={x:i for i,x in enumerate(Sy)}; AI={w:i for i,w in enumerate(AL)}
    inp=f'{len(Sy)} {len(AL)}\n'+'\n'.join(f"{len(x)} {' '.join(str(IX[z]) for z in x)} {IX[w[-1]]} {w}" for w in AL for x in [[z for z in Sy if z in acc[w]]])+'\n'+' '.join(Sy)+f"\n{len(used)} {' '.join(str(AI[w]) for w in used)}\n{IX[y]}\n"
    return subprocess.run(['timeout','40','lp/phw',str(D),'30','1'],input=inp,capture_output=True,text=True).stdout
if __name__=='__main__':
    v=sys.argv[1]; U0=NM+G+(['꾼둑꾼둑'] if v=='k' else []); print('\n'.join(l[:200] for l in why(U0,sys.argv[3:],sys.argv[2]).split('\n')[:45]))

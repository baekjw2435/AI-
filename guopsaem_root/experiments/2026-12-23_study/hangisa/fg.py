import sys,subprocess,collections; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); TY=D.TY; GN=[D.G[k] for k in TY]
def run(s,turn,fl,secs,lg=22,used=(),DD=D,ty=None):
    ty=ty or TY; i=f"{len(DD.SY)} {len(DD.HD)} {len(ty)}\n"+'\n'.join(f"{len(DD.H[c])} {' '.join(str(DD.HI[h]) for h in DD.H[c])}" for c in DD.SY)+'\n'+'\n'.join(f"{DD.HI[a]} {DD.I[b]} {len(DD.G[a,b])} {fl[j]}" for j,(a,b) in enumerate(ty))+f"\n{DD.I[s]} {turn} {secs} {lg} {len(used)} {' '.join(map(str,used))}\n"
    r=subprocess.run(['bash','-c','ulimit -s unlimited; exec ./fg'],input=i,capture_output=True,text=True,cwd='/tmp/claude-0/s/277957607726/scratchpad/hgs/fg'); l=r.stdout.splitlines()
    if not l: return ('죽음',0,0,None,r.stderr[-200:])
    a=l[0].split(); w=[int(x) for x in l[1].split()[5:]] if len(l)>1 else None; return a[0],int(a[1]),float(a[2]),w,(l[1].split()[:4] if len(l)>1 else None)

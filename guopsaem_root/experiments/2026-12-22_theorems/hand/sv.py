import sys, json, subprocess, os, tempfile
sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/verifier_v3'); sys.path.insert(0,'.')
sys.dont_write_bytecode=True
from verify_v3 import ModelV3
from lists import *
def val(W,s,cap=8):
    "exploration only: value of holding s with word list W (existing solver, not my checker)"
    if s not in {w[0] for w in W} and conv(s) not in {w[0] for w in W}: return 'L'
    M=ModelV3(('\n'.join(sorted(W))+'\n').encode(),len(W))
    v,c,_=M.position({'initial_syllable':s,'history':[]})
    core,st=M.normalize(v,c)
    if st!=-1: return 'W' if st else 'L'
    f=f'/tmp/claude-0/s/277957607726/scratchpad/theory/hand/_in{os.getpid()}.txt'; open(f,'wb').write(M.numeric_input(v,c))
    r=subprocess.run(['/home/user/AI-/.work/fast/solver_v6',f,'--seconds',str(cap),'--tt-mb','1024','--threads','1','--init','3','--eps','0.5'],capture_output=True,text=True)
    os.remove(f)
    j=json.loads([l for l in r.stdout.splitlines() if l.startswith('{"result')][-1])
    return {'win':'W','loss':'L'}.get(j['result'],'?')
def out(W,x): return [w for w in W if w[0] in (x,conv(x))]

import subprocess
def raw(inst,cap=2000000,to=50):
    "inst: list of (holder, wordlist). exhaustive raw values"
    inp='\n'.join(h+' '+' '.join(W) for h,W in inst)+'\n'
    return subprocess.run(['/tmp/claude-0/s/277957607726/scratchpad/theory/hand/raw',str(cap)],input=inp,capture_output=True,text=True,timeout=to).stdout.split()

"""independent confirmation: referee's own solver, UNREDUCED 2,276 list, only the first words of 면 restricted."""
import sys, os, itertools, time; os.chdir('/tmp/claude-0/s/277957607726/scratchpad/indep/numbers_r3'); sys.path.insert(0,'.'); sys.dont_write_bytecode=True
import run; run.EXE='./pn2'
F=[w for w in open('/home/user/AI-/.work/research/guopsaem_root/theory/2026-12-22/루트단어_2276.txt').read().split()]
NM={'사':'면사포구름','첩':'면역첩','험':'면접시험','객':'면회객','란':'면플란넬','후':'면후란넬','벨':'면벨벳','흉':'면흉','절':'면절정쟁'}; nm=lambda x: NM.get(x,'면'+x)
def val(S,secs):
    L=[w for w in F if w[0]!='면' or w in S]; return run.pn(L,'면',secs=secs,maxn=8000000)
if __name__=='__main__':
    t=time.time()
    for a in sys.argv[2:]: print(a,val({nm(x) for x in a.split(',')},float(sys.argv[1])),'%.0f'%(time.time()-t),flush=True)

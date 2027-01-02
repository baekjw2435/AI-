# gl.py 시작글자 이기려는쪽 층들 초 [미리 쓴 단어들(쉼표)] : 온전한 구없샘. 미리 쓴 단어가 홀수면 시작 차례가 바뀌므로 쪽은 '시작글자를 받은 쪽=0' 기준
import sys,subprocess,re,collections; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/hgs/lim'); import anydict as A
def eng():
    p='/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-23_study/loop/lp/dag.py'; ns={}; exec(open(p).read().split("if __name__")[0],ns); w,L,src=ns['board'](set()); H={l:sorted({x for x in {l,ns['conv'](l)}}) for l in L}; return A.Eng(w,H,1),w
if __name__=='__main__':
    MT="25"; e,W=eng(); s,lt,ks,T=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]); used=[x for x in (sys.argv[5] if len(sys.argv)>5 else '').split(',') if x]; s=used[-1][-1] if s=='@' else s; gi=[next(i for i,g in enumerate(e.G) if x in g) for x in used]; hub=sys.argv[6] if len(sys.argv)>6 else '면'
    print('글자',e.n,'묶음',len(e.G),'면 번호',e.ix['면'],'같은 번호',[c for c in e.ix if e.ix[c]==e.ix['면']],flush=True)
    c=e.inp+f'-2 {T}\n-20 HUB {e.ix[hub]}\n-20 LT {lt}\n'
    for k in ks.split(','): c+=f'-20 LK {k}\n{e.ix[s]} {len(gi)} {" ".join(map(str,gi))}\n'
    p=subprocess.Popen(['./coreL2',str(T),MT,'6000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); p.stdin.write(c); p.stdin.close(); i=0; K=ks.split(',')
    for l in p.stdout:
        if l[:1] in 'WLN?':
            print(s,used,'쪽',lt,f"{K[i]}층 {l[0]} 자리 {int(re.search(r'nodes (\d+)',l)[1]):,} 상자 {re.search(r'boxes (\d+)',l)[1]} {re.findall(r'([\d.]+)s p ',l)[0]}초 "+re.search(r'p \d+ d \d+',l)[0],flush=True); i+=1
            if l[:1] in '?WL': p.kill(); break
    if i<len(K): print('멈춤',p.wait())

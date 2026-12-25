"""xfall.py 이름 옛증명 일꾼 한도초 [번호..] : lp/이름.ctx 의 꽝 자리마다 옛 증명(락 자리, 둑지꽝·꽝꽝·꽝쇄·쇄쇄·쇄락 뒤)을 옮긴다. 결과 lp/이름_c번호.ck"""
import os,sys,time,subprocess
A,b,W,T=sys.argv[1:5]; W=int(W); T=float(T); C=[l.strip().split(',') for l in open(f'lp/{A}.ctx') if l.strip()]; idx=[int(i) for i in sys.argv[5:]] or list(range(len(C))); HE=os.environ['HE'].split(',')
st=[l.split()[1:] for l in open(f'lp/{b}.st') if len(l.split())>1]; rest=[int(i) for i in open(f'lp/{b}.ck.rest').read().split()] if st else []
G=[g.split('/')[0] for i in rest for g in st[i-1]]; trig='뉘우춤'
nb=b+'_t'
if not os.path.exists(f'lp/{nb}.ck'): os.link(f'lp/{b}.ck',f'lp/{nb}.ck')
al=open(f'lp/{b}.all').read().split(); 
open(f'lp/{nb}.all','w').write('\n'.join(al+([trig] if trig not in al else [])))
L=[trig]+[g for g in G if g!=trig]; open(f'lp/{nb}.st','w').write('\n'.join(f'{i+1} {w}' for i,w in enumerate(L))+'\n'); open(f'lp/{nb}.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(L)))+'\n')
run={}; q=list(idx); done={}
def up(n): return subprocess.run(['pgrep','-f',f'[l]p/ld.py {n} '],stdout=subprocess.DEVNULL).returncode==0
def look(n):
    try: s=open(f'lp/{n}.err',errors='replace').read()
    except Exception: return None
    r=[l for l in s.split('\n') if l.startswith('## 따라가기')]; return r[0] if r else None
while q or run:
    while q and len(run)<W:
        i=q.pop(0); n=f'{A}_c{i}'; u=','.join(HE+C[i]+['꽝꽝','꽝쇄','쇄쇄','쇄락']); open(f'lp/{n}.stf','w').write(trig+'\n'+(' '.join(L[1:])+'\n' if L[1:] else ''))
        for x in ('ck','err'): 
            if os.path.exists(f'lp/{n}.{x}'): os.remove(f'lp/{n}.{x}')
        subprocess.run(['bash','lp/rp.sh',n,nb,'락',u,str(T+60),'','0','',f'LT0 {T};CKS 0'],env=dict(os.environ,STF=f'lp/{n}.stf',CZ='./lp/coreZ48c'),stdout=subprocess.DEVNULL); run[i]=(n,time.time())
    time.sleep(2)
    for i,(n,t) in list(run.items()):
        r=look(n)
        if r or not up(n):
            if r and ' W ' in r[:12]: time.sleep(7)
            done[i]=r; print(i,f'{time.time()-t:.0f}초',(r or '결과 없음')[:110],'|',' '.join(C[i])[-60:],flush=True); subprocess.run(['bash','lp/stop.sh',n]); del run[i]
print('옮김',sum(bool(r) and ' W ' in r[:12] for r in done.values()),'/',len(idx))

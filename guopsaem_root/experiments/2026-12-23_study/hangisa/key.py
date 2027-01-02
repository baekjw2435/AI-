"""key.py 음절 파일 한도 : 아무것도 안 쓰인 판의 승패를 풀고, 단어 묶음을 하나씩 쓴 것으로 쳐서 승패가 뒤집히는지 본다. 정답지는 읽지 않는다"""
import sys,time,subprocess,json; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); s,fn,LIM=sys.argv[1],sys.argv[2],float(sys.argv[3]); t0=time.time(); e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1)
p=subprocess.Popen([A.build('coreW'),'1','30','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1); p.stdin.write(e.inp)
def ask(T,u): p.stdin.write(f'-2 {T}\n{e.ix[s]} {len(u)} '+' '.join(map(str,u))+'\n'); p.stdin.flush(); r=p.stdout.readline().split(); assert r,p.poll(); return r[0]
for T in (1,5,25,100,400): 
    base=ask(T,[]); 
    if base!='?': break
print(s,'바탕',base,f'{time.time()-t0:.1f}초',flush=True); ans={}; L=list(range(len(e.G)))
if base=="?": print("바탕을 못 풂"); sys.exit()
for T in (0.05,0.3,1,4,15):
    for g in L:
        if time.time()-t0>LIM: break
        r=ask(T,[g])
        if r!='?': ans[g]=r
    L=[g for g in L if g not in ans]; fl=[e.G[g][0]+('' if len(e.G[g])==1 else f'(묶음 {len(e.G[g])})') for g in ans if ans[g]!=base]; json.dump(dict(base=base,ans={e.G[g][0]:v for g,v in ans.items()},left=[e.G[g][0] for g in L]),open(fn,'w')); print(f'{time.time()-t0:.0f}초 한도 {T}: 답 {len(ans)}/{len(e.G)} 뒤집는 단어 {len(fl)} {fl}',flush=True)
    if not L or time.time()-t0>LIM: break

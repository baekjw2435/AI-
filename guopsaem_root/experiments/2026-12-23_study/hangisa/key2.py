"""key2.py 음절 k파일 몇째 몇개로 한도 : 아직 답이 없는 단어 묶음만 이어서 본다"""
import sys,time,subprocess,json; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); s,fn,i,n,LIM=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); t0=time.time(); e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1); K=json.load(open(fn)); GI={g[0]:j for j,g in enumerate(e.G)}; L=[GI[w] for w in K['left']][i::n]
p=subprocess.Popen([A.build('coreW'),'1','30','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1); p.stdin.write(e.inp); ans={}
def ask(T,u): p.stdin.write(f'-2 {T}\n{e.ix[s]} {len(u)} '+' '.join(map(str,u))+'\n'); p.stdin.flush(); r=p.stdout.readline().split(); assert r,p.poll(); return r[0]
print('바탕',ask(120,[]),round(time.time()-t0),flush=True)
for T in (3,10,30,100):
    for g in list(L):
        if time.time()-t0>LIM: break
        r=ask(T,[g])
        if r!='?': ans[e.G[g][0]]=r; L.remove(g); json.dump(dict(ans=ans,left=[e.G[g][0] for g in L]),open(f'{fn}.{i}','w'))
    print(f'{time.time()-t0:.0f}초 한도 {T}: 답 {len(ans)} 남은 {len(L)} 뒤집는',[w for w,v in ans.items() if v!=K["base"]],flush=True)
    if time.time()-t0>LIM or not L: break

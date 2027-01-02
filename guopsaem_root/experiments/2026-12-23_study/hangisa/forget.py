"""forget.py 음절 초 씨앗 : 마구 둔 수순으로 음절에 닿은 자리들을 풀고, 뒤집는 단어(k음절.json)의 상태만으로 답이 정해지는지 본다"""
import sys,time,subprocess,json,random,collections,tempfile; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); s,LIM,sd=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); rnd=random.Random(sd); e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1); GI={w:i for i,g in enumerate(e.G) for w in g}
p=subprocess.Popen([A.build('coreW'),'1','30','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1); p.stdin.write(e.inp+'-2 0.25\n'); K=json.load(open(f'k{s}.json')); base=K['base']; key=[GI[w] for w,v in K['ans'].items() if v!=base]; t0=time.time(); R=[]; seen=set(); q=0
while time.time()-t0<LIM:
    y=rnd.choice(list(D.T)); U=[]; us=set(); tgt=rnd.randint(3,30)
    while True:
        m=[w for w in D.T[y] if w not in us]
        if not m: break
        w=rnd.choice(m); U.append(w); us.add(w); y=w[-1]
        if y==s and len(U)>=tgt: break
    if y!=s or len(U)<tgt: continue
    u=sorted(GI[w] for w in U); 
    if tuple(u) in seen: continue
    seen.add(tuple(u)); p.stdin.write(f"{e.ix[s]} {len(u)} {' '.join(map(str,u))}\n"); p.stdin.flush(); r=p.stdout.readline().split()[0]; q+=1
    if r in 'WL': R.append((U,tuple(min(u.count(g),9) for g in key),r))
json.dump(R,open(f'f{s}_{sd}.json','w')); print(s,'물음',q,'푼 것',len(R),'승',sum(r=='W' for *_,r in R),'핵심 단어',len(key),flush=True)
pat=collections.defaultdict(collections.Counter); [pat[k].update([r]) for _,k,r in R]; mult=[c for c in pat.values() if sum(c.values())>1]
print('  무늬 수',len(pat),'| 두 번 이상 나온 무늬의 자리',sum(sum(c.values()) for c in mult),'그중 무늬의 다수 답과 같은 것',sum(max(c.values()) for c in mult),'| 답이 섞인 무늬',sum(len(c)>1 for c in mult),'/',len(mult))
z=pat[tuple([0]*len(key))]; print('  핵심 단어가 하나도 안 쓰인 자리',dict(z),'바탕은',base); o=collections.Counter(); [o.update([(sum(map(bool,k)),r)]) for _,k,r in R]; print('  쓰인 핵심 단어 수별 (승,패)',{n:(o[n,'W'],o[n,'L']) for n in sorted({a for a,_ in o})})
# 따로 만든 계산기 bx 로 몇 자리 확인
bad=ok=0
for U,_,r in rnd.sample(R,min(12,len(R))):
    f=tempfile.NamedTemporaryFile('w',suffix='.txt',delete=False); f.write(D.board(U)); f.close(); x=A.ask(A.build('bx'),f.name,[D.task(s)],1,LG='18')[D.task(s)]
    if x!='?': ok+=x==r; bad+=x!=r
print('  다른 계산기와 같음',ok,'다름',bad)

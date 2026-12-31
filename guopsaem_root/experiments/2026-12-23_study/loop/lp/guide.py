"""guide.py 이름 바탕 초 고르기 : 뿌리에서 내려가며 (1) 이미 가진 상자로 풀린 자리는 멈추고 (2) 우리 차례에는 뉘우춤을 막은 바탕판에서 이기는 답 하나만 고르고 (3) 상대 차례에는 모든 수를 본다. 바탕의 답이 통하지 않는 곳은 '우리가 뉘를 받은 자리'뿐이므로, 거기서 멈춰 적는다
고르기: j = 쟁볕을 먼저, n = 쟁볕은 다른 답이 없을 때만"""
import sys; A,BN,SEC,POL=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,'1','1']; s_=open('lp/pclimb2.py').read(); s_=s_[:s_.index("def kids(y,b):")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace("LM=float(LM)","LM=1.0"); exec(s_); SEC=float(SEC); T0=time.time(); import json
nw_=e.gi['뉘우춤']; nu=ix['뉘']; jb=e.gi['쟁볕']; OUT_=[[g for g in range(N) if y in src[g] and to[g]>=0] for y in range(len(Sy))]; NQ=0; pre0=collections.Counter(pre); capl=[c-pre0[g] for g,c in enumerate(cap)]; pl=len(pre); ps=' '.join(map(str,pre))
def batch(Q):      # Q: (글자, 덧쓴 단어들) -> L W ?
    global NQ
    R_=[]
    for i in range(0,len(Q),300):
        q=Q[i:i+300]; w.write(''.join(f"-60 {y} {pl+len(v)} {ps} {' '.join(map(str,v))} 0 0.0002 20000\n" for y,v in q)); w.flush(); R_+=[(r.readline().split() or ['!'])[0] for _ in q]
    NQ+=len(Q); return R_
def kids(y,v):
    c=collections.Counter(v); return [g for g in OUT_[y] if c[g]<capl[g]]
def add(v,g): return tuple(sorted(v+(g,)))
y0=int(Y[o.root]); LY=[(y0,())]; role=1; seen=set(LY); LEAF=[]; bad=0; dep=0; tot=[0,0]; ch=collections.Counter(); par={}
print('뿌리',Sy[y0],batch([(y0,())]),batch([(y0,(nw_,))]))
CH=int(os.environ.get('CH','4000')); stk=[(1,LY)]; MAXD=0; tl=time.time()
while stk and time.time()-T0<SEC:
    role,F=stk.pop()      # 깊이 먼저, 묶음으로
    if len(F)>CH: stk.append((role,F[CH:])); F=F[:CH]
    tot[role]+=len(F); nx=[]
    if role==0:
        K=[(to[g],add(v,g),(y,v)) for y,v in F for g in kids(y,v)]; K=[k for k in K if (k[0],k[1],1) not in seen]; a=batch([(k[0],k[1]) for k in K])
        for k,q in zip(K,a):
            if q=='W' or (k[0],k[1],1) in seen: continue
            seen.add((k[0],k[1],1)); par[k[0],k[1]]=k[2]
            if q=='L': bad+=1; continue
            if k[0]==nu: LEAF.append((k[0],k[1])); continue
            nx.append((k[0],k[1]))
    else:
        K=[]; I=[]
        for y,v in F:
            i=len(K); K+=[(to[g],add(v,g),g) for g in kids(y,v)]; I.append((i,len(K)))
        b=batch([(k[0],k[1]+(nw_,)) for k in K]); T=[t for t in range(len(K)) if b[t]=='L']; a=dict(zip(T,batch([K[t][:2] for t in T])))      # 바탕판에서 이기는 답만 진짜 판에서 확인한다
        un=[(f,i,j) for f,(i,j) in zip(F,I) if not any(a.get(t)=='L' for t in range(i,j))]
        for f,i,j in un:
            c=[t for t in range(i,j) if b[t]=='L' and a[t]!='W']
            if not c: ch['바탕 답 없음 '+Sy[f[0]]]+=1; continue
            c.sort(key=lambda t:((K[t][2]==jb)==(POL=='n'),len(kids(K[t][0],K[t][1])))); t=c[0]; ch[('여럿' if len(c)>1 else '하나뿐')]+=1
            if K[t][2]==jb: ch['쟁볕 고름'+('(하나뿐)' if len(c)==1 else '')]+=1
            z=(K[t][0],K[t][1])
            if (z[0],z[1],0) not in seen: seen.add((z[0],z[1],0)); par[z]=f; nx.append(z)
    if nx: stk.append((1-role,nx))
    if time.time()-tl>20: tl=time.time(); print(f'{tl-T0:.0f}초 물음 {NQ} 우리 {tot[1]} 상대 {tot[0]} 뉘 {len(LEAF)} 기다림 {sum(len(f) for _,f in stk)} 깊이 {max((len(f[0][1]) for _,f in stk),default=0)}',flush=True)
print('끝까지 봄' if not stk else f'시간 다 씀(남은 묶음 {len(stk)}, 자리 {sum(len(f) for _,f in stk)})',f'{time.time()-T0:.0f}초 물음 {NQ} 본 자리: 우리 차례 {tot[1]} 상대 차례 {tot[0]} 꼭 풀 뉘 자리 {len(LEAF)} 바탕과 다른 답 {bad}',dict(ch))
d=[len(v) for _,v in LEAF]; print('뉘 자리에서 쓴 단어 수',np.percentile(d,[0,10,25,50,75,90,100]) if d else '')
def tr(z):
    p=[]
    while z in par: q=par[z]; c=collections.Counter(z[1]); c.subtract(q[1]); p.append(nm(next(g for g in c if c[g]>0))); z=q
    return p[::-1]
LEAF.sort(key=lambda z:len(z[1])); [print('  ',len(z[1]),' '.join(tr(z))[-200:]) for z in LEAF[:4]]; json.dump([[list(z[1]),tr(z)] for z in LEAF],open(f'lp/guide_{POL}.json','w'),ensure_ascii=False); w.close()

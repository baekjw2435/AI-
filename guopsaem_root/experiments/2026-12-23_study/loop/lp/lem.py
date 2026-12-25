"""lem.py 단어 초 몇개 상자,.. [씨앗] : 상대가 그 단어를 낸 자리를 무작위 놀이로 만들어 받은 쪽이 늘 이기는지 본다 (다른 남은 단어는 막음)"""
import sys,os,struct,random,time,subprocess,collections; sys.path[:0]=['.','lp','cross']; import eng; from naive import acc
w0,sec,K,bx=sys.argv[1:5]; sec=float(sec); K=int(K); random.seed(int(sys.argv[5]) if len(sys.argv)>5 else 1); bn='r0b'; TT=float(os.environ.get('TT','60')); t0=time.time()
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0"
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); e=eng.Eng([],'./lp/coreZ48c',secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P; G=e.g; gi=e.gi
st=[l.split()[1:] for l in open(f'lp/{bn}.st')]; W=[g.split('/')[0] for i in open(f'lp/{bn}.ck.rest').read().split() for g in st[int(i)-1]]; live=set(os.environ.get('CLS',w0).split(',')); blk=[w for w in W if w not in live]; al={gi[w] for w in W}
for b in [bn]+bx.split(','): al|={gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x_=sorted(al); e.p.stdin.write(f"-63 {len(x_)} {' '.join(map(str,x_))}\n")
for b in bx.split(','):
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/lem{os.getpid()}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
AN=os.environ.get('ANY'); FO=[gi[w] for w in os.environ.get('VIA','').split(',') if w]; pre=[gi[w] for w in '꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')]; bg={gi[w] for w in blk}; out=collections.defaultdict(list)
for g,ws in enumerate(G):
    if g in bg: continue
    for y in acc[ws[0]]: out[y].append(g)
c0=collections.Counter(pre); g0=gi[w0]; a0=[y for y in out if g0 in out[y]]
def play():
    c=collections.Counter(c0); y='락'; mine=True; ph=[]
    while True:
        mv=[g for g in out[y] if c[g]<len(G[g]) and not (g==g0)]
        if FO and y in [G[g][0][0] for g in FO]:
            q=[g for g in FO if G[g][0][0]==y and c[g]<len(G[g])]
            if q and random.random()<0.8: g=random.choice(q); c[g]+=1; ph.append(g); y=G[g][0][-1]; mine=not mine; continue
        if (AN or not mine) and y in a0: 
            if random.random()<0.7: return ph+[g0]
        if not mv: return None
        g=random.choice(mv); c[g]+=1; ph.append(g); y=G[g][0][-1]; mine=not mine
R=collections.Counter(); LL=collections.Counter(); bad=[]; tt=[]; n=0; ids=collections.Counter()
bl=[g for g in bg for _ in range(len(G[g]))]
while n<K and time.time()-t0<TT:
    p=play()
    if not p: continue
    n+=1; pp=pre+bl+p; t=time.time(); e.p.stdin.write(f"-60 {e.ix[w0[-1]]} {len(pp)} {' '.join(map(str,pp))} 0 {sec} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); R[a[0]]+=1; LL[len(p)//20*20,a[0]]+=1; tt.append(time.time()-t); ids[a[2]]+=1
    if a[0]!='W': bad.append((a[0],[G[g][0] for g in p]))
print(w0,'놀이',n,dict(R),'걸린 시간 가운데값',round(sorted(tt)[len(tt)//2],4) if tt else '','서로 다른 상자',len(ids)); print('길이별',sorted(LL.items())); 
for r,p in bad[:3]: print(r,len(p),' '.join(p)[-300:])
e.p.kill()

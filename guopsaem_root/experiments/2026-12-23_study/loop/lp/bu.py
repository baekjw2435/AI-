"""bu.py 몫/전체 초 저장이름 빌릴상자,.. [막을 단어,..] : 바탕(r0b)의 면 자리들을 작은 것부터, 남은 단어를 거의 다 살린 판에서 푼다"""
import sys,struct,os,time,subprocess,collections; sys.path[:0]=['.','lp','cross']; import eng,base
pt,T,sv,bx=sys.argv[1:5]; BLK=(sys.argv[5] if len(sys.argv)>5 else '럼푼,뮈쌈,늠급,벅구춤').split(','); I,NN=map(int,pt.split('/')); T=float(T); bn=os.environ.get('BASE','r0b')
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0;"+os.environ.get('OP','')
err=open(f'lp/{sv}.err','w'); P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=err)); e=eng.Eng([],os.environ.get('EXE','./lp/coreZ48c'),secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P; nm=lambda g:'/'.join(e.g[g])
allw={e.gi[w] for w in BLK if w}
for b in [bn]+[b for b in bx.split(',') if b]: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x=sorted(allw); e.p.stdin.write(f"-63 {len(x)} {' '.join(map(str,x))}\n"); t0=time.time()
for b in bx.split(','):
    if not b: continue
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; LR=[r for r in struct.unpack_from(f'<{2*m}i',hb,4)[1::2]]; t=f'lp/{sv}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
B,root,par=base.load(f'lp/{bn}.ck'); me=e.S.index('면'); N=[x for x in par if B[x][0]==me and B[x][1]==0]; sz={x:base.size(B,x,60000) for x in N}; ln={x:len(base.path(par,x)) for x in N}; N.sort(key=lambda x:(-ln[x],sz[x]))
pre=[e.gi[w] for w in '꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')]+[g for w in BLK if w for g in [e.gi[w]] for _ in range(len(e.g[g]))]; bs=set(pre)
def ask(x,s):
    pp=[g for g in pre]+base.path(par,x); c=collections.Counter(pp)
    if any(c[g]>len(e.g[g]) for g in c): return None
    e.p.stdin.write(f"-60 {B[x][0]} {len(pp)} {' '.join(map(str,pp))} 0 {s} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); return (a[0],int(a[2])) if a[0] in 'WL' else None
ok={}; fl=[]; todo=N; 
for x in N:                      # 이미 덮인 자리
    a=ask(x,0.0005)
    if a: ok[x]=a[1]; a[0]=='W' and fl.append(x)
print(f'{sv} 면 자리 {len(N)} 처음부터 덮인 것 {len(ok)} 뒤집힌 것 {len(fl)} {time.time()-t0:.0f}초',flush=True); todo=[x for x in N if x not in ok]; n0=len(ok)
for s in (0.2,1,4,15,60,240):
    L=todo[I::NN] if s<=1 else todo; r=[]; mis=0
    if s>1: L=L[I::NN]
    for x in L:
        if time.time()-t0>T: break
        a=ask(x,0.0005) or ask(x,s)
        if a: ok[x]=a[1]; a[0]=='W' and fl.append(x); mis=0
        else: r.append(x)
    todo=[x for x in todo if x not in ok]
    print(f'{sv} 한도 {s} 푼 것 {len(ok)-n0} 남은 것 {len(todo)} {time.time()-t0:.0f}초',flush=True)
    if time.time()-t0>T: break
for x in fl[:5]: print('뒤집힘',' '.join(nm(g).split('/')[0] for g in base.path(par,x))[:300])
todo.sort(key=lambda x:-ln[x]); print('안 풀린 것 길이별',sorted(collections.Counter(ln[x]//4*4 for x in todo).items(),reverse=True),'모두',sorted(collections.Counter(ln[x]//4*4 for x in N).items(),reverse=True)); [print('  ',ln[x],e.S[B[x][0]],' '.join(nm(g).split('/')[0] for g in base.path(par,x))[:260]) for x in todo[:3]]
if ok: ids=sorted(set(ok.values())); e.p.stdin.write(f"-64 lp/{sv}.ck {len(ids)} {' '.join(map(str,ids))}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{sv}.all','w').write('\n'.join(nm(g) for g in x_)) if (x_:=sorted(allw)) else 0
e.p.kill(); print(sv,'저장',os.path.getsize(f'lp/{sv}.ck')//1000000,'MB')

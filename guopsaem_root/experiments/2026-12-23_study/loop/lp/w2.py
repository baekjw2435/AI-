"""w2.py 총초 자리당초 [남긴것파일] : two.pkl의 ~꽝 자리마다 세계 2(꽝꽝 꽝쇄를 다 쓴 판)의 쇄를 작은 사전(~꽝 없음, ~꽝을 낼 수 있는 글자로 가는 단어 없음)에서 푼다. W면 그 ~꽝은 지는 수"""
import sys,pickle,subprocess,time,collections
T_,sec=float(sys.argv[1]),float(sys.argv[2]); Z=pickle.load(open('lp/pb6.av.pkl','rb')); SL,G,gi,src=Z['SL'],Z['g'],Z['gi'],Z['src']; ix={x:i for i,x in enumerate(SL)}; D=pickle.load(open('lp/two.pkl','rb')); av=D['av']; last=[G[g][0][-1] for g in range(len(G))]
KW={'멩꽝':'멩','푼체꽝':'푼','학산꽝':'학','꿍꽝':'꿍','꿍꽝꿍꽝':'꿍','또꼬냥꽝':'또','또꼬망꽝':'또','둑지꽝':'둑'}
gb=[list(range(len(G)))]
p=subprocess.Popen(['nice','-n','8','./lp/coreP6n',str(sec),'6','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
p.stdin.write(f'{len(SL)} {len(G)}\n'+''.join(f"{len(src[g])} {' '.join(map(str,src[g]))} {ix[last[g]]} {len(G[g])} {max(0,av[g])}\n" for g in range(len(G))))
def ask(y,u):
    p.stdin.write(f"{ix[y]} {len(u)} {' '.join(map(str,u))}\n"); p.stdin.flush(); return p.stdout.readline().split()[0]
try: res=pickle.load(open('lp/w2.pkl','rb'))
except OSError: res={}
Q=[]
for y,pt,v1,v2,op,j in D['pos']:
    for w in op+(['둑지꽝'] if j else []): Q.append((y,pt,w,v1))
Q=[q for q in Q if q[2] not in('꿍꽝꿍꽝','또꼬망꽝')]; Q.sort(key=lambda q:len(q[1])); t0=time.time(); c=collections.Counter(); n=0
for y,pt,w,v1 in Q:
    k=(pt,w)
    if res.get(k,'?')!='?': c['전에 '+res[k]]+=1; continue
    if time.time()-t0>T_: break
    dj=gi['둑지꽝']; a=list(av)
    for g in pt: a[g]-=1
    SK={s for x,s in KW.items() if x not in(w,'둑지꽝')}|({'둑'} if a[dj]>0 and w!='둑지꽝' else set())
    if w=='꿍꽝': SK.add('꿍')
    if w=='또꼬냥꽝': SK.add('또')
    u=list(pt)+[gi['꽝꽝'],gi['꽝쇄']]
    for g in range(len(G)):
        if last[g] in SK: u+=[g]*a[g]
    if w=='둑지꽝': u.append(dj)
    r=ask('쇄',u); res[k]=r; c[w,r]+=1; n+=1
print(len(Q),dict(c),f'{time.time()-t0:.0f}초'); pickle.dump(res,open('lp/w2.pkl','wb')); p.kill()
bad=[(pt,w,res[pt,w]) for y,pt,w,v1 in Q if res.get((pt,w)) in('?','L')]
for pt,w,r in bad[:12]: print(r,w,'←',' '.join(G[g][0] for g in pt))

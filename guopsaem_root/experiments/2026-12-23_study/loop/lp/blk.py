"""blk.py 초 세계 단어,.. : 형세가 뒤집힌 판(쓴 단어 목록 뒤)에서 쇄를, 허브로 가는 단어를 막은 정도를 달리하며 푼다"""
import sys,pickle,subprocess,time
sec,wd,ws=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3].split(',')
Z=pickle.load(open('lp/pb6.av.pkl','rb')); SL,G,gi,src=Z['SL'],Z['g'],Z['gi'],Z['src']; ix={x:i for i,x in enumerate(SL)}; a0=[max(0,x) for x in pickle.load(open('lp/two.pkl','rb'))['av']]; last=[g[0][-1] for g in G]
for w in ws+['꽝쇄']+(['꽝꽝'] if wd==2 else []): a0[gi[w]]-=1
if wd==2:
    for g in range(len(G)):
        if last[g] in '멩푼꿍또학': a0[g]=0
def run(bl,q=('쇄',),s=None):
    a=[0 if last[g] in bl else a0[g] for g in range(len(G))]
    p=subprocess.Popen(['nice','-n','8','./lp/coreP6n',str(s or sec),'4','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
    p.stdin.write(f'{len(SL)} {len(G)}\n'+''.join(f"{len(src[g])} {' '.join(map(str,src[g]))} {ix[last[g]]} {len(G[g])} {a[g]}\n" for g in range(len(G)))); o=[]
    for y in q:
        t=time.time(); p.stdin.write(f"{ix[y]} 0 \n"); p.stdin.flush(); r=p.stdout.readline().split(); o.append((y,r[0] if r else 'X',round(time.time()-t,1)))
    p.stdin.close(); p.kill(); return o
if __name__=='__main__':
    for bl in sys.argv[4].split(','):
        print('막은 끝 글자',bl,'막은 단어',sum(a0[g] for g in range(len(G)) if last[g] in bl),run(bl),flush=True)

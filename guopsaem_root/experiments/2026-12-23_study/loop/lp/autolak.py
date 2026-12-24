"""autolak.py 막힌목록 이름앞 되살리기초 한도개수 "바탕 묶음들" [일꾼] : '지는 쪽이 X락을 내면' 때문에 막힌 자리마다 락톤 톤팡질팡 뒤 팡에서 두 갈래(ㄱ 팡청현: 상대가 현, ㄴ 팡팡 팡청현: 내가 현)를
지는 단어를 막은 작은 판에서 먼저 풀어 이기는 쪽을 고르고, 그쪽만 되살린다(lad.sh). 환경 OTH=더 막은 단어 파일, BASEU=처음 쓴 단어, SKIPN=건너뛸 줄 수"""
import sys,subprocess,os; sys.path.insert(0,'lp'); from red10 import *
f,pre,T,N,L=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5]; NW=sys.argv[6] if len(sys.argv)>6 else '1'
C=os.environ.get('BASEU',"홍대둑,둑슨,슨몽,몽둥이춤,춤가락,낙타사슴,슴뻑,뻑하면").split(','); O=[w for w in open(os.environ.get('OTH','lp/dc_oth.txt')).read().strip().split(',') if w]; ok=[]; n=0; A="꽝W,윤W,륜W,궤W,창W,곤W,겸W,락W,낙W"
def lad(nm,r,U,t0,t1): return subprocess.run(['bash','lp/lad.sh',nm,r,','.join(U),A,str(t0),str(t1),','.join([L]+ok) if t1 else '',NW],capture_output=True,text=True,env={**os.environ,'ONLY0':'' if t1 else '1'}).stdout
def ans(o):
    for l in o.split('\n'):
        if ' 답 ' in l: return l.split(' 답 ')[1].split()[1]
    return '?'
for l in open(f).read().strip().split('\n')[int(os.environ.get('SKIPN','0')):]:
    if n>=N: break
    y=l[0]; p=l[3:].strip().split(','); w=[x for x in out[y] if x[-1]=='락' and x not in p]
    if not w or '락톤' in p: print('건너뜀',l[:60]); continue
    nm=f'{pre}{n}'; n+=1; U=C+O+p+[w[0],'락톤','톤팡질팡']; r=[]; v=ans(lad(nm+'q','현',U+['팡팡','팡청현'],60,0)); z=ans(lad(nm+'p','현',U+['팡청현'],60,0))
    E=['팡팡','팡청현'] if v=='W' else ['팡청현'] if z=='L' else None
    if E is None: print(nm,y,w[0],'둘 다 안 됨',v,z,flush=True); continue
    o=lad(nm,'현',U+E,60,int(T)); s=[x for x in o.split('\n') if '되살림' in x or '끝' in x]; print(nm,y,w[0],','.join(p)[-34:],'| 내가 현',v,'상대가 현',z,'| 고른 것',E[0],'|',' '.join(x.strip()[:14]+' '+x.split('→')[-1][:30] for x in s),flush=True)
    if os.path.exists(f'lp/{nm}b.lib.xz'): ok.append(nm+'b')
print('묶음',','.join(ok))

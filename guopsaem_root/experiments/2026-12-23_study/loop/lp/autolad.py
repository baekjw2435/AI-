"""autolad.py 막힌목록 이름앞 되살리기초 "번호들" "묶음들" 일꾼 : 막힌 자리(글자+바라는 답+길) 자체를 뿌리로 막고-풀고-되살리기(lad.sh). 가정은 센 것부터 차례로 써 보고, 바라는 답이 나오는 첫 가정을 쓴다"""
import sys,subprocess,os; sys.path.insert(0,'lp'); from red10 import *
f,pre,T,IX,L,NW=sys.argv[1:7]; C=os.environ.get('BASEU',"홍대둑,둑슨,슨몽,몽둥이춤,춤가락,낙타사슴,슴뻑,뻑하면").split(','); O=[w for w in open(os.environ.get('OTH','lp/dc_oth.txt')).read().strip().split(',') if w]; ok=[]
W="꽝W,윤W,륜W,궤W,창W,곤W,겸W"; AS=[W+',락W,낙W',W,'꽝W']; Q=open(f).read().strip().split('\n')
def lad(nm,r,U,A,t0,t1): return subprocess.run(['bash','lp/lad.sh',nm,r,','.join(U),A,str(t0),str(t1),','.join([L]+ok) if t1 else '',NW],capture_output=True,text=True,env={**os.environ,'ONLY0':'' if t1 else '1'}).stdout
def ans(o):
    for l in o.split('\n'):
        if ' 답 ' in l: return l.split(' 답 ')[1].split()[1]
    return '?'
for i in (range(len(Q)) if IX=='all' else map(int,IX.split(','))):
    l=Q[i]; y,r=l[0],l[1]; p=l[3:].strip().split(','); U=C+O+p; nm=f'{pre}{i}'; g=[]
    for A in AS:
        b=red4(y,U,{t[0]:t[1] for t in A.split(',')}); a=ans(lad(nm,y,U,A,60,0)); g.append(f"{len(b['words'])}:{a}")
        if a==r: break
    else: print(nm,l[:2],'바라는 답이 안 나옴',g,flush=True); continue
    o=lad(nm,y,U,A,60,int(T)); s=[x for x in o.split('\n') if '되살림' in x or '끝' in x]; print(nm,l[:2],p[-1],g,'|',' '.join(x.strip()[:10]+' '+x.split('→')[-1][:30] for x in s),flush=True)
    if os.path.exists(f'lp/{nm}b.lib.xz'): ok.append(nm+'b')
print('묶음',','.join(ok))

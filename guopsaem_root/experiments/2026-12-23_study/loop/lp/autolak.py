"""autolak.py 막힌목록 이름앞 되살리기초 한도개수 "바탕 묶음들" : '지는 쪽이 X락을 내면' 때문에 막힌 자리마다 락톤 톤팡질팡 팡팡 팡청현 뒤 현 자리를 막고-풀고-되살리기(lad.sh)로 푼다. 성공한 묶음 이름을 찍는다"""
import sys,subprocess,os; sys.path.insert(0,'lp'); from red10 import *
f,pre,T,N,L=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5]
C="홍대둑,둑슨,슨몽,몽둥이춤,춤가락,낙타사슴,슴뻑,뻑하면".split(','); O=[w for w in open(os.environ.get('OTH','lp/dc_oth.txt')).read().strip().split(',') if w]; ok=[]; n=0
for l in open(f).read().strip().split('\n'):
    if n>=N: break
    y=l[0]; p=l[3:].strip().split(','); w=[x for x in out[y] if x[-1]=='락' and x not in p]
    if not w or '락톤' in p: print('건너뜀',l[:60]); continue
    nm=f'{pre}{n}'; n+=1; U=C+O+p+[w[0]]+"락톤,톤팡질팡,팡팡,팡청현".split(',')
    r=subprocess.run(['bash','lp/lad.sh',nm,'현',','.join(U),"꽝W,윤W,륜W,궤W,창W,곤W,겸W,락W,낙W",'60',T,','.join([L]+ok),'1'],capture_output=True,text=True).stdout
    s=[x for x in r.split('\n') if '답' in x or '끝' in x]; print(nm,y,w[0],','.join(p)[-40:],'|',' | '.join(x.strip()[:60] if '되살림' not in x else x.split('→')[-1][:40] for x in s),flush=True)
    if os.path.exists(f'lp/{nm}b.lib.xz'): ok.append(nm+'b')
print('묶음',','.join(ok))

"""t2q.py 초 : 온전한 판(root17)에서 자리 하나를 묻는 도구. 표준입력 한 줄에 '글자 쓴단어..' """
import sys,os,time
T_=float(sys.argv[1]); nm0=sys.argv[2]
sys.argv=['x',nm0,os.environ.get('NP','1'),os.environ.get('CERT0','pb6'),'1','zz',os.environ.get('BASE0','lp/root17.txt')]
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
T=T_; OFF=0; seed(); EXT=Proof(); EXT.Y=[];EXT.R=[];EXT.CS=[];EXT.KD=[]; C=Cores(EXT,[]); 
for l in sys.stdin:
    f=l.split()
    if not f: continue
    y,U=f[0],f[1:]; bad=[w for w in U if w not in gi]; t=time.time(); p=C.E[0].p; ids=[gi[w] for w in U if w in gi]; p.stdin.write(f'-2 {T}\n{B.ix[y]} {len(ids)} {" ".join(map(str,ids))}\n'); p.stdin.flush(); r=p.stdout.readline()
    print(y,len(U),r[0],f'{time.time()-t:.1f}초',r.split(' boxes ')[1].split()[0] if ' boxes ' in r else '','p d',r.split(' p ')[1].split()[0:3:2] if ' p ' in r else '','모르는 단어',bad,'|',' '.join(U[-6:]),flush=True)
p=C.E[0].p; os.environ.get('NVP') and (p.stdin.write('-20 NVP 1\n'),p.stdin.flush(),time.sleep(.5)); C.stop()

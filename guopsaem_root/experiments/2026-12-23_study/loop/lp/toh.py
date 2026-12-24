"""toh.py 옛증명 새증명 틀 : 줄인 판(rs) 증명을 모르는 자리(rsh) 틀로 옮긴다: 번호를 바꾸고 못둑 조건을 지우고 둑슨·둑지꽝을 쓴 단어로 둔다"""
import sys,lzma,subprocess
a,b,t=sys.argv[1:4]; print(subprocess.run(['python3','lp/rebase.py',a,b,t],capture_output=True,text=True).stdout.strip())
G=[l.split() for l in open(f'lp/{b}.grp')]; gi={w:str(i) for i,g in enumerate(G) for w in g}; q=open(f'lp/{b}.q').read().split(); u=[w for w in q[2:] if w!='못둑']+[w for w in ('둑슨','둑지꽝') if w not in q]; open(f'lp/{b}.q','w').write(' '.join(q[:2]+u)+'\n'); X=(gi['못둑'],gi['둑슨'],gi['둑지꽝']); o=[]
for l in lzma.open(f'lp/{b}.cert.xz','rt'):
    h,k=l.rstrip('\n').split('|',1); f=h.split(); c=[z for z in f[4:] if z.split(',')[0] not in X]+[X[1]+',0,0',X[2]+',0,0']; o.append(f"{' '.join(f[:3])} {len(c)} {' '.join(c)} |{k}\n")
lzma.open(f'lp/{b}.cert.xz','wt',preset=1).writelines(o)

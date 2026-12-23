"""검사기에서 실패한 상자를 사람이 읽게 풀어 준다. fbox.py 증명서 [몇 개]"""
import sys,subprocess,collections; sys.path[:0]=['.','lp']; from naive import W as WW,acc
nm=sys.argv[1]; K=int(sys.argv[2]) if len(sys.argv)>2 else 3
o=subprocess.run(['bash','-c',f'../r5_chk/vchk dict.txt lp/{nm}.grp lp/{nm}.syl <(xz -dc lp/{nm}.cert.xz) < lp/{nm}.q'],capture_output=True,text=True); F=[l.split()[2] for l in (o.stdout+o.stderr).split('\n') if l.startswith('FAIL')]; print('실패',len(F))
G=[l.split() for l in open(f'lp/{nm}.grp')]; S=open(f'lp/{nm}.syl').read().split(); B={}
import lzma
for l in lzma.open(f'lp/{nm}.cert.xz','rt'):
    h,k=l.rstrip('\n').split('|',1); f=h.split(); B[f[0]]=(S[int(f[1])],int(f[2]),{int(c.split(',')[0]):tuple(map(int,c.split(',')[1:])) for c in f[4:]},[tuple(t.split(',')) for t in k.split()])
C=collections.Counter()
def miss(b):
    y,r,cs,kd=B[b]; R=[]
    for i,ws in enumerate(G):
        if y not in acc[ws[0]] : continue
        lo,hi=cs.get(i,(0,-1)); hi=len(ws) if hi<0 else hi
        if hi==0: continue
        z=ws[0][-1]; ks=[k for g,k in kd if int(g)==i]; why='근거 없음'
        for k in ks:
            yy,rr,c2,_=B[k]; bad=[]
            if yy!=z: bad.append('글자')
            for g,(l2,h2) in c2.items():
                l,h=cs.get(g,(0,-1)); h=len(G[g]) if h<0 else h
                if g==i: l,h=max(l-1,0),h-1
                if l<l2 or (h2>=0 and h>h2): bad.append(f'{G[g][0]}:{l}~{h} 필요 {l2}~{h2}')
            if not bad and rr==1: why=''; break
            why='근거 어긋남 '+' '.join(bad[:4])
        if why: R.append((ws[0],why))
    return R
for b in F: 
    for w,why in miss(b): C[w,why[:40]]+=1
print(C.most_common(12))
for b in F[:K]: print(b,B[b][0],B[b][1],'조건',len(B[b][2]),'근거',len(B[b][3]),miss(b)[:6])

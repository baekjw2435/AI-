"""python3 obq.py 게임파일 미리첫단어들(남긴 것) 총초 t : 꽝꽝으로 끝난 대국마다 진짜 판에서 A가 꽝쇄를 냈을 때 B가 쇄에서 이기는가"""
import sys; from hub6 import *
fn,X,tot,t,name=sys.argv[1],sys.argv[2].split(),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
C=Climb('./core','LIVE 100000',tt=8); C.vb=0; g=C.L.b.gi; seen={}; base=U(X); n=0
for l in open(fn):
    a=l.split(); 
    if a[-1]!='꽝꽝': continue
    k=tuple(sorted(g[w] for w in a[3:])); n+=1
    if k not in seen: seen[k]=a[3:]
print('대국',n,'서로 다른 의무',len(seen),flush=True); ct=collections.Counter(); bad=[]; T=time.time()
for k,h in sorted(seen.items(),key=lambda kv:len(kv[1])):
    if time.time()-T>tot: break
    r=C.ask(base+h+['꽝쇄'],'쇄',t); r2=''
    if r!='W': r2=C.ask([w for w in base+h if w!='꽝꽝']+['꽝쇄'],'쇄',t)   # B가 꽝쇄를 바로 내는 쪽: A가 쇄를 받는다
    ct[r+r2]+=1
    if r!='W': bad.append((r,r2,h)); 
print(dict(ct),'%.0fs'%(time.time()-T),'상자',C.L.nb); 
for b in bad[:25]: print(b[0],b[1],len(b[2]),' '.join(b[2]))
C.save(name); open(name+'.bad','w').write('\n'.join(' '.join([b[0],b[1] or '-']+b[2]) for b in bad))

"""sub.py 증명 새증명 바탕 단어1 단어2 .. | 더막을단어파일 : 증명의 뿌리에서 단어들을 따라간 자리의 증명만 떼어 새 뿌리로 삼는다"""
import sys,os
cert,out_,base=sys.argv[1:4]; path=[w for w in sys.argv[4:] if not w.startswith('+')]; ex=[w for a in sys.argv[4:] if a.startswith('+') for w in open(a[1:]).read().strip().split(',')]
sys.argv=['x','zsub%d'%os.getpid(),'1',cert,'1','zz',base]; os.environ['LIB']=''
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
pf=parse(cert); i=0
for w in path:
    k=pf.KD[i]; h={k[z]:k[z+1] for z in range(0,len(k),2)}; assert gi[w] in h,(w,[B.g[g][0] for g in h]); i=h[gi[w]]; P(w,'→',SL[pf.Y[i]],'LW'[pf.R[i]&1])
rows={}; st=[i]
for x in st:
    if x in rows: continue
    k=pf.KD[x]; rows[x]=(pf.Y[x],pf.R[x],bytes(pf.CS[x]),[(k[z],k[z+1]) for z in range(0,len(k),2)]); st+=[v for v in k[1::2]]
U=list(pf.U)+[w for w in path if w not in pf.U]; U+=[w for w in ex if w in gi and w not in U]; r='LW'[pf.R[i]&1]
nw=build((rows,i),SL[pf.Y[i]],U,r,True); p=write(nw,out_); P(out_,SL[pf.Y[i]],r,'상자',len(nw.Y),p.communicate()[0].strip())

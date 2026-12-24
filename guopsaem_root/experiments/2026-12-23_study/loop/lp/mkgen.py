"""mkgen.py 새이름 K 바탕 증명(이름표용) 막은단어,.. 묶음.. : 묶음들에서 '쓰여 있어야 하는 단어'가 K개 이하인(두루 통하는) 상자만 모은다. 근거는 싣지 않고 어느 묶음의 몇 번인지 적어 둔다 → lp/새이름.gen"""
import sys,os,pickle
o,K,base,cert,blk=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],[w for w in dict.fromkeys(sys.argv[5].split(',')) if w]; libs=sys.argv[6:]
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]
sys.argv=['x','zgen%d'%os.getpid(),'1',cert,'1','zz',base]; os.environ['LIB']=''; exec(s)
av=cap.astype(int).copy(); [av.__setitem__(gi[w],av[gi[w]]-1) for w in blk if w in gi]; seen={}; Y=[];R=[];CS=[];SRC=[]
for l in libs:
    if l.startswith('gen:'):
        if not os.path.exists(f'lp/{l[4:]}.gen'): continue
        y_,r_,c_,s_=pickle.load(open(f'lp/{l[4:]}.gen','rb')); b=0
        for i,k in enumerate(zip(y_,r_,c_)):
            if k in seen: continue
            f=np.frombuffer(k[2],dtype=np.uint32); hi=(f>>24).astype(int); d=av[f&0xffff]-hi; 
            if int(d[(hi!=255)&(d>0)].sum())<=K: seen[k]=1; Y.append(k[0]); R.append(k[1]); CS.append(k[2]); SRC.append(s_[i]); b+=1
        P(l,len(y_),'새것',b); continue
    Lib.__init__() if hasattr(Lib,'__init__') and not isinstance(Lib,type) else None
    for a in ('Y','R','CS','KD'): setattr(Lib,a,[])
    Lib.key={}; os.environ['LIB']=l; OFF=0; seed(); n=len(Lib.Y); ln=np.fromiter((len(c)//4 for c in Lib.CS),dtype=np.int64,count=n); f=np.frombuffer(b''.join(bytes(c) for c in Lib.CS),dtype=np.uint32); ow=np.repeat(np.arange(n),ln); hi=f>>24; g=f&0xffff; d=np.where(hi!=255,av[g]-hi.astype(int),0); d[d<0]=0; need=np.bincount(ow,weights=d,minlength=n); ix=np.flatnonzero(need<=K); a=0
    for i in ix.tolist():
        k=(Lib.Y[i],Lib.R[i]&1,bytes(Lib.CS[i]))
        if k in seen: continue
        seen[k]=1; Y.append(k[0]); R.append(k[1]); CS.append(k[2]); SRC.append((l,i)); a+=1
    P(l,n,'고른 것',len(ix),'새것',a)
pickle.dump((Y,R,CS,SRC),open(f'lp/{o}.gen','wb'),protocol=4); P('끝',len(Y))

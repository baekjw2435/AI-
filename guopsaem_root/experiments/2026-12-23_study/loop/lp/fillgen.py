"""fillgen.py 증명 새증명 바탕 묶음.. : 근거 없이 실은 상자(mkgen.py)가 남은 증명에, 묶음들에서 같은 상자를 찾아 근거를 채운다. 검사기가 거절하는 맨 끝 상자가 없어질 때까지 되풀이한다"""
import sys,os
a_,o_,base=sys.argv[1:4]; libs=sys.argv[4:]; os.environ['LIB']=''
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; sys.argv=['x','zfill%d'%os.getpid(),'1',a_,'1','zz',base]; exec(s)
pf=parse(a_); Y,R,CS,KD=list(pf.Y),[r&1 for r in pf.R],[bytes(c) for c in pf.CS],[tuple(pf.KD[i]) for i in range(len(pf.Y))]; key={(Y[i],R[i],CS[i]):i for i in range(len(Y))}; write(pf,o_,False); cur=o_ # 번호가 띄엄띄엄한 증명서가 있어 먼저 새로 매긴다
def failed(cn):
    fo=f'lp/{o_}.fail'; os.path.exists(fo) and os.remove(fo); t=subprocess.run(['bash','-c',f'FAILOUT={fo} ../r5_chk/{ev("VCHK","vchk3")} dict.txt lp/{cn}.grp lp/{cn}.syl <(xz -dc lp/{cn}.cert.xz) < lp/{cn}.q | tail -n 1'],capture_output=True,text=True).stdout.strip(); return ([int(x) for x in open(fo).read().split()] if os.path.exists(fo) else []),t
for rnd in range(20):
    F,t=failed(cur); P('바퀴',rnd,'상자',len(Y),'거절',len(F),t[-160:])
    if not F: break
    bad=[i for i in F if KD[i]]; P('수가 있는데 거절된 상자',len(bad)) if bad else None
    need={(Y[i],R[i],CS[i]):i for i in F if not KD[i]}; n0=len(need)
    for l in libs:
        if not need: break
        for x in ('Y','R','CS'): setattr(Lib,x,[])
        Lib.KD=Pk(); Lib.key={}; os.environ['LIB']=l; seed(); hit=[(i,need[k]) for i in range(len(Lib.Y)) for k in ((Lib.Y[i],Lib.R[i]&1,bytes(Lib.CS[i])),) if k in need and len(Lib.KD[i])]; mp={i:p for i,p in hit}; st=[i for i,_ in hit]
        for i in st:
            p=mp[i]; k=Lib.KD[i]; kk=[]
            for z in range(0,len(k),2):
                c=k[z+1]; q=(Lib.Y[c],Lib.R[c]&1,bytes(Lib.CS[c]))
                if c not in mp:
                    j=key.get(q)
                    if j is None: j=key[q]=len(Y); Y.append(q[0]); R.append(q[1]); CS.append(q[2]); KD.append(()); mp[c]=j; st.append(c)
                    elif not KD[j] and len(Lib.KD[c]): mp[c]=j; st.append(c)
                    else: mp[c]=j
                kk+=[k[z],mp[c]]
            KD[p]=tuple(kk)
        for _,p in hit: need.pop((Y[p],R[p],CS[p]),None)
        P('  ',l,'찾은 것',len(hit),'남은 것',len(need),'상자',len(Y))
    if len(need)==n0: P('더 못 찾음'); break
    nw=Proof(); nw.Y,nw.R,nw.CS,nw.KD=Y,R,CS,KD; nw.r=pf.r; nw.y,nw.U=pf.y,pf.U; finish(nw); write(nw,o_,False); cur=o_
P('끝')

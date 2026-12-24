# 진짜 사전용: 구간 수(lb,ub) 고리 정리 닫힘 + 못둑 샛길을 보수적으로 처리
from base import *
D,KN,SN,MO,CH,MT,KW=[ix[c] for c in '둑꾼슨몽춤못꽝']
gD,gM,gS=gi['못둑'],gi['슨몽'],gi['둑슨']
ML=[len(src[k])>1 and dst[k] in src[k] for k in range(NG)]
def ilabel(lb,ub,cur,seed,unk=(),chk=None,why=None):
    lab=dict(seed); 
    LP=[[k for k in OUT[s] if ub[k]>0 and dst[k]==s] for s in range(NS)]; EX=[[k for k in OUT[s] if ub[k]>0 and dst[k]!=s] for s in range(NS)]
    def oth(s): return all(t==s or t in lab for k in LP[s] for t in src[k])
    def par(s):
        if any(lb[k]!=ub[k] for k in LP[s]): return None
        return sum(ub[k] for k in LP[s])%2
    todo=[s for s in range(NS) if s not in lab]; R=set()
    while True:
        ch=True
        while ch:
            ch=False; nt=[]
            for s in todo:
                if s in lab: continue
                w=None; a=True
                for k in EX[s]:
                    q=None if ML[k] or k in unk else lab.get(dst[k])
                    if q==0 and lb[k]>0: w=k; break
                    if q!=1: a=False
                if w is not None: lab[s]=1; ch=True; why is not None and why.__setitem__(s,('나',w))
                elif a and oth(s) and par(s) is not None: lab[s]=par(s); ch=True; why is not None and why.__setitem__(s,('가',None))
                else: nt.append(s)
            todo=nt
        R={cur}; q=[cur]
        while q:
            s=q.pop()
            if s in lab and s!=cur: continue
            for k in EX[s]:
                z=dst[k]
                if (z not in lab or ML[k]) and z not in R: R.add(z); q.append(z)
        f=None
        for s in todo:
            if s not in R or par(s)!=1 or not oth(s): continue
            c=sum(ub[k] for k in INN[s] if any(t!=s and t in R and t not in lab for t in src[k]))
            if c<=(0 if s==cur else 1) and (chk is None or chk(s,lab,R)): f=s; break
        if f is None: return lab,R
        lab[f]=1; todo.remove(f); why is not None and why.__setitem__(f,('다',None))
class Pos:
    def __init__(S,words):
        S.n=list(av0)
        for w in words:
            S.n[gi[w]]-=1; assert S.n[gi[w]]>=0,w
    def guard(S):
        n=S.n; return n[gi['꾼둑']]==2 and n[gS]>=1 and n[gD]>=1 and n[gi['몽둥이춤']]>=1 and n[gi['춤가락']]==0 and n[gi['꽝꽝']]==1
    def label(S,cur,why=None,strict=True):
        n=S.n; ok=S.guard() and cur!=D; seed={KW:1}
        if ok: seed[D]=1
        S.T=None
        def chk(s,lab,R):
            if not strict or MT not in R or lab.get(MT)==1 or n[gD]==0: return True
            # 못둑 뒤: 둑→둑슨→슨→슨몽→몽 (둑지꽝은 꽝=W라 지는 수). 주 세계에서 쓰였을 수 있는 단어는 lb=0
            key=len(lab)
            if S.T is None or S.T[0]!=key:
                ub=list(n); 
                for k in (gD,gS,gM): ub[k]=max(0,ub[k]-1)
                lv0=list(ub)
                for k in range(NG):
                    if any(t in R and (t not in lab or t==cur) for t in src[k]) and dst[k] not in (D,): 
                        if lab.get(dst[k])!=1 or dst[k] in src[k]: lv0[k]=0
                S.T=(key,)+ilabel(lv0,ub,MO,{KW:1})+(ub,)
            _,lT,RT,ub=S.T
            return not any(ub[k]>0 and any(t!=s and t in RT and t not in lT for t in src[k]) for k in INN[s]) and s not in ()
        return ilabel(n,n,cur,seed,unk=(gD,) if strict else (),chk=chk,why=why)
if __name__=='__main__':
    import sys,time
    t0=time.time(); why={}
    p=Pos(['면벚','벚꽃잎','잎자욱']); lab,R=p.label(ix['욱'],why); print('욱',lab.get(ix['욱']),why.get(ix['욱']),'못 산 길',MT in R,lab.get(MT),'회',lab.get(ix['회']),why.get(ix['회']) and nm(why[ix['회']][1]),round(time.time()-t0,2))
    t=[l.split() for l in open('../c/stuck3.txt')]; pre={}; bad=0
    for a,b in t:
        ws=b.split(',')
        if '잎자욱' in ws:
            i=ws.index('잎자욱')+1; e=(a[1]=='W')==((len(ws)-i)%2==0); pre.setdefault(tuple(ws[:i]),[]).append(e)
    print('잎자욱 앞길 가지 수',len(pre),'자리',sum(map(len,pre.values()))); C=collections.Counter()
    for q,es in pre.items():
        if time.time()-t0>50: C['시간']+=len(es); continue
        lab,R=Pos(q).label(ix['욱']); v=lab.get(ix['욱'])
        for e in es: C[('W' if v else '?', '예상 W' if e else '예상 L')]+=1
    print(C,round(time.time()-t0,1))

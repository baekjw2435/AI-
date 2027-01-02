import sys,subprocess,collections,os,json,random; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
HERE='/tmp/claude-0/s/277957607726/scratchpad/hgs/lim'
def hangisa(): return A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt']))
def gue():
    p='/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-23_study/loop/lp/dag.py'; ns={}; exec(open(p).read().split("if __name__")[0],ns); w,L,src=ns['board'](set()); T=collections.OrderedDict((l,[]) for l in L)
    for x in w:
        for s in src[x[0]]: T[s].append(x)
    return A.Dict(T)
def go(D,s,turn,fl,on,mode,secs,lg=21,pf='-',sd=1):
    TY=D.TY; i=f"{len(D.SY)} {len(D.HD)} {len(TY)}\n"+'\n'.join(f"{len(D.H[c])} {' '.join(str(D.HI[h]) for h in D.H[c])}" for c in D.SY)+'\n'+'\n'.join(f"{D.HI[a]} {D.I[b]} {len(D.G[a,b]) if on is None or j in on else 0} {fl[j]}" for j,(a,b) in enumerate(TY))+f"\n{D.I[s]} {turn} {mode} {secs} {lg} {pf} {sd}\n"
    r=subprocess.run(['bash','-c','ulimit -s unlimited; exec ./lim2'],input=i,capture_output=True,text=True,cwd=HERE); o={'답':'죽음','err':r.stderr[-200:],'rc':r.returncode}
    for l in r.stdout.splitlines():
        a=l.split()
        if a[0] in('우리승','상대승','모름'): o.update(답=a[0],자리=int(a[2]),초=float(a[4]),더한횟수=int(a[6]),준단어=int(a[8]),고르는초=float(a[10]),지킨=int(a[12]))
        elif a[0]=='잼' and a[1]=='자리': q=l.split('|'); b=q[0].split(); o.update(증명=int(b[2]),전략=int(b[4]),한판=int(b[6]),기억=int(b[8]),기억평균=float(b[10]),묶은=int(b[12]),U=[int(x) for x in q[1].split()])
        elif a[0]=='잼': o.update(너무큼=int(a[2]))
        else: o['말']=l
    return o
def cert(D,s,turn,on,U,pf,out,name):
    """정책 파일(글자 번호, 쓴 묶음)을 단어로 바꿔 독립 검증기에 넘길 모양으로 적는다"""
    TY=D.TY; kn=lambda g:TY[g][0]+TY[g][1]; B={c:[w for w in D.T.get(c,[]) if on is None or D.TY.index((w[0],w[-1])) in on] for c in D.SY}; P={}
    for l in open(pf):
        a,m=l.split(' > '); a=a.split(); P[D.SY[int(a[0])]+'|'+','.join(sorted(f"{kn(int(x.split(':')[0]))}:{x.split(':')[1]}" for x in a[1:]))]=kn(int(m))
    json.dump(dict(name=name,board=B,start=s,first='P' if turn else 'O',allowed=sorted(kn(g) for g in U),policy=P),open(out,'w'),ensure_ascii=False)

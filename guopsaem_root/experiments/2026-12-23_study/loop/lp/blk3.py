import sys; a=sys.argv; P=a[1]; sys.argv=[a[0],'20','2',P]
exec(open('lp/blk.py').read().split("if __name__")[0])
D=open('dict.txt').read().split()
def runw(ws,q,s): # 막을 단어 목록으로
    b=list(a0)
    for w in ws:
        if w in gi and b[gi[w]]>0: b[gi[w]]=0
    p=subprocess.Popen(['nice','-n','4','./lp/coreP6n',str(s),'5','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
    p.stdin.write(f'{len(SL)} {len(G)}\n'+''.join(f"{len(src[g])} {' '.join(map(str,src[g]))} {ix[last[g]]} {len(G[g])} {b[g]}\n" for g in range(len(G)))); o=[]
    for y in q:
        t=time.time(); p.stdin.write(f"{ix[y]} 0 \n"); p.stdin.flush(); r=p.stdout.readline().split(); o.append((y,r[0] if r else 'X',round(time.time()-t,1)))
    p.stdin.close(); p.kill(); return o
print(a[4],runw([w for w in D if eval(a[2],{'w':w})],list(a[3]),float(a[5])),flush=True)

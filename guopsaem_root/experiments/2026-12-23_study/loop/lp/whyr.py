import sys,random,subprocess as sp; P0_=sp.Popen; exec(open('lp/liv.py').read().split("eng.subprocess.Popen=lambda")[0]); sp.Popen=P0_
C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; C=[x for x in C if S[Y[x]]=='뉘']; C.sort(key=lambda x:-len(path(x)))
def run(t,y,ws,Z):
    ws=[G[a] for a in ws.split(',') if a]; inp=''
    for x in Z:
        p=pre+[int(q) for q in path(x)]+ws; cu=collections.Counter(p)
        if any(cu[g]>cap[g] for g in ws): continue
        inp+=f"{x} {ix[y]} {len(p)} {' '.join(map(str,p))}\n"
    o_=sp.run(['./steal2/why','steal2/board.txt'],input=inp,capture_output=True,text=True,timeout=40).stdout; k=collections.Counter(); fc=collections.Counter(); kk=collections.Counter()
    for l in o_.splitlines():
        h,*ms=l.split(' | '); fc.update(S[int(q)] for q in h.split(' F')[1].split()); z=[]
        for m in ms:
            m=m.split(); q=[f"{nm(int(a.split(':')[0]))}:{a.split(':')[1]}" for a in m[3:]]; k.update([(nm(int(m[1])),a) for a in q]); z.append(nm(int(m[1]))+'('+','.join(q)+')')
        kk[tuple(z)]+=1
    n=len(o_.splitlines()); print('=',t,n,'나중까지 이기는 글자',[a+str(b) for a,b in fc.most_common(40)]); print('   걸림',[(a,b) for a,b in k.most_common(16)]); [print('     ',b,' '.join(a)[:300]) for a,b in kk.most_common(3)]
run('뻑','뻑','뉘우춤,춤가락,낙타사슴,슴뻑',C[::4]); run('뉘','뉘','',C[::4]); run('팡','팡','뉘우춤,춤가락,락톤,톤팡질팡',C[::4])

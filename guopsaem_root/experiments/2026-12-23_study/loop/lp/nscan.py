"""scan.py 이름 바탕 초 전체초 : 안 풀린 뉘 길목마다 고를 수 있는 끝자리 넷을 짧게 묻는다. 뻑A(상대가 면)=L, 뻑B(우리가 면)=W, 팡A(상대가 현)=L, 팡B(우리가 현)=W 가운데 하나면 뉘 는 이긴다(사이의 외길이 정말 외길인지는 따로 확인)"""
import sys,os,pickle,collections,time; a_=sys.argv; LM_=float(a_[3]); TOT=float(a_[4]); sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_)
G=e.gi; t0=time.time(); ask=lambda y,b,sec: (w.write(f"-60 {y} {len(b)} {' '.join(map(str,b))} 0 {sec} 20000\n"),w.flush(),r.readline().split())[2]
g_=lambda s:[G[t] for t in s.split(',')]; E4=[('뻑A','면','L',g_('낙타사슴,슴뻑,뻑하면')),('뻑B','면','W',g_('낙타사슴,슴뻑,뻑뻑,뻑하면')),('팡A','현','L',g_('락톤,톤팡질팡,팡청현')),('팡B','현','W',g_('락톤,톤팡질팡,팡팡,팡청현'))]
C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; C=[x for x in C if Sy[int(Y[x])]=='뉘']; C.sort(key=lambda x:-len(path(x))); F=f'lp/scan.{A}.log'; st=collections.Counter(); f=open(F,'a')
for x in C:
    p=[int(t) for t in path(x)]; b=pre+p+g_('뉘우춤,춤가락'); o_=[]
    for n_,c,want,z in E4:
        u=b+z; cu=collections.Counter(u)
        if any(cu[g]>cap[g] for g in z): o_.append(f'{n_}:-'); continue
        q=ask(ix[c],u,LM_)[0]; o_.append(f'{n_}:{q}{"!" if q==want else ""}'); st[n_,q]+=1
    print(x,len(p),' '.join(o_),file=f,flush=True)
    if time.time()-t0>TOT: break
print('끝',dict(st),f'{time.time()-t0:.0f}초',file=f,flush=True); w.close()

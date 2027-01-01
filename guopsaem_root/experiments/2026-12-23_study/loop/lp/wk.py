"""wk.py 이름 바탕 초 잎마디 번호.. : 막고 걷기(-83)를 본 계산기의 갈래에서 시험한다. 번호 대신 '뉘K' 면 뉘 길목을 K개 건너뛰며 고른다. 열쇠는 그 자리를 바로 풀게 하는 말 하나(-80 으로 조건 하나만 어긋난 것)"""
import sys,os,collections,time; a_=sys.argv; sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); s_=s_.replace('r.readline(); rng=','KL_=r.readline().split(); rng='); assert 'KL_' in s_; exec(s_)
A=a_[1]; SEC=float(a_[3]);  C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]
def say(m): w.write(m+'\n'); w.flush(); return r.readline().split()
cu=lambda p:collections.Counter(p); left=lambda p,g:len(e.g[g])-cu(p)[g]; mv=lambda y,p:[g for g in range(len(e.g)) if Sy[y] and y in SRC[g] and left(p,g)>0]
import eng as _e; SRC=[[e.ix[q] for q in _e.acc[g[0]] if q in e.ix] for g in e.g]; TO=[e.ix.get(g[0][-1],-1) for g in e.g]; nm=lambda g:e.g[g][0]
def near(y,p,want,K=12):
    q=say(f"-80 {K} {want} {y} {len(p)} {' '.join(map(str,p))}"); return q
def walk(y,want,p,sec,a1=100,a2=100,a3=300,nest=3,km=2,fb=1,gr=2,nh=6):
    q=say(f"-83 {y} {want} {len(p)} {' '.join(map(str,p))} {sec} {a1} {a2} {a3} {nest} {km} {fb} {gr} {nh}"); k=[i for i,t in enumerate(q) if t=='|']; return q[1],int(q[2]),' '.join(q[k[0]+1:k[1]]),[(nm(int(t.split(':')[0])),int(t.split(':')[1])) for t in q[k[1]+1:k[2]]],[(Sy[int(a)],int(b),int(c),' '.join(nm(int(g)) for g in d.split(',') if g)) for t in q[k[2]+1:] for a,b,c,d in [t.split(':')]]
def ask(y,p,sec): return say(f"-60 {y} {len(p)} {' '.join(map(str,p))} 0 {sec} 20000")
def keys(y,p,want,GL):
    o_=[]
    for g in GL:
        k=left(p,g)
        if k>0 and say(f"-78 1 {y} {len(p)+k} {' '.join(map(str,p+[g]*k))}")[1]==str(want): o_.append((g,k))
    return o_
def nkeys(y,p,want,K=10):      # 조건 하나만 어긋난 상자의 열쇠(남아 있어서 어긋난 말)
    q=near(y,p,want,K); i=2; o_=[]
    for _ in range(int(q[1])):
        v_=float(q[i]); n_=int(q[i+2]); z=[(int(q[i+3+3*j]),int(q[i+4+3*j]),int(q[i+5+3*j])) for j in range(n_)]; i+=3+3*n_; o_.append((n_,z))
    return o_
if __name__=='__main__':
    import random; Z=[]
    for t in a_[5:]:
        if t[0]=='뉘': c=[x for x in C if Sy[int(Y[x])]=='뉘']; Z+=c[::max(1,len(c)//int(t[1:]))][:int(t[1:])]
        else: Z.append(int(t))
    G_=e.gi; PR=[float(t) for t in os.environ.get('PR','100,100,300,3,2,1,2').split(',')]; ok=collections.Counter()
    for x in Z:
        p=pre+[int(t) for t in path(x)]; y=int(Y[x]); want=int(R[x]); y_,p_,wt=(e.ix['락'],p+[G_['뉘우춤'],G_['춤가락']],1) if Sy[y]=='뉘' else (y,p,want)
        t=time.time(); v,b,m,wy,hw=walk(y_,wt,p_,SEC,*[int(t) for t in PR[:6]],PR[6]); ok[v]+=1
        if v in 'WL' and Sy[y]=='뉘': q_=ask(y,p,2.0); print('   뉘 자리 다시 묻기',q_[:3]); v,b=q_[0],int(q_[2]) if q_[0] in 'WL' else -1
        if v==('W' if want else 'L') and os.environ.get('IMP'):
            f=os.path.abspath(f'lp/{A}.kpnbox{x}'); base=int(KL_[2]); q_=say(f'-71 {f} {base} 1 {b}'); gen=open(f'/proc/{KL_[1]}/stat').read().rsplit(')',1)[1].split()[1]; open(f'lp/wkx.{x}','w').write(f'상자 내보내기 {f} {base} {gen} {q_} {os.path.getsize(f)//1024} KB\n'); print('   내보냄',os.path.getsize(f)//1024,'KB')
        elif v in 'WL': print('   반대 답!!',v)
        print(x,Sy[y],len(path(x)),v,f'{time.time()-t:.1f}초',m,'| 막은 말',wy[:8],flush=True)
        if os.environ.get('HW'): [print('      숙제',*h) for h in hw[:6]]
    print(dict(ok)); w.close()

"""ncg.py 이름 바탕 글자별수 [번호..] : 안 풀린 길목마다 조건이 가장 덜 어긋난 상자 6개의 어긋난 조건(-80). 말+n: 길잡이 판에는 없는(이미 쓴) 말이 여기엔 n개 남아 있다, 말-n: 길잡이는 그 말이 n개 더 남아 있어야 한다"""
import sys,os,pickle,collections,time; a_=sys.argv; PER=int(a_[3]); NX=[int(t) for t in a_[4:]]; sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_)
import random; C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; random.Random(5).shuffle(C); n_=collections.Counter(); t0=time.time(); w.write('-20 HNW 30\n'); w.flush()
for x in NX or C:
    k=Sy[int(Y[x])]; n_[k]+=1
    if not NX and n_[k]>PER: continue
    if time.time()-t0>50: print('시간 끝'); break
    t=time.time(); b=pre+[int(t) for t in path(x)]; w.write(f"-80 6 {int(R[x])} {int(Y[x])} {len(b)} {' '.join(map(str,b))}\n"); w.flush(); q=r.readline().split(); i=2; o_=[]
    for _ in range(int(q[1])):
        v,bid,m=float(q[i]),int(q[i+1]),int(q[i+2]); i+=3; z=[]
        for _ in range(m): g,d,u=map(int,q[i:i+3]); i+=3; z.append(f'{nm(g)}{d:+d}{"" if u<1 else f"(한도{u})"}')
        o_.append(f'{v:g}:'+','.join(z))
    print(x,k,'W' if R[x] else 'L',len(path(x)),f'{time.time()-t:.1f}초 |',' | '.join(o_),flush=True)
w.close()

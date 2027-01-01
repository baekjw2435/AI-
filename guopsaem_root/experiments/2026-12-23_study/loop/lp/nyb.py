"""nyb.py 이름 바탕 : 뉘 길목이 뉘우춤 없는 판에서는 어떻게 풀리는지(-60), 그리고 쟁·뉘 에서 낼 수 있는 말마다 지금 답"""
import sys,os,pickle,collections,time; a_=sys.argv; sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_)
G=e.gi; t0=time.time(); ask=lambda y,b,sec: (w.write(f"-60 {y} {len(b)} {' '.join(map(str,b))} 0 {sec} 20000\n"),w.flush(),r.readline().split())[2]
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
print('뉘 길목 가운데 바탕(n0 아래)',sum(1 for l in open(f'lp/{A}.crits') if Sy[int(Y[int(l.split()[0])])]=='뉘' and int(l.split()[0])<n0),'n0',n0)
for x in (3814744,3121160,2930544,2978776):
    p=[int(t) for t in path(x)]; b=pre+p; print('==',x,'뉘우춤 없는 판의 뉘:',ask(ix['뉘'],b+[G['뉘우춤']],3)[0])
    b2=b+[G['뉘우춤']]; print('   뉘우춤 없는 판, 뉘 답:',' '.join(f'{nm(g)}→{Sy[to[g]]}:{ask(to[g],b2+[g],1)[0]}' for g in kids(ix['뉘'],b2)))
    b1=pre+p[:-2]; print('   쟁 에서(지금 판):',' '.join(f'{nm(g)}:{ask(to[g],b1+[g],1)[0]}' for g in kids(ix['쟁'],b1))); print('   볕 에서:',' '.join(f'{nm(g)}:{ask(to[g],b1+[G["쟁볕"],g],1)[0]}' for g in kids(ix['볕'],b1+[G['쟁볕']])))
    b0=pre+p[:-3]; print('   면 에서 상대의 답(지금 판):',' '.join(f'{nm(g)}:{ask(to[g],b0+[g],.3)[0]}' for g in kids(ix['면'],b0)) if p[-3]==G['면쟁'] else '   앞 말 '+nm(p[-3]),f'{time.time()-t0:.0f}초',flush=True)
w.close()

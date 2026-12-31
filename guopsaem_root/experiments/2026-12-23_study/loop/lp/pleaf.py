"""pleaf.py 이름 바탕 목록 초 개수 : 뉘 자리마다 세 가지를 묻는다. 가) 뉘 자리 그대로 나) 뉘우춤 춤가락 뒤 우리가 받은 락 다) 거기서 낙면을 낸 뒤 상대가 받은 면. 나)나 다)가 풀리면 뉘 자리도 이긴 것"""
import sys,json; A,BN,FN,LM_,NM_=sys.argv[1:6]; sys.argv=['amp3.py',A,BN,'1','1']; s_=open('lp/pclimb2.py').read(); s_=s_[:s_.index("def kids(y,b):")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace("LM=float(LM)","LM=1.0"); exec(s_); LM=float(LM_); T0=time.time()
g_=lambda *a:[e.gi[q] for q in a]; J=json.load(open(FN)); J=J[::max(1,len(J)//int(NM_))]; res=collections.Counter(); sv=[]
for v,t in J:
    if time.time()-T0>TL: break
    u=pre+v; o_=[]
    for k,y,b in (('뉘',ix['뉘'],u),('락',ix['락'],u+g_('뉘우춤','춤가락')),('면',ix['면'],u+g_('뉘우춤','춤가락','낙면'))):
        q,tt=ask(y,b,LM,1)
        if q not in 'LW': q,t2=ask(y,b,LM,0); tt+=t2
        o_.append(f'{k}{q}{tt:.1f}'); res[k+q]+=1
    print(len(v),' '.join(o_),'|',' '.join(t)[-110:],flush=True)
print(dict(res)); w.close()

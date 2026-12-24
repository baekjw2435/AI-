"""bs.py 이름 뿌리 쓴단어,.. : red11(이미 쓰인 단어를 못둑 뒤 세계에도 반영한 안전한 줄이기). 죽은 단어 목록을 lp/이름.u에 적는다"""
import sys; sys.path.insert(0,'lp'); from red11 import *
B8=['멩꽝','푼체꽝','학산꽝','꿍꽝','꿍꽝꿍꽝','또꼬냥꽝','또꼬망꽝','춤가락']
nm,root,E=sys.argv[1],sys.argv[2],[w for w in sys.argv[3].split(',') if w]; X=red('면',B8,{'둑':'W'},None,())['words']-set(E)
m0=robust('몽',set(B8)|set(E)|{'못둑','둑슨','슨몽'},X); print('못둑 뒤 몽',m0[0].get('몽'),m0[1].get('몽'),'산',len(m0[2]),len(m0[3]),'이름표',{k:v for k,v in m0[0].items() if k in '톤락촉킬궤팡청겅칭면뚱낙뻑춤'})
l,w,lv,L,ent,m=safe(root,B8,{},E,X=X)
print(nm,'산',len(lv),len(L),'한 번 문',''.join(k for k,v in w.items() if '한 번' in v),'| 못 쓴 것',{k[0]:v[1][:4] for k,v in m.items() if not v[0]}); print('   이름표',{k:l.get(k,'산' if k in lv else '-') for k in '톤락촉킬궤팡청겅칭면뚱낙뻑형틀름균'})
W0=set(w for g in open('lp/ha_17.grp') for w in g.split()); U0=set(open('lp/sa_0.q').read().split()[2:])-{'팡청현'}
open(f'lp/{nm}.u','w').write(','.join(dict.fromkeys(E+sorted(W0-U0-set(E)-L))))

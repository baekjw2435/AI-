"""dead.py 뿌리 쓴단어,.. [출력파일] : 그 자리에서 안전한 규칙(한 번 문 포함)으로 죽은 단어를 모두 찾아 적는다(막은 단어 8개, 못둑은 모르는 자리)"""
import sys; sys.path.insert(0,'lp'); from red9 import *
B8=['멩꽝','푼체꽝','학산꽝','꿍꽝','꿍꽝꿍꽝','또꼬냥꽝','또꼬망꽝','춤가락']
root=sys.argv[1]; E=[w for w in sys.argv[2].split(',') if w]; X=red('면',B8,{'둑':'W'},None,())['words']
W0=set(w for g in open('lp/ha_17.grp') for w in g.split()); U0=set(open('lp/sa_0.q').read().split()[2:])-{'팡청현'}
l0=red(root,set(B8)|set(E),{'둑':'W'},None,()); l,w,lv,L,ent,m=safe(root,B8,{},E,X=X)
dead=sorted(W0-U0-set(E)-L); print(root,'옛',len(l0['live']),len(l0['words']),'새',len(lv),len(L),'더 죽은 단어',len(dead),'한 번 문',[k for k,v in w.items() if '한 번' in v],'이름표',{k:v for k,v in l.items() if k in '톤락촉킬궤팡청겅칭'})
if len(sys.argv)>3: open(sys.argv[3],'w').write(','.join(dead))

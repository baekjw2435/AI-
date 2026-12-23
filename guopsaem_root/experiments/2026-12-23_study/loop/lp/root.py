"""진짜 처음 판(첫 단어 17개, 면 단어 모두 있음)에서 글자/단어를 막고 면을 묻는다. root.py 물음초 막음.. (막음=글자들[/단어,..])"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *
for g in sys.argv[2:]:
    z,_,c=g.partition('/'); ban=[w for w in WW if w[-1] in z]+[w for w in c.split(',') if w]
    e=Eng(ban,'./lp/coreP2',tt=12,opts='LIVE 400000;NOISE 3;SEED 1'); e.sett(float(sys.argv[1])); r=e.ask2([],'면'); print(g,'막은 단어',len(ban),'→ 면 받는 쪽',r,'%.1f초 상자 %d'%(e.sec,e.nb),flush=True); e.p.kill()

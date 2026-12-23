"""처음 판에서 나중에 보기 벌점 비교. bb.py 벌점 물음초 모임(.)... """
import sys,os,time; sys.path[:0]=['.','lp','cross']; from eng import *; from retb import *
bp,q=sys.argv[1],float(sys.argv[2]); bn=ban(); tr='흉.벨벳.플란넬.후란넬'.split('.')
e=Eng([],'./lp/coreB',tt=12,opts='LIVE 400000;NOISE 3;SEED 1'); bg=[i for i,ws in enumerate(e.g) if ws[0] in bn]
for i in bg: e.p.stdin.write(f'-20 BG {i}\n')
e.p.stdin.write(f'-20 BP {bp}\n'); o=[]
for s in sys.argv[3:]:
    S=tr+s.split('.'); e.sett(q); r=e.ask2(['면'+x for x in AL if x not in S],'면'); o.append(f'{s}{r}{e.sec:.1f}')
print('벌점',bp,' '.join(o),'상자',e.nb,flush=True); e.p.kill()

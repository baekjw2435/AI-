"""rone.py 이름 씨앗 K 초 글자 "쓴단어" "옵션" : rsb.py 의 한 판을 그대로 다시 돌려 증명서까지 뽑는다 (CZ, DUMP=1)"""
import sys,os,random; sys.path[:0]=['.','lp','cross']
from naive import W as WW,acc
n,s,K,sec,y,Q,opt=sys.argv[1:8]; us=set(Q.split(',')); o=list(WW); random.Random(1000+int(s)).shuffle(o); o=[x for x in o if x not in us and y not in acc[x]][:int(K)]
os.environ.update(ONE='1',DUMP='1',LAST=','.join(o),FIRST='',UNB=''); os.execvp(sys.executable,[sys.executable,'lp/ld.py',n,y,Q,'','',sec,'20000',opt])

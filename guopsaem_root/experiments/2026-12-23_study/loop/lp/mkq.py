"""처음 판 물음 만들기: rq(남긴 첫 단어들) → '뺀 단어들>면'"""
import sys; sys.path[:0]=['lp']; from gend import FW as F0
AL=F0+['억']; E9='벨벳 흉 플란넬 후란넬 착 접시험 억 쟁 절정쟁'.split(); H8='긍 혜 대칭 회객 역첩 겅 사포구름 벚'.split()
rm=lambda al: ','.join('면'+x for x in AL if x not in al) or '-'
rq=lambda al: rm(al)+'>면'

"""dead.py 글자들 [뺄 단어] : 그 글자로 끝나는 단어 가운데 고리가 아닌 것을 쉼표로 이어 적는다"""
import sys
W=[l.split()[0] for l in open('/tmp/claude-0/s/277957607726/scratchpad/indep/me/dict.txt')]; x=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set(); print(','.join(w for w in W if w[-1] in sys.argv[1] and w[0]!=w[-1] and w not in x))

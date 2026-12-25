"""cls.py 살릴것 [바탕] : 바탕(기본 BASE 또는 r0b)의 남은 묶음 가운데 살릴 것(한 글자면 그 글자로 끝나는 것 모두, 아니면 단어; 쉼표로 여럿)을 뺀 막을 목록"""
import sys,os
B='/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/'; bn=sys.argv[2] if len(sys.argv)>2 else os.environ.get('BASE','r0b'); st=[l.split()[1:] for l in open(B+bn+'.st')]; G=[g.split('/') for i in open(B+bn+'.ck.rest').read().split() for g in st[int(i)-1]]; C=sys.argv[1].split(',')
print(','.join(g[0] for g in G if not any((len(c)==1 and g[0][-1]==c) or c in g for c in C)))

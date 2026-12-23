import sys; sys.path[:0]=['lp']; from gend import *; inv={q.replace('>',',').rsplit(',',1)[0]:k for k,q in E8.items()}
for l in open('lp/'+sys.argv[1]+'.log'):
    if '받는 쪽' in l and not '집중' in l:
        a=l.split()[1].split('>')[0].split(','); rm=[w[1:] for w in a if w in ['면'+x for x in FW]]; r=','.join(w for w in a if w[1:] not in rm); print(l.split()[0],inv.get(r,r[:80]),'뺀 첫단어',len(rm) if len(rm)>8 else rm,l.split('>',1)[1][1:45])
    elif 'Trace' in l or 'Error' in l: print(l[:200])

"""mkk.py 새이름 "먼저 살릴 단어" "흐름이 뒤집히는 글자" : k0 단계 목록에 뒤집히는 글자로 가는 단어를 더한 새 단계 목록"""
import sys; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts='')
st=[l.split(' ',1)[1].strip() for l in open('lp/k0.st')]; nm=['/'.join(ws) for ws in e.g]; f=[nm[e.gi[w]] for w in sys.argv[2].split(',')]; H=sys.argv[3]
a=[s for s in st if s.startswith('꾼둑')]; n=[x for x,ws in zip(nm,e.g) if ws[0][-1] in H and x not in st and x not in f and x[0]!=x[-1] ]; sl=[x for x,ws in zip(nm,e.g) if ws[0][-1] in H and x not in st and x not in f and x[0]==x[-1]]
z=a+[x for x in f if x not in a]+sl+n+[s for s in st if s not in a and s not in f]; z=list(dict.fromkeys(z)); open(f'lp/{sys.argv[1]}.st','w').write('\n'.join(f'{i+1} {s}' for i,s in enumerate(z))); open(f'lp/{sys.argv[1]}.ck.rest','w').write('\n'.join(map(str,range(1,len(z)+1)))+'\n'); print(len(z),len(n),sl)

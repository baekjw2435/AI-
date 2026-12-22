import unicodedata,collections,os
D=os.path.dirname(os.path.abspath(__file__))
L="ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
V="ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ"
def conv(s):
    c=ord(s)-0xAC00
    if not 0<=c<11172: return None
    i,r=divmod(c,588); v,t=divmod(r,28)
    l,vv=L[i],V[v]
    if l=='ㄹ' and vv in 'ㅑㅕㅖㅛㅠㅣ': n='ㅇ'
    elif l=='ㄹ' and vv in 'ㅏㅐㅗㅚㅜㅡ': n='ㄴ'
    elif l=='ㄴ' and vv in 'ㅕㅛㅠㅣ': n='ㅇ'
    else: return None
    return chr(0xAC00+L.index(n)*588+v*28+t)
def load():
    return [w for w in open(D+'/dict.txt',encoding='utf-8').read().split('\n') if w]
W=load()
by=collections.defaultdict(list)
for w in W: by[w[0]].append(w)
def out(x):
    c=conv(x)
    return by.get(x,[])+(by.get(c,[]) if c else [])

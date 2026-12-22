import sys
P='/home/user/AI-/.work/research/guopsaem_root/theory/2026-12-22/'
F=open(P+'루트단어_2276.txt',encoding='utf8').read().split()
R73=open(P+'면_줄인사전_1973.txt',encoding='utf8').read().split()
S163=open(P+'작은목록_163.txt',encoding='utf8').read().split()
CHO='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'; JUNG='ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'
def conv(s,strict=False):
    n=ord(s)-0xAC00
    if not 0<=n<11172: return s
    c,v,t=n//588,n%588//28,n%28; C,V=CHO[c],JUNG[v]
    if C=='ㄹ' and V in 'ㅏㅐㅗㅚㅜㅡ': c=CHO.index('ㄴ')
    elif C in 'ㄹ' and V in 'ㅑㅕㅖㅛㅠㅣ': c=CHO.index('ㅇ')
    elif C in 'ㄴ' and V in ('ㅕㅛㅠㅣ' if strict else 'ㅑㅕㅖㅛㅠㅣ'): c=CHO.index('ㅇ')
    return chr(0xAC00+c*588+v*28+t)
def can(w,s): return w[0]==s or w[0]==conv(s)
def index(L):
    by={}
    for w in L: by.setdefault(w[0],[]).append(w)
    return by
def moves(by,s,U=()):
    a=[w for w in by.get(s,()) if w not in U]; t=conv(s)
    if t!=s: a+=[w for w in by.get(t,()) if w not in U]
    return a

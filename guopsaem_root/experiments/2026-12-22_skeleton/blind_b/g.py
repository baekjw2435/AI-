import collections
W=[w.strip() for w in open('/tmp/claude-0/s/277957607726/scratchpad/indep/b/dict.txt',encoding='utf-8') if w.strip()]
# jung order: ㅏ0ㅐ1ㅑ2ㅒ3ㅓ4ㅔ5ㅕ6ㅖ7ㅗ8ㅘ9ㅙ10ㅚ11ㅛ12ㅜ13ㅝ14ㅞ15ㅟ16ㅠ17ㅡ18ㅢ19ㅣ20 ; cho ㄴ2 ㄹ5 ㅇ11
def conv(s):
    c=ord(s)-0xAC00
    if c<0 or c>=11172: return s
    l,v,t=c//588,(c%588)//28,c%28
    if l==5 and v in(2,6,7,12,17,20): l=11
    elif l==5 and v in(0,1,8,11,13,18): l=2
    elif l==2 and v in(6,12,17,20): l=11
    return chr(0xAC00+l*588+v*28+t)
def starts(s): return {s,conv(s)}
B=collections.defaultdict(list); End=collections.defaultdict(list)
for w in W: B[w[0]].append(w); End[w[-1]].append(w)
def moves(s): 
    r=list(B.get(s,[])); c=conv(s)
    if c!=s: r+=B.get(c,[])
    return r

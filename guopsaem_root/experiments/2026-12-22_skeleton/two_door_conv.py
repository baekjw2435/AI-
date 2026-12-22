def conv(s):
    o=ord(s)-0xAC00; i,r=divmod(o,588); v=r//28
    if i==5 and v in(2,6,7,12,17,20): return chr(0xAC00+11*588+r)
    if i==5 and v in(0,1,8,11,13,18): return chr(0xAC00+2*588+r)
    if i==2 and v in(6,12,17,20): return chr(0xAC00+11*588+r)
    return s

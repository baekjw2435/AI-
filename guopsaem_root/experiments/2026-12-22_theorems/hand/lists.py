import sys
sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/growth')
B='/home/user/AI-/.work/research/guopsaem_root/'
T='/tmp/claude-0/s/277957607726/scratchpad/theory/'
def load(k):
    if k=='full': return open(B+'site/words_2948.txt',encoding='utf-8').read().split()
    if k in(16,20,24): return open(T+f'words_k{k}.txt',encoding='utf-8').read().split()
    import grow; return grow.sub(k)
def conv(s):
    o=ord(s)-0xAC00; i,r=divmod(o,588); v=r//28
    if i==5 and v in(2,6,7,12,17,20): return chr(0xAC00+11*588+r)
    if i==5 and v in(0,1,8,11,13,18): return chr(0xAC00+2*588+r)
    if i==2 and v in(6,12,17,20): return chr(0xAC00+11*588+r)
    return None

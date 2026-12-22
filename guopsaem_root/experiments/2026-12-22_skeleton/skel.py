"""Skeleton: pretend every syllable with an odd number of (single-source) loops left is a win for its receiver. What remains is a game on loop-free syllables only."""
from cmp import *
from collections import defaultdict
sys.path.insert(0,'.')
def skeleton(W,s,secs=8):
    m=ModelV3('\n'.join(W).encode(),len(W)); v,c,_=m.position({'initial_syllable':s,'history':[]}); c,st=m.normalize(v,c)
    loops={m.edges[l][1] for l in m.loops if c[l]%2}; d=bytearray(c)
    for g,(src,t) in enumerate(m.edges):
        if t in loops: d[g]=0        # moving to a looped syllable = losing move
    own = v in loops
    d2,st2=m.normalize(v,bytes(d))
    if own: return 'W',0,m,d2
    if st2!=-1: return 'LW'[st2],0,m,d2
    try: o=subprocess.run(['./t1','3','100000000'],input=text(m,v,d2),capture_output=True,text=True,timeout=secs).stdout.split()
    except subprocess.TimeoutExpired: return '?',-1,m,d2
    return o[0],int(o[1]),m,d2
if __name__=='__main__':
    truth={'면':'L','꾼':'L','슨':'L','틀':'L','름':'W','둑':'W','락':'W','꽝':'W','쇄':'W','형':'W','균':'W','춤':'W','겅':'W','몽':'W','급':'W','첩':'W'}
    for k in (20,24,28): 
        W=grow.sub(k); r={s:skeleton(W,s)[0] for s in truth}; print(k,len(W),'agree',sum(r[s]==truth[s] for s in truth),'of 16; differ:',{s:r[s] for s in truth if r[s]!=truth[s]})
    F=open('dict.txt').read().split()
    a,n,m,d=skeleton(F,'면'); print('2280 면 skeleton',a,n,'words left',sum(d),'syllables',len({x for g,(s,t) in enumerate(m.edges) if d[g] for x in s}))
    G=open('/home/user/AI-/.work/research/guopsaem_root/site/words_2948.txt').read().split(); a,n,m2,d2=skeleton(G,'면'); print('2948 면 skeleton',a,n,'words left',sum(d2))

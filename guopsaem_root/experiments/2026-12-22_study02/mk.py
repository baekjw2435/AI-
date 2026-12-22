import sys; from facts2 import *
def groups(W,start):
    sy=sorted(SY|{start}); ix={s:i for i,s in enumerate(sy)}; g={}
    acc={s:{s,conv(s)} for s in sy}
    for w in W: g.setdefault((tuple(ix[s] for s in sy if w[0] in acc[s]),ix[w[-1]]),[]).append(w)
    g={k:v for k,v in g.items() if k[0]}
    return f"{len(sy)} {len(g)} {ix[start]}\n"+'\n'.join(f"{len(k[0])} {' '.join(map(str,k[0]))} {k[1]} {len(v)} {'='.join(v)}" for k,v in g.items())
if __name__=='__main__': open('full.txt','w').write(groups(F,'면'))

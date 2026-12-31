import sys,json; sys.path[:0]=['.','lp','cross']; from ringb import *
Q={q[0]:q for q in json.load(open(sys.argv[1]))}
for a in sys.argv[2:]:
    x,ban=a.split('/'); x,y,ws=Q[int(x)]; b,S,P,rest=setup6(ws,y,ban or '없'); nm=lambda g:b.g[g][0]; print(x,'S',''.join(b.S[s] for s in S),'짝',' '.join(nm(g)+'→'+nm(v) for g,v in P),'| 갈림',' '.join(map(nm,rest)))
    for l in solve6(b,S,P,b.ix[y],1,10): print('  ',l if l[:1]!='줄' else line(b,l))

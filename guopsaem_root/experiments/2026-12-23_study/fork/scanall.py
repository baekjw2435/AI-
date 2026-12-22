"""every single extra used word: does it make the pair X@P1(z) L (or W)? all word groups, t seconds each"""
from rob import *; import dumpq
t=float(sys.argv[1]); L=mk(tt=16,certs=['w2']); T=time.time(); LOG=[]
rep=[ws[0] for _,ws in L.b.g if ws[0][0]!='면']; prio='볕뉘 춤알못 겅뚱 첩첩 꽝꽝 탁객 꾼둑꾼둑 톱톱 균탁 둑지꽝 쇄겅 꽝쇄 뉘우춤 쟁볕 못둑 객객 객첩 섭섭 균핵균 쇄쇄 겅겅 뚱뚱 늠름 늠균 뚱보균 뚱그스름 꽂을땜 뿍뿍 억탁'.split(); rep.sort(key=lambda w:w not in prio)
for a in sys.argv[2:]:
    X,z=a.split('@'); U=REMX(X.split(','))+P1(z); res={'L':[],'W':[],'?':0}; t0=time.time(); gi=L.b.gi; Ug={gi[w] for w in U}
    for w in rep:
        ws=[v for v in L.b.g[gi[w]][1] if v not in U]
        if not ws: continue
        L.sett(t if w not in prio else 0.4); r=L.ask2(U+[ws[0]],'면')
        if r=='?': res['?']+=1
        else: res[r].append(ws[0]+(f'/{len(ws)}' if len(ws)>1 else '')); LOG.append((L.id(),'면',U+[ws[0]],int(r=='W')))
    print(f'{a} L-words {len(res["L"])}:',' '.join(res['L']),'| W-words',' '.join(res['W']),'| open',res['?'],'%.0fs'%(time.time()-t0),L.nb,flush=True)
n='scanall'; dumpq.save(L,LOG,n); print('cert',n,len(LOG),cert.check(F,[ws for _,ws in L.b.g],L.b.S,n+'.cert',None,None,None,conv,LOG),'%.0f'%(time.time()-T))

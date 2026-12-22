from stair import *
X=['면벚','면사포구름']; REM=[w for w in FW if w not in X]
P={'P1':('면사포구름 늠름 늠균'.split(),'균'),'P2':('면사포구름 늠름 늠급'.split(),'급'),'P3':('면벚 벚꽃잎 잎덧거름 늠름 늠균'.split(),'균'),'P4':('면벚 벚꽃잎 잎덧거름 늠름 늠급'.split(),'급')}
NM4=['늠름','늠쩍','늠균','늠급']
def hub(L,hs,KW=8,KL=8,mode=1,bud=300): L.p.stdin.write(f"-4 {len(hs)} {' '.join(str(L.b.ix[h]) for h in hs)} {KW} {KL} {mode} {bud}\n")
def ics(L,used,syl,secs,bud=150,M=1,GM=1,vb=0):
    L.p.stdin.write(f"-5 {L.b.ix[syl]} {secs} {bud} {M} {GM} {vb} {len(used)} {' '.join(str(L.b.gi[w]) for w in used)}\n"); L.p.stdin.flush(); l=L.p.stdout.readline(); L.lics=l.strip(); return l[0]
def cdf(L,used,syl,secs,bud=30):
    L.p.stdin.write(f"-6 {L.b.ix[syl]} {secs} {bud} {len(used)} {' '.join(str(L.b.gi[w]) for w in used)}\n"); L.p.stdin.flush(); l=L.p.stdout.readline(); L.lics=l.strip(); return l[0]
def repq(L,used,syl,secs,hubs,B0=3000,BQ=100,BF=400):
    """hubs: [(단어,유형)] 앞의 것이 더 쉬운 판. 유형 0 = 그 단어를 막음, 1 = 그 음절로 들어가는 단어를 막음"""
    L.p.stdin.write(f"-7 {L.b.ix[syl]} {secs} {B0} {BQ} {BF} {len(hubs)} {' '.join(f'{L.b.gi[w]} {t}' for w,t in hubs)} {len(used)} {' '.join(str(L.b.gi[w]) for w in used)}\n"); L.p.stdin.flush(); l=L.p.stdout.readline(); L.lics=l.strip(); return l[0]
def setkl(L,words):
    g=sorted({L.b.gi[w] for w in words}); L.p.stdin.write(f"-8 {len(g)} {' '.join(map(str,g))}\n")

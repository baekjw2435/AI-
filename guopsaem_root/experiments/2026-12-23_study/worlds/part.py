"""part.py total outname : prove every sibling of the critical line of P3 in one process, print which A replies stay open, save one certificate"""
import sys; src=open('tree2.py').read(); tot,out=sys.argv[1],sys.argv[2]; argv=['tree2.py','P3','',tot,out,'1.5','400','B']
cut=src.index("hot={}"); sys.argv=argv; exec(src[:cut]); hot={}
CR='균핵균 균현 현폄 폄칭 칭안현 현윤 윤멸 멸균'.split(); TF=1; LS=1; Q=400; LOG=[]
z=climb(L,U0+['늠급'],S,5,.4,end); z=climb(L,U0,S,5,.4,end)
tg=[['균핵균','균륜'],CR[:3]+['폄척']]
def note(h):
    V=U0+h; y=h[-1][-1] if h else '균'; a=ask(V,y,2)
    if a!='?': LOG.append((L.id(),y,V,int(a=='W')))
    say('NOTE',' '.join(h),y,a); return a
def run(h):
    r=Bn(U0+h,h[-1][-1],h); note(h); return r
for h in tg: run(h)
opn=[]
for i in (1,3,5,7):   # positions where A moves: after CR[:i]
    h=CR[:i]; y=h[-1][-1]; o=[]
    for w in ch(U0+h,y):
        a=ask(U0+h+[w],w[-1],.3)
        if a=='?' and w!=CR[i]: run(h+[w]); a=ask(U0+h+[w],w[-1],.5)
        elif a!='?': LOG.append((L.id(),w[-1],U0+h+[w],int(a=='W')))
        if a!='W': o.append(w+a)
    say('A NODE',' '.join(h),y,'replies',len(ch(U0+h,y)),'not W:',o)
save(L,LOG,'c_'+out); say('cert','c_'+out,len(LOG),certw.check(F,[ws for _,ws in L.b.g],L.b.S,'c_'+out+'.cert',None,None,None,conv,LOG,WW))

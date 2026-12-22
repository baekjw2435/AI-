from rq import *
G='둑슨 슨몽 몽탄면 꾼둑'.split(); W0=[w for w in D if w[0]!='면' and w not in G]; import time
# one word per (first,last) class of equal role
seen={}; 
for w in W0: seen.setdefault((w[0],w[-1]),w)
def crit(x,E):
    b=ref([('면',[x],G+E)],5)[0][0]; ws=[w for w in seen.values() if w not in E]; 
    # identical-role words: using one of several copies
    o=ref([('면',[x],G+E+[w]) for w in ws],0.5); r=[(w,a[0]) for w,a in zip(ws,o) if a[0]!=b]; return b,len(ws),r
for x,E in [(x,[]) for x in '긍억쟁험착혜객첩']+[('객',['객객']),('첩',['첩첩']),('혜',['혜휼'])]:
    print(x,E,*crit(x,E),flush=True)

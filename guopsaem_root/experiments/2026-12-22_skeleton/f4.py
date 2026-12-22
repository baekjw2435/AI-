from cmp import *
def job(a):
    path,s,h,secs,extra=a; F=open(path).read().split(); m=ModelV3('\n'.join(F).encode(),len(F)); v,c,_=m.position({'initial_syllable':s,'history':h}); c,st=m.normalize(v,c)
    if st!=-1: return len(F),s,h,'LW'[st]
    o=subprocess.run(['./t5',str(secs),'9000000']+extra,input=text(m,v,c),capture_output=True,text=True).stdout.strip()
    if '|' in o:
        A,B=o.split('| children:'); wg={}
        for w in F: wg.setdefault(m.word_group(w),w)
        gs=[g for g in range(len(m.edges)) if c[g]]; o=A+' | '+' '.join(wg[gs[int(x.split(':')[0])]]+':'+x.split(':')[1] for x in B.split())
    return len(F),s,h,extra,o
if __name__=='__main__':
    A='dict.txt'; B='/home/user/AI-/.work/research/guopsaem_root/site/words_2948.txt'
    for k in (88,120):
        open(f's{k}.txt','w').write('\n'.join(grow.sub(k)))
    J=[('s88.txt','면',[],40,[]),('s120.txt','면',[],40,[]),(A,'면',[],60,[]),(A,'꾼',[],40,[])]
    with mp.Pool(2) as p:
        for r in p.imap(job,J): print(*r,flush=True)

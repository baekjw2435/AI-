"""ld.py 이름 글자 "쓴단어" "막을 글자들(차례대로)" "짐작글자들" 단계초 한도 [옵션] : 막을 글자로 가는 단어를 모두 막고 풀고, 글자별로 되살린다. ONE=1 이면 단어 묶음 하나씩"""
import sys,os,random; sys.path.insert(0,'lp'); import eng
nm,y,U,BL,OMG,sec,pln=sys.argv[1:8]; opt=sys.argv[8] if len(sys.argv)>8 else ''; U=[w for w in U.split(',') if w]
err=open(f'lp/{nm}.err','w'); P=eng.subprocess.Popen
def po(*a,**k): k['stderr']=err; return P(*a,**k)
eng.subprocess.Popen=po
e=eng.Eng([],os.environ.get('CZ','./lp/coreZ'),secs=float(sec),tt=6,opts='SEMI 0;LIVE 60000'+(';'+opt if opt else ''))
for c in OMG:
    if c in e.ix: e.p.stdin.write(f"-21 {e.ix[c]} {e.gi['둑슨'] if c=='둑' else -1}\n")
u=[e.gi[w] for w in U if w in e.gi]; st=[]
for c in BL:
    gs=[i for i,ws in enumerate(e.g) if ws[0][-1]==c and u.count(i)<len(ws)]
    if not gs: continue
    if os.environ.get('ONE'): st+=[[g] for g in gs]
    else: st.append(gs)
F=[w for w in os.environ.get('FIRST','').split(',') if w]; La=[w for w in os.environ.get('LAST','').split(',') if w]; UB={e.gi[w] for w in os.environ.get('UNB','').split(',') if w in e.gi}
fg=[[g] for w in F if w in e.gi for g in [e.gi[w]]]; lg=[[g] for w in La if w in e.gi for g in [e.gi[w]]]; sp={g for s in fg+lg for g in s}; st=fg+[s for s in ([g for g in s if g not in sp and g not in UB] for s in st) if s]+lg
print('묶음',len(e.g),'막은 묶음',sum(map(len,st)),'단계',len(st),flush=True)
open(f'lp/{nm}.st','w').write('\n'.join(f"{i+1} {' '.join('/'.join(e.g[g]) for g in s)}" for i,s in enumerate(st)))
e.p.stdin.write(f"-60 {e.ix[y]} {len(u)} {' '.join(map(str,u))} {len(st)} {' '.join(str(len(s))+' '+' '.join(map(str,s)) for s in st)} {sec} {pln}\n"); e.p.stdin.flush(); r=e.p.stdout.readline().strip(); print(nm,y,r,flush=True)
if os.environ.get('DUMP') and 'id -1' not in r:
    i=r.split()[2]; e.p.stdin.write(f"-3 lp/{nm}.box 1 {i}\n"); e.p.stdin.flush(); print(e.p.stdout.readline().strip()); inv={}
    for w,g in e.gi.items(): inv.setdefault(g,[]).append(w)
    import pickle; pickle.dump((list(e.S),e.g,inv),open(f'lp/{nm}.meta','wb'))
print('남은 묶음:',' '.join(' '.join('/'.join(e.g[g]) for g in st[int(i)-1]) for l in open(f'lp/{nm}.err') if l.startswith('## 남은 묶음') for i in l.split()[3:]))

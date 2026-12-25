"""lz.py 이름 글자 "쓴단어" "짐작글자들" 초 한도 [옵션;..] : 두 층 풀이기(coreZ)로 온전한 판의 자리를 푼다. 둑은 둑슨이 남은 동안만 짐작한다"""
import sys,time,os; sys.path.insert(0,'lp'); import eng
nm,y,U,OMG,sec,pln=sys.argv[1:7]; opt=sys.argv[7] if len(sys.argv)>7 else ''; U=[w for w in U.split(',') if w]
err=open(f'lp/{nm}.err','w'); P=eng.subprocess.Popen
def po(*a,**k): k['stderr']=err; return P(*a,**k)
eng.subprocess.Popen=po
e=eng.Eng([],os.environ.get('CZ','./lp/coreZ'),secs=float(sec),tt=6,opts='SEMI 0;LIVE 60000'+(';'+opt if opt else ''))
for c in OMG:
    if c in e.ix: e.p.stdin.write(f"-21 {e.ix[c]} {e.gi['둑슨'] if c=='둑' else -1}\n")
if y in e.val: print('바로',e.val[y]); sys.exit()
u=[e.gi[w] for w in U if w in e.gi]; print('글자',len(e.S),'묶음',len(e.g),'판 밖 쓴단어',[w for w in U if w not in e.gi][:9],flush=True)
e.p.stdin.write(f"-50 {e.ix[y]} {len(u)} {' '.join(map(str,u))} {sec} {pln}\n"); e.p.stdin.flush(); print(nm,y,e.p.stdout.readline().strip(),flush=True)
if os.environ.get('DUMP'):
    e.p.stdin.write(f"-52 lp/{nm}.box\n"); e.p.stdin.flush(); print(e.p.stdout.readline().strip()); inv={}
    for w,g in e.gi.items(): inv.setdefault(g,[]).append(w)
    import pickle; pickle.dump((list(e.S),e.g,inv),open(f'lp/{nm}.meta','wb'))

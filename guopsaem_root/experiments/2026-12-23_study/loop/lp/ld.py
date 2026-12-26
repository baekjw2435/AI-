"""ld.py 이름 글자 "쓴단어" "막을 글자들(차례대로)" "짐작글자들" 단계초 한도 [옵션] : 막을 글자로 가는 단어를 모두 막고 풀고, 글자별로 되살린다. ONE=1 이면 단어 묶음 하나씩"""
import sys,os,random; sys.path.insert(0,'lp'); import eng
nm,y,U,BL,OMG,sec,pln=sys.argv[1:8]; opt=sys.argv[8] if len(sys.argv)>8 else ''; U=[w for w in U.split(',') if w]
open(f'lp/{nm}.pid','w').write(str(os.getpgrp())); err=open(f'lp/{nm}.err','w'); P=eng.subprocess.Popen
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
if os.environ.get('CHK'): # 첫 계단도 묶어서: ORD 단어는 하나씩 먼저, 나머지는 CHK개씩, BLKW(막아도 되는 것)는 맨 뒤
    ck_=int(os.environ['CHK']); bw={e.gi[w] for w in os.environ.get('BLKW','').split(',') if w in e.gi}; hw={e.gi[w] for w in os.environ.get('ORD','').split(',') if w in e.gi}; al_=[g for s_ in st for g in s_]; h_=[g for g in al_ if g in hw and g not in bw]; m_=[g for g in al_ if g not in hw and g not in bw]; z_=[g for g in al_ if g in bw]; st=[[g] for g in h_]+[m_[i:i+ck_] for i in range(0,len(m_),ck_)]+[z_[i:i+ck_] for i in range(0,len(z_),ck_)]
print('묶음',len(e.g),'막은 묶음',sum(map(len,st)),'단계',len(st),flush=True)
RS=os.environ.get('RESUME')
BX=os.environ.get('BOX')
if BX: # 상자만 빌리기: 다른 실행들(쉼표로 여럿)의 중간 저장에서 상자만 읽고 뿌리와 단계는 새로 잡는다
    import struct; x={g for s in st for g in s}|({e.gi[w.split('/')[0]] for l in open(f'lp/{RS}.all') for w in l.split()} if RS else set())
    for bn in BX.split(','): x|={e.gi[w.split('/')[0]] for l in open(f'lp/{bn}.all') for w in l.split()}
    x=sorted(x); e.p.stdin.write(f"-63 {len(x)} {' '.join(map(str,x))}\n"); ALLW=[['/'.join(e.g[g])] for g in x]
    for bn in BX.split(','):
        import bxf; t_b,big_b=bxf.share(bn); e.p.stdin.write(f"-61 {t_b}\n"); e.p.stdin.flush(); print('상자 빌리기',bn,e.p.stdout.readline().strip(),flush=True); big_b or os.remove(t_b)
if RS: # 이어 하기: 앞 실행의 단계 목록에서 남은 것만
    old=[l.split()[1:] for l in open(f'lp/{RS}.st')]; rest=[int(x) for x in open(f'lp/{RS}.ck.rest')]; st=[[e.gi[w.split('/')[0]] for w in old[i-1]] for i in rest]
    fs=set(g for s in fg for g in s) if os.environ.get('REORD') else set(); st=[s for s in fg if s in st]+[s for s in st if s[0] not in fs] if fs else st
    CH=int(os.environ.get('CH','0'))
    if CH: # 남은 묶음을 CH개씩 한 단계로. DEFER(쉼표)는 하나씩 맨 뒤로, HEAD(쉼표)는 하나씩 맨 앞으로
        D={e.gi[w] for w in os.environ.get('DEFER','').split(',') if w in e.gi}; H={e.gi[w] for w in os.environ.get('HEAD','').split(',') if w in e.gi}; fl=[g for s in st for g in s]; md=[g for g in fl if g not in D and g not in H]; st=[[g] for g in fl if g in H]+[md[i:i+CH] for i in range(0,len(md),CH)]+[[g] for g in fl if g in D and g not in H]
    if os.environ.get('STF'): # 단계를 파일로 정하기: 한 줄이 한 단계
        s2=[[e.gi[w] for w in l.split()] for l in open(os.environ['STF']) if l.split()]; assert sorted(g for x in s2 for g in x)==sorted(g for x in st for g in x),'단계 파일이 남은 묶음과 다름'; st=s2
    AL=([l.split() for l in open(f'lp/{RS}.all')] if os.path.exists(f'lp/{RS}.all') else old) if not BX else ALLW; ALLW=AL
    x=[e.gi[w.split('/')[0]] for v in AL for w in v]; e.p.stdin.write(f"-63 {len(x)} {' '.join(map(str,x))}\n"); e.p.stdin.write(f"-61 lp/{RS}.ck\n"); e.p.stdin.flush(); print('이어 하기',RS,e.p.stdout.readline().strip(),'남은 단계',len(st),flush=True)
e.p.stdin.write(f"-62 lp/{nm}.ck\n")
open(f'lp/{nm}.all','w').write('\n'.join(' '.join(v) for v in ALLW) if RS or BX else '\n'.join(' '.join('/'.join(e.g[g]) for g in s) for s in st))
open(f'lp/{nm}.st','w').write('\n'.join(f"{i+1} {' '.join('/'.join(e.g[g]) for g in s)}" for i,s in enumerate(st)))
kp={e.gi[w] for w in os.environ.get('KEEPL','').split(',') if w}      # 끝까지 막아 둘 단어: 뒤쪽 단계에서 빼고 쓴 단어로 둔다(되살리다 증명이 바뀌지 않게)
while kp and st and set(st[-1])<=kp: u+=[g for g in st[-1] for _ in e.g[g]]; st=st[:-1]
e.p.stdin.write(f"-60 {e.ix[y]} {len(u)} {' '.join(map(str,u))} {len(st)} {' '.join(str(len(s))+' '+' '.join(map(str,s)) for s in st)} {sec} {pln}\n"); e.p.stdin.flush(); r=e.p.stdout.readline().strip(); print(nm,y,r,flush=True)
if os.environ.get('DUMP') and 'id -1' not in r:
    i=r.split()[2]; e.p.stdin.write(f"-3 lp/{nm}.box 1 {i}\n"); e.p.stdin.flush(); print(e.p.stdout.readline().strip()); inv={}
    for w,g in e.gi.items(): inv.setdefault(g,[]).append(w)
    import pickle; pickle.dump((list(e.S),e.g,inv),open(f'lp/{nm}.meta','wb'))
print('남은 묶음:',' '.join(' '.join('/'.join(e.g[g]) for g in st[int(i)-1]) for l in open(f'lp/{nm}.err') if l.startswith('## 남은 묶음') for i in l.split()[3:]))

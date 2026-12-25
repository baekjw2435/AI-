"""f2ck.py 이름 "앞에 둘 둑 단어들" : 증명서 F(둑슨·둑지꽝을 '둑뷁'으로 바꾼 사전의 면 증명)를 '둑으로 가는 묶음만 막은 온전한 사전'의 이어 하기 파일(lp/이름.ck .ck.rest .st .all)로 바꾼다"""
import sys,struct,os,collections; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); nm=sys.argv[1]; first=sys.argv[2].split(',')
D='/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-23_study/loop/certs/full_mod_duk'
G=[l.split() for l in open(f'{D}/F.grp')]; SY=open(f'{D}/F.syl').read().split(); root=open(f'{D}/F.q').read().split(); print('물음',root)
duk=sorted({e.gi[w] for w in e.gi if w[-1]=='둑'}); DS=set(duk); print('둑으로 가는 묶음',['/'.join(e.g[g]) for g in duk])
mp=[]; # F 묶음 → 풀이기 묶음(-1: 정해진 글자 쪽이라 풀이기에 없음, -2: 둑뷁)
for ws in G:
    if ws[0]=='둑뷁': mp.append(-2); continue
    s={e.gi.get(w,-1) for w in ws}; assert len(s)==1,(ws,s); g=s.pop(); assert g<0 or sorted(e.g[g])==sorted(ws),(ws,e.g[g]); mp.append(g)
st=collections.Counter(); REC={}; KID={}; n=0; bad=set(); rootid=None; kept=set()
for l in open('lp/F/F.cert'):
    a,_,b=l.partition('|'); t=a.split(); i,y,r=int(t[0]),SY[int(t[1])],int(t[2])
    if y=='둑' or y not in e.ix: st['버린 글자 '+('둑' if y=='둑' else '정해진 글자')]+=1; bad.add(i); continue
    c={}; vac=False
    for q in t[4:]:
        g,lo,hi=map(int,q.split(',')); m=mp[g]
        if m==-2: st['둑뷁 조건']+=1; continue
        if m<0: st['정해진 묶음 조건']+=1; continue
        if m in DS:
            if lo>0: vac=True
            continue
        c[m]=(lo,255 if hi<0 or hi>=len(e.g[m]) else hi)
    if vac: st['둑 단어가 남아야 하는 상자']+=1
    for g in duk: c[g]=(0,0)
    k=[]
    for x in b.split():
        g,z=map(int,x.split(',')); m=mp[g]
        if m in DS: st['둑으로 두는 수']+=1; continue
        if m<0: st['풀이기에 없는 수']+=1; continue
        if z in bad: st['버린 자식']+=1; continue
        k.append((m,z))
    if r==1 and not k: st['수 없는 W']+=1
    # 이미 쓴 조건(상한 있는 것)을 앞에
    cs=sorted(c.items(),key=lambda t:t[1][1]==255); KID[i]=[z for _,z in k]; REC[i]=(struct.pack('<4i',i,e.ix[y],r,len(cs))+b''.join(struct.pack('<HBB',g,lo,hi) for g,(lo,hi) in cs)+struct.pack('<i',len(k))+b''.join(struct.pack('<2i',*q) for q in k)); n+=1; st['조건']+=len(cs)
    if y==root[0] and r==0 and all(hi==255 for g,(lo,hi) in c.items() if g not in DS): rootid=i; st['뿌리 후보']+=1
# 자식이 먼저 오도록 뿌리에서부터 뒤차례로 적는다(고리가 있으면 멈춘다)
seen={}; order=[]; stk=[(rootid,0)]
while stk:
    x,j=stk.pop()
    if j==0:
        if seen.get(x)==2: continue
        assert seen.get(x)!=1,'고리'; seen[x]=1
    if j<len(KID[x]):
        stk.append((x,j+1)); z=KID[x][j]
        if seen.get(z)!=2: assert seen.get(z)!=1,'고리'; stk.append((z,0))
    else: seen[x]=2; order.append(x)
new={x:i for i,x in enumerate(order)}; n=len(order); out=open(f'lp/{nm}.ck.body','wb')
for x in order:
    b=REC[x]; m=4*len(KID[x])*2; out.write(struct.pack('<i',new[x])+b[4:len(b)-m]); ks=struct.unpack(f'<{2*len(KID[x])}i',b[len(b)-m:]) if m else (); out.write(b''.join(struct.pack('<2i',ks[2*j],new[ks[2*j+1]]) for j in range(len(ks)//2)))
rootid=new[rootid]
out.close(); print('상자',n,dict(st),'뿌리',rootid)
with open(f'lp/{nm}.ck','wb') as f:
    f.write(struct.pack('<4i',1,0,rootid,n)); f.write(open(f'lp/{nm}.ck.body','rb').read()); f.write(struct.pack('<i',0x5A5A))
os.remove(f'lp/{nm}.ck.body'); fd=[e.gi[w] for w in first]; assert set(fd)==DS,(fd,duk); S=['/'.join(e.g[g]) for g in fd]
open(f'lp/{nm}.st','w').write('\n'.join(f'{i+1} {s}' for i,s in enumerate(S))); open(f'lp/{nm}.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(S)))+'\n')
old=[l.split() for l in open('lp/h1.all')] if os.path.exists('lp/h1.all') else [l.split()[1:] for l in open('lp/hA.st')]; ALL=[[S[0]]]+[[s] for s in S[1:]]+[v for v in old if v[0] not in S]; open(f'lp/{nm}.all','w').write('\n'.join(' '.join(v) for v in ALL)); print('전체 묶음',len(ALL))

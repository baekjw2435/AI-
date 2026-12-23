import sys; n,root,res=sys.argv[1],sys.argv[2],sys.argv[3]; G=[l.split() for l in open(n+'.grp')]; S=open(n+'.syl').read().split(); B={}; 
for l in open(n+'.cert'):
    if l[0]=='R': continue
    a,_,k=l.partition('|'); a=a.split(); B[int(a[0])]=(S[int(a[1])],a[2],[tuple(map(int,x.split(','))) for x in a[4:]],[tuple(map(int,x.split(','))) for x in k.split()])
r=[i for i,b in B.items() if b[0]==root and b[1]==res]; print('뿌리',len(r))
seen=set()
def go(i,d,w):
    y,rs,c,k=B[i]; need=[G[g][0]+(f'x{lo}' if lo>1 else '') for g,lo,hi in c if lo>0]; gone=[G[g][0] for g,lo,hi in c if 0<=hi<len(G[g])]
    print('  '*d+(w+' → ' if w else '')+y,'승' if rs=='1' else '패',('(위와 같음)' if i in seen else ''),'' if i in seen else f'남아야 {len(need)}: '+' '.join(need[:12])+(' …' if len(need)>12 else '')+(f' | 닫힘' if not k else ''))
    if i in seen: return
    seen.add(i)
    for g,j in k: go(j,d+1,'/'.join(G[g][:3]))
r.sort(key=lambda i:len(B[i][2])); go(r[0],0,'')
print('쓰인 상자',len(seen))

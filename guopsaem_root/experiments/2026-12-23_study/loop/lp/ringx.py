"""보호 고리 정리의 전수 확인(a판, 첫 단어가 다 없어진 2막): 뼈대 단어의 모든 부분집합에 대해, 보호 고리가 남아 있으면 면S가 언제나 지는 수인가"""
import sys,subprocess; sys.path[:0]=['lp','cross']; from ring import *
src=r'''
#include <bits/stdc++.h>
using namespace std; int N,K,s0,want; int S[32],T[32],pm; vector<vector<signed char>> m; // m[y][mask]
int main(){ scanf("%d %d %d %d %d",&N,&K,&s0,&want,&pm); for(int i=0;i<K;i++) scanf("%d %d",&S[i],&T[i]); size_t M=1ull<<K; vector<vector<bool>> W(N,vector<bool>(M)); // mask = 남은 단어. 남은 것이 적은 쪽부터
 for(size_t a=0;a<M;a++) for(int y=0;y<N;y++){ bool w=false; for(int i=0;i<K&&!w;i++) if(a>>i&1&&S[i]>>y&1&&!W[T[i]][a&~(1ull<<i)]) w=true; W[y][a]=w; }
 long ok=0,bad=0,fl=0,nf=0; for(size_t a=0;a<M;a++){ bool flip=W[s0][a]==(bool)want; if((a&pm)==pm){ flip?bad++:ok++; } else flip?fl++:nf++; } printf("보호 고리가 남은 상태 %ld개: 면S가 지는 수 %ld, 이기는 수 %ld | 하나라도 쓰인 상태: 이기는 수 %ld, 지는 수 %ld\n",ok+bad,ok,bad,fl,nf); }
'''
open('lp/ringx.cpp','w').write(src); subprocess.run('g++ -O2 -o lp/ringx lp/ringx.cpp',shell=True,check=True)
for S,s0,want,pr in (('벚','잎',1,['늠름','욱욱']),('사포구름','름',0,['늠름']),('역첩','첩',0,['첩첩']),('회객','객',0,['객객'])):
    R=comp(s0); ix={x:i for i,x in enumerate(R)}; ws=sorted(RS[s0]); L=[]
    for w in ws: L.append(f"{sum(1<<ix[x] for x in R if x in acc[w])} {ix[w[-1]]}")
    o=subprocess.run(['./lp/ringx'],input=f"{len(R)} {len(ws)} {ix[s0]} {want} {sum(1<<ws.index(p) for p in pr)}\n"+'\n'.join(L),capture_output=True,text=True).stdout.strip(); print('면'+S,'글자',len(R),'단어',len(ws),'보호',pr,'|',o,flush=True)


#include <bits/stdc++.h>
using namespace std; int N,K,s0,want; int S[32],T[32],pm; vector<vector<signed char>> m; // m[y][mask]
int main(){ scanf("%d %d %d %d %d",&N,&K,&s0,&want,&pm); for(int i=0;i<K;i++) scanf("%d %d",&S[i],&T[i]); size_t M=1ull<<K; vector<vector<bool>> W(N,vector<bool>(M)); // mask = 남은 단어. 남은 것이 적은 쪽부터
 for(size_t a=0;a<M;a++) for(int y=0;y<N;y++){ bool w=false; for(int i=0;i<K&&!w;i++) if(a>>i&1&&S[i]>>y&1&&!W[T[i]][a&~(1ull<<i)]) w=true; W[y][a]=w; }
 long ok=0,bad=0,fl=0,nf=0; for(size_t a=0;a<M;a++){ bool flip=W[s0][a]==(bool)want; if((a&pm)==pm){ flip?bad++:ok++; } else flip?fl++:nf++; } printf("보호 고리가 남은 상태 %ld개: 면S가 지는 수 %ld, 이기는 수 %ld | 하나라도 쓰인 상태: 이기는 수 %ld, 지는 수 %ld\n",ok+bad,ok,bad,fl,nf); }

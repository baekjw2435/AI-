// t.cpp 씨 판수 : 넓힌 훔치기 정리를 무작위 작은 게임으로 시험.
// 정리: 글자 y 에 제자리말 l(y 에서만 낼 수 있음, 남은 수 1)이 있다. y 에서 나가는 모든 산 말 m:y->z 에 대해 P_m(m 씀, l 남음)과 Q_m(m, l 씀)의 산 말 그림 GP, GQ 를 구하고
// U=GP∪GQ 에서 z 로부터 y 에 닿지 못하면, y 를 받은 쪽이 이긴다. 산 말: 늘 이기는 글자(고정점)로 가지 않고 닿을 수 있는 말.
// 늘 이기는 글자 W*: 막다른(늘 지는) 글자로 가는 남은 말이 있는 글자. 늘 지는 글자 L*: 나가는 말이 없거나 모두 W* 로 가는 글자.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; int n,m; int fr_[32],to_[32]; 
struct G{ unsigned live; unsigned W; };
map<pair<unsigned,int>,bool> memo; bool win(unsigned a,int y){ auto k=make_pair(a,y); auto it=memo.find(k); if(it!=memo.end()) return it->second; bool r=false; for(int i=0;i<m&&!r;i++) if(a>>i&1&&fr_[i]==y) r=!win(a&~(1u<<i),to_[i]); return memo[k]=r; }
// 고정점. W*: L* 로 가는 남은 말이 있음. 그 말은 내면 게임이 끝나므로 '다 써 버릴' 수 없다. 단, L* 이 '모두 W* 로 간다' 꼴일 때도 마찬가지(내면 이긴다)
G stat(unsigned a){ unsigned W=0,L=0; bool ch=true; while(ch){ ch=false; for(int y=0;y<n;y++){ if(W>>y&1||L>>y&1) continue; bool all=true,w=false; for(int i=0;i<m;i++) if(a>>i&1&&fr_[i]==y){ if(L>>to_[i]&1) w=true; if(!(W>>to_[i]&1)) all=false; } if(w){ W|=1u<<y; ch=true; } else if(all){ L|=1u<<y; ch=true; } } } unsigned lv=0; for(int i=0;i<m;i++) if(a>>i&1&&!(W>>to_[i]&1)) lv|=1u<<i; return {lv,W}; }
unsigned reach(unsigned lv,int z,unsigned&g){ unsigned R=1u<<z; g=0; bool ch=true; while(ch){ ch=false; for(int i=0;i<m;i++) if(lv>>i&1&&R>>fr_[i]&1){ g|=1u<<i; if(!(R>>to_[i]&1)){ R|=1u<<to_[i]; ch=true; } } } return R; }
bool lemma(unsigned a,int y){ int l=-1,c=0; for(int i=0;i<m;i++) if(a>>i&1&&fr_[i]==y&&to_[i]==y) l=i,c++; if(c!=1) return false; G s=stat(a); for(int i=0;i<m;i++) if(a>>i&1&&fr_[i]==y&&i!=l){ int z=to_[i]; if(s.W>>z&1) continue; /* 늘 이기는 글자로 가는 말은 내지 않는다 */ unsigned p=a&~(1u<<i),q=p&~(1u<<l),gp,gq; G P=stat(p),Q=stat(q); reach(P.live,z,gp); reach(Q.live,z,gq); unsigned d; unsigned R=reach(gp|gq,z,d); if(R>>y&1) return false; } return true; }
int main(int c,char**v){ unsigned seed=atoi(v[1]); long T=atol(v[2]); mt19937 r(seed); long hit=0,bad=0,nt=0,old=0; for(long t=0;t<T;t++){ n=3+r()%5; m=n+r()%(18-n); int y=0; for(int i=0;i<m;i++){ fr_[i]=r()%n; to_[i]=r()%n; if(i==0) fr_[i]=to_[i]=y; else if(fr_[i]==y&&to_[i]==y) to_[i]=1+r()%(n-1); } unsigned a=(1u<<m)-1; memo.clear(); if(!lemma(a,y)) continue; hit++; bool in=false; for(int i=1;i<m;i++) in|=to_[i]==y; nt+=in; if(!win(a,y)){ bad++; if(bad<4){ printf("어긋남 n%d:",n); for(int i=0;i<m;i++) printf(" %d>%d",fr_[i],to_[i]); puts(""); } } G s=stat(a); old+=s.W>>y&1; }
  printf("판 %ld 걸린 판 %ld (들어오는 말이 있는 판 %ld, 고정점만으로도 알던 판 %ld) 어긋남 %ld\n",T,hit,nt,old,bad); }

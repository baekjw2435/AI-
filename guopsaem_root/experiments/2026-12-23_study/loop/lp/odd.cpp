// 홀수 되돌이 정리의 전수 대조.
// 산 고리 글자 s: 전용 고리(출발 {s}, 도착 s)가 정확히 하나 남은 글자.
// 정리: 산 고리 s를 받은 쪽이 지면, s에서 시작해 (고리 h를 빼고) 단어를 이어 가는 길이 있어서
//   중간 글자는 모두 산 고리가 아니고 상수(닫힘으로 정해진 글자)도 아니며,  (A) 홀수 번째에 s로 돌아오거나 (B) 다른 산 고리 글자 t에 닿는데 그 자리(h 있거나 없거나)에서 t를 받은 쪽이 진다.
// 따름: 자기 고리 말고 홀수 순환이 전혀 없는 판에서는 산 고리를 받은 쪽이 언제나 이긴다.
#include <bits/stdc++.h>
using namespace std; int N,K,S[16],T[16]; int8_t mem[8][1<<14];
bool win(int y,int m){ int8_t&r=mem[y][m]; if(r>=0) return r; r=0; for(int i=0;i<K;i++) if(m>>i&1&&S[i]>>y&1&&!win(T[i],m&~(1<<i))){ r=1; break; } return r; }
int hl[8]; // 전용 고리 번호
bool live(int s,int m){ return hl[s]>=0&&m>>hl[s]&1; }
int clo(int m){ int W=0,L=0; bool ch=true; while(ch){ ch=false; for(int s=0;s<N;s++) if(!((W|L)>>s&1)){ bool g=false,o=true; for(int i=0;i<K;i++) if(m>>i&1&&S[i]>>s&1){ if(L>>T[i]&1) g=true; if(!(W>>T[i]&1)) o=false; } if(g){W|=1<<s;ch=true;} else if(o){L|=1<<s;ch=true;} } } return W|L; }
int s0,h0; bool useC; 
bool find(int y,int m,int odd){ // m: h0를 뺀 남은 단어. y에 와 있음, 지금까지 수의 홀짝 odd
  for(int i=0;i<K;i++) if(m>>i&1&&S[i]>>y&1){ int t=T[i],m2=m&~(1<<i),o=odd^1; if(t==s0){ if(o) return true; if(find(t,m2,o)) return true; continue; } if(live(t,m2)){ if(!win(t,m2)||!win(t,m2|1<<h0)) return true; continue; } if(useC&&((clo(m2)&clo(m2|1<<h0))>>t&1)&&win(t,m2)==win(t,m2|1<<h0)) continue; if(find(t,m2,o)) return true; } return false; }
int main(int a,char**v){ mt19937 G(atoi(v[1])); double end=atof(v[2]); auto t0=chrono::steady_clock::now(); long boards=0,lv=0,ls=0,bad=0,bi=0,bil=0,bibad=0; while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<end){ bool bip=G()%3==0; N=3+G()%4; K=0; for(int i=0;i<N;i++) hl[i]=-1; for(int i=0;i<N;i++) if(G()%2){ hl[i]=K; S[K]=1<<i; T[K++]=i; } int e=3+G()%8; for(int j=0;j<e&&K<14;j++){ int x=G()%N,y=G()%N; if(x==y) continue; if(bip&&(x+y)%2==0) continue; S[K]=1<<x; if(G()%5==0){ int z=G()%N; if(z!=y&&(!bip||(z+y)%2)) S[K]|=1<<z; } T[K++]=y; }
    for(int y=0;y<N;y++) memset(mem[y],-1,1<<K); boards++;
    for(int rep=0;rep<8;rep++){ int m=(1<<K)-1; if(rep) for(int i=0;i<K;i++) if(G()%4==0) m&=~(1<<i); for(int s=0;s<N;s++) if(live(s,m)){ bool w=win(s,m); if(bip){ bil++; bibad+=!w; } lv++; if(!w){ ls++; s0=s;h0=hl[s]; useC=true; if(!find(s,m&~(1<<h0),0)) bad++; } } } }
  printf("판 %ld 산 고리 자리 %ld, 지는 것 %ld, 그중 정리의 길이 없는 것 %ld | 홀수 순환 없는 판: 산 고리 %ld, 지는 것 %ld\n",boards,lv,ls,bad,bil,bibad); }

// 고리 정리의 전수 대조. 판: 글자 N개, 단어 (출발 모임, 도착). 전용 고리 h: 출발 모임 {s}, 도착 s.
// 닫힘 C(GS): GS(고리 남은 글자 모임)를 승으로 놓고, 모든 출구가 승이면 패, 패로 가는 단어가 있으면 승. 검사할 s는 미정으로 둔다.
// 조건(s): b자리 = s의 출구 도착점(고리 제외, 상수 제외). b자리의 단어 도착점(상수·s 제외)은 a자리. a자리의 단어 도착점은 b자리, 그것이 s면 새는 것.
// 차례로 쌓기: 앞서 넣은 것만 상수로 놓고 새지 않는 s를 하나씩 GS에 넣는다.
// 정리: 이렇게 쌓은 GS에서, 고리가 남은 s∈GS를 받은 쪽은 이긴다. 또 닫힘이 정한 값은 참값이다.
#include <bits/stdc++.h>
using namespace std; int N,K; int S[16],T[16]; int8_t mem[8][1<<14];
bool win(int y,int m){ int8_t&r=mem[y][m]; if(r>=0) return r; r=0; for(int i=0;i<K;i++) if(m>>i&1&&S[i]>>y&1&&!win(T[i],m&~(1<<i))){ r=1; break; } return r; }
// 닫힘: W, L 비트. unk=미정으로 둘 글자(-1 없음)
void clo(int m,int GS,int unk,int&W,int&L){ W=GS; L=0; if(unk>=0) W&=~(1<<unk); bool ch=true; while(ch){ ch=false; for(int s=0;s<N;s++) if(s!=unk&&!((W|L)>>s&1)){ bool g=false,o=true; for(int i=0;i<K;i++) if(m>>i&1&&S[i]>>s&1){ if(L>>T[i]&1) g=true; if(!(W>>T[i]&1)) o=false; } if(g){W|=1<<s;ch=true;} else if(o){L|=1<<s;ch=true;} } } }
bool leak(int m,int GS,int s,int h){ int W,L; clo(m,GS,s,W,L); int C=W|L; int A=0,B=0; for(int i=0;i<K;i++) if(m>>i&1&&i!=h&&S[i]>>s&1) B|=1<<T[i]; B&=~C; if(B>>s&1) return true; 
  while(true){ int A0=A,B0=B; for(int i=0;i<K;i++) if(m>>i&1&&i!=h){ if(S[i]&B) A|=1<<T[i]; } A&=~C; A&=~(1<<s); for(int i=0;i<K;i++) if(m>>i&1&&i!=h) if(S[i]&A){ if(T[i]==s) return true; B|=1<<T[i]; } B&=~C; if(A==A0&&B==B0) return false; } }
int main(int a,char**v){ mt19937 R(atoi(v[1])); double end=atof(v[2]); auto t0=chrono::steady_clock::now(); long n=0,gs=0,bad=0,decided=0,badc=0,naive=0,naivebad=0; int mode=a>3?atoi(v[3]):0; 
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<end){ N=3+R()%4; K=0; int nl=1+R()%min(N,3); vector<int> pl(N); iota(pl.begin(),pl.end(),0); shuffle(pl.begin(),pl.end(),R); vector<int> hl(N,-1); for(int i=0;i<nl;i++){ hl[pl[i]]=K; S[K]=1<<pl[i]; T[K++]=pl[i]; } int ex=3+R()%8; for(int i=0;i<ex;i++){ int x=R()%N,y=R()%N; if(x==y&&R()%4) continue; S[K]=1<<x; if(R()%5==0) S[K]|=1<<(R()%N); T[K++]=y; }
    memset(mem,-1,sizeof mem); 
    for(int rep=0;rep<6;rep++){ int m=(1<<K)-1; if(rep) for(int i=0;i<K;i++) if(R()%4==0) m&=~(1<<i);
      int G0=0,GS=0; for(int s=0;s<N;s++) if(hl[s]>=0&&m>>hl[s]&1) G0|=1<<s;
      while(true){ int add=0; for(int s=0;s<N;s++) if((G0&~GS)>>s&1){ int W,L; clo(m,GS,-1,W,L); if(W>>s&1) continue; if(!leak(m,GS,s,hl[s])){ add=1<<s; break; } } if(!add) break; GS|=add; }
      n++; for(int s=0;s<N;s++) if(G0>>s&1){ naive++; naivebad+=!win(s,m); } for(int s=0;s<N;s++) if(GS>>s&1){ gs++; if(!win(s,m)){ if(!bad++){ printf("반례 s=%d N=%d:",s,N); for(int i=0;i<K;i++) if(m>>i&1) printf(" (%x>%d)",S[i],T[i]); puts(""); } } }
      int W,L; clo(m,GS,-1,W,L); for(int s=0;s<N;s++) if((W|L)>>s&1){ decided++; badc+=win(s,m)!=(W>>s&1); } } }
  printf("판 %ld | 정리가 이긴다고 한 고리 자리 %ld, 틀림 %ld | 닫힘이 정한 값 %ld, 틀림 %ld | 조건 없이 모두 승이라 하면 %ld 중 %ld 틀림\n",n,gs,bad,decided,badc,naive,naivebad); }

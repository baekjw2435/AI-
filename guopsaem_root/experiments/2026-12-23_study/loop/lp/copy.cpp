// 따라 두기 정리의 전수 대조.
// 판 1 = R+D1, 판 2 = R+D2 (D1, D2는 겹치지 않는 추가 단어), 같은 글자 z에서 시작.
// C: 두 판 모두에서 성립하는 상수 글자. (D1·D2가 어떻게 남아 있어도 성립하게: 패 = R+D1+D2의 모든 출구가 상수 승, 승 = R에 상수 패로 가는 단어가 있음)
// b자리(판1에서 상대가 두고 이기는 중, 판2에서 내가 두고 지는 중)에서 시작. b자리 --R단어--> a자리 --R단어--> b자리.
// 새는 것: b자리에 D1 단어가 있거나, a자리에 D2 단어가 있음 (상수 글자로 가는 단어도 포함해 모두 센다. 단 도착이 상수 승이면 지는 수라 뺀다).
// 정리: 새지 않으면 V(z;R+D1)=승 이면 V(z;R+D2)=승.
#include <bits/stdc++.h>
using namespace std; int N,K,S[16],T[16]; int8_t mem[8][1<<15];
bool win(int y,int m){ int8_t&r=mem[y][m]; if(r>=0) return r; r=0; for(int i=0;i<K;i++) if(m>>i&1&&S[i]>>y&1&&!win(T[i],m&~(1<<i))){ r=1; break; } return r; }
void clo(int R,int All,int&W,int&L){ W=L=0; bool ch=true; while(ch){ ch=false; for(int s=0;s<N;s++) if(!((W|L)>>s&1)){ bool g=false,o=true; for(int i=0;i<K;i++) if(S[i]>>s&1){ if(R>>i&1&&L>>T[i]&1) g=true; if(All>>i&1&&!(W>>T[i]&1)) o=false; } if(g){W|=1<<s;ch=true;} else if(o){L|=1<<s;ch=true;} } } }
int main(int a,char**v){ mt19937 G(atoi(v[1])); double end=atof(v[2]); auto t0=chrono::steady_clock::now(); long n=0,ap=0,act=0,bad=0,nb=0,eq=0; while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<end){ N=3+G()%4; K=5+G()%9; for(int i=0;i<K;i++){ S[i]=1<<(G()%N); if(G()%5==0) S[i]|=1<<(G()%N); T[i]=G()%N; } for(int y=0;y<N;y++) memset(mem[y],-1,1<<K);
    for(int rep=0;rep<12;rep++){ int R=0,D1=0,D2=0; for(int i=0;i<K;i++){ int q=G()%8; if(q==0) D1|=1<<i; else if(q==1) D2|=1<<i; else if(q!=2) R|=1<<i; } int W,L; clo(R,R|D1|D2,W,L); int C=W|L;
      for(int z=0;z<N;z++){ n++; bool w1=win(z,R|D1),w2=win(z,R|D2); if(w1&&!w2) nb++; if(C>>z&1){ if(w1!=w2||w1!=(bool)(W>>z&1)) bad++; continue; } int A=0,B=1<<z; bool lk=false; while(!lk){ int A0=A,B0=B; for(int i=0;i<K;i++){ bool dead=W>>T[i]&1; if(S[i]&B&&!dead){ if(D1>>i&1) lk=true; if(R>>i&1&&!(C>>T[i]&1)) A|=1<<T[i]; } if(S[i]&A&&!dead){ if(D2>>i&1) lk=true; if(R>>i&1&&!(C>>T[i]&1)) B|=1<<T[i]; } } if(A==A0&&B==B0) break; } if(!lk){ ap++; act+=w1; if(w1&&!w2){ if(!bad++){ printf("반례 z=%d R:",z); for(int i=0;i<K;i++) if(R>>i&1) printf(" %x>%d",S[i],T[i]); printf(" D1:"); for(int i=0;i<K;i++) if(D1>>i&1) printf(" %x>%d",S[i],T[i]); printf(" D2:"); for(int i=0;i<K;i++) if(D2>>i&1) printf(" %x>%d",S[i],T[i]); puts(""); } } } } } }
  printf("물음 %ld | 조건 없이 보면 어긋남 %ld | 정리가 적용됨 %ld (판1 승 %ld) 틀림 %ld\n",n,nb,ap,act,bad); }

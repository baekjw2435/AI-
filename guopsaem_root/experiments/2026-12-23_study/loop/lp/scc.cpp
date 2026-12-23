// 짝수 덩어리 정리(강한 형태) 전수 대조. 닫힘 표시 + "안 정해진 글자들의 강한 연결 덩어리에 (하나뿐인 전용 고리를 빼고) 홀수 순환이 없으면 그 안의 산 고리는 모두 승"을 되풀이.
// MODE 0: 정리대로. MODE 1: 홀수 순환 조건을 일부러 없앰(틀려야 정상)
#include <bits/stdc++.h>
using namespace std; int N,K,S[18],T[18]; int8_t mem[8][1<<14];
bool win(int y,int m){ int8_t&r=mem[y][m]; if(r>=0) return r; r=0; for(int i=0;i<K;i++) if(m>>i&1&&S[i]>>y&1&&!win(T[i],m&~(1<<i))){ r=1; break; } return r; }
int W,L; void clo(int m){ bool ch=true; while(ch){ ch=false; for(int s=0;s<N;s++) if(!((W|L)>>s&1)){ bool g=false,o=true; for(int i=0;i<K;i++) if(m>>i&1&&S[i]>>s&1){ if(L>>T[i]&1) g=true; if(!(W>>T[i]&1)) o=false; } if(g){W|=1<<s;ch=true;} else if(o){L|=1<<s;ch=true;} } } }
int lem(int m,int mode){ int U=((1<<N)-1)&~(W|L),adj[8]={},live=0,so=0; for(int s=0;s<N;s++) if(U>>s&1){ int n=0; bool p=true; for(int i=0;i<K;i++) if(m>>i&1&&S[i]>>s&1&&U>>T[i]&1){ if(T[i]==s){ n++; if((S[i]&U)!=1<<s) p=false; } else adj[s]|=1<<T[i]; } if(n==1&&p) live|=1<<s; else if(n) so|=1<<s; }
  int re[8]; for(int s=0;s<N;s++) re[s]=1<<s; for(int k=0;k<N;k++) for(int s=0;s<N;s++) if(U>>s&1) for(int t=0;t<N;t++) if(re[s]>>t&1) re[s]|=adj[t];
  int add=0; for(int s=0;s<N;s++) if(live>>s&1){ int c=0; for(int t=0;t<N;t++) if(U>>t&1&&re[s]>>t&1&&re[t]>>s&1) c|=1<<t; bool odd=so&c; int A=1<<s,B=0; for(int k=0;k<2*N;k++) for(int t=0;t<N;t++){ if(A>>t&1) B|=adj[t]&c; if(B>>t&1) A|=adj[t]&c; } if(A&B) odd=true; if(!odd||mode) add|=1<<s; } W|=add; return add; }
int main(int a,char**v){ mt19937 G(atoi(v[1])); double end=atof(v[2]); int mode=atoi(v[3]); auto t0=chrono::steady_clock::now(); long bo=0,cl=0,nw=0,un=0,bad=0,lat=0; while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<end){ N=3+G()%5; K=0; int pl=1+G()%3; for(int i=0;i<N;i++) if(int(G()%4)<pl){ S[K]=1<<i; T[K++]=i; if(G()%8==0){ S[K]=1<<i; T[K++]=i; } } int e=3+G()%9; bool bip=G()%2; for(int j=0;j<e&&K<14;j++){ int x=G()%N,y=G()%N; if(x==y) continue; if(bip&&(x+y)%2==0&&G()%6) continue; S[K]=1<<x; if(G()%4==0) S[K]|=1<<(G()%N); T[K++]=y; } if(K>14) K=14;
    for(int y=0;y<N;y++) memset(mem[y],-1,1<<K); bo++;
    for(int rep=0;rep<10;rep++){ int m=(1<<K)-1; if(rep) for(int i=0;i<K;i++) if(G()%4==0) m&=~(1<<i); W=L=0; clo(m); int b=W|L,d=0; while(true){ int x=lem(m,mode); if(!x) break; d|=x; clo(m); }
      for(int y=0;y<N;y++){ if(!((W|L)>>y&1)){ un++; continue; } if(b>>y&1) cl++; else if(d>>y&1) nw++; else lat++; if(win(y,m)!=(W>>y&1)) bad++; } } }
  printf("모드 %d 판 %ld | 닫힘 %ld, 정리로 승 %ld, 그 뒤 닫힘 %ld, 못 정함 %ld | 틀림 %ld\n",mode,bo,cl,nw,lat,un,bad); }

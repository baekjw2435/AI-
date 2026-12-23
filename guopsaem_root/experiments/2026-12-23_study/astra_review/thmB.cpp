// 경로 짝 정리(아스트라)와 따름, 한 번 복귀 식, 조건을 하나씩 뺀 변형을 무작위 작은 판에서 끝까지 뒤져 확인. 아스트라 코드와 무관하게 새로 작성.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> VI;
struct Wd{int s,t,s2;}; // s2: 두음으로 낼 수 있는 둘째 출발점(-1 없음)
int N; vector<Wd> E; unordered_map<long,char> M; unordered_map<long,int> R;
bool can(int i,int y){return E[i].s==y||E[i].s2==y;}
bool win(int y,int m){ long k=((long)m<<4)|y; auto it=M.find(k); if(it!=M.end()) return it->second; bool r=false; for(int i=0;i<(int)E.size()&&!r;i++) if(m>>i&1&&can(i,y)&&!win(E[i].t,m&~(1<<i))) r=true; return M[k]=r; }
int ent(int y,int m,int X,int h){ // 앞으로 X로 들어오는(고리 h 제외, X 밖에서) 최대 횟수
  long k=((long)m<<4)|y; auto it=R.find(k); if(it!=R.end()) return it->second; int b=0; for(int i=0;i<(int)E.size();i++) if(m>>i&1&&can(i,y)) b=max(b,ent(E[i].t,m&~(1<<i),X,h)+(E[i].t==X&&i!=h)); return R[k]=b; }
int main(int c,char**v){ mt19937 g(atoi(v[1])); double T=atof(v[2]); auto t0=chrono::steady_clock::now(); long games=0,hit[6]={},bad[6]={},pairs=0,pb=0,cor=0,cb=0,one=0,ob=0; map<int,long> byk; long drop[4]={},dn[4]={};
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){ N=4+g()%4; E.clear(); int X=0,h=0; E.push_back({X,X,-1}); int np=g()%4; int used=1; vector<array<int,3>> P; // 짝을 심는다
    int mode=g()%5; // 0: 조건 그대로, 1..3: 조건 하나를 깨기 쉽게, 4: 완전 무작위
    int Y0=N; for(int p=0;p<np&&Y0-1>=2;p++){ Y0--; int Z=1+g()%(max(1,Y0-1)); if(Z>=Y0) Z=1; E.push_back({X,Z,-1}); E.push_back({X,Y0,-1}); E.push_back({Y0,Z,-1}); }
    int ex=3+g()%6; for(int i=0;i<ex&&E.size()<15;i++){ int s=g()%N,t=g()%N,s2=-1; if(mode==0||mode==2){ if(s>=Y0) s=g()%Y0; if(t>=Y0&&s!=X) t=g()%Y0; if(s==X&&t==X) t=1; } if(g()%6==0){ s2=g()%N; if(s2==s||(mode==0&&(s2>=Y0||s2==X||s==X))) s2=-1; } E.push_back({s,t,s2}); }
    int n=E.size(),full=(1<<n)-1; M.clear(); R.clear(); games++;
    // 조건을 있는 그대로 검사
    auto priv=[&](int i,int x){return E[i].s==x&&E[i].s2<0;};
    int loops=0; for(int i=0;i<n;i++) if(E[i].t==X&&can(i,X)) loops++; bool hOK=loops==1&&priv(0,X); if(!hOK) continue;
    auto maxpairs=[&](int m,vector<array<int,3>>&best){ best.clear(); vector<array<int,4>> C; for(int y=1;y<N;y++){ bool ok=true; int o=-1,no=0; for(int i=0;i<n;i++) if(m>>i&1){ if(E[i].t==y&&!priv(i,X)) ok=false; if(can(i,y)){ no++; o=i; } } if(!ok||no!=1||!priv(o,y)) continue; int Z=E[o].t; if(Z==X||Z==y) continue; int xy=-1; for(int i=0;i<n;i++) if(m>>i&1&&priv(i,X)&&E[i].t==y) xy=i; if(xy<0) continue; C.push_back({y,Z,xy,o}); }
      // 어느 Z도 어느 Y와 겹치지 않는 최대 묶음(작으니 전수)
      int K=C.size(); for(int b=0;b<1<<K;b++){ set<int> Ys,Zs; for(int i=0;i<K;i++) if(b>>i&1) Ys.insert(C[i][0]),Zs.insert(C[i][1]); bool ok=true; for(int z:Zs) if(Ys.count(z)) ok=false; if(!ok) continue; int um=0; vector<array<int,3>> r; for(int i=0;i<K&&ok;i++) if(b>>i&1){ int xz=-1; for(int j=0;j<n;j++) if(m>>j&1&&!(um>>j&1)&&priv(j,X)&&E[j].t==C[i][1]&&j!=C[i][2]) { xz=j; break; } if(xz<0) ok=false; else{ um|=1<<xz; r.push_back({xz,C[i][2],C[i][3]}); } } if(ok&&r.size()>best.size()) best=r; } };
    vector<array<int,3>> B; maxpairs(full,B); int k=ent(X,full,X,0);
    if(k<=(int)B.size()){ hit[0]++; byk[k]++; if(!win(X,full)) bad[0]++; if(k>0) for(auto&p:B){ pairs++; int Z=E[p[0]].t; bool a=!win(Z,full&~(1<<p[0])),b=win(Z,full&~(1<<p[1])&~(1<<p[2])); if(a==b) pb++; } }
    if(k==1){ int e=0; for(int i=1;i<n;i++) if(E[i].t==X) e|=1<<i; one++; bool f=!win(X,full&~1)||win(X,full&~1&~e); if(f!=win(X,full)) ob++; }
    // 따름: X와 Y 밖에서 시작, 진입 ≤ 짝+1 → X로 들어가는 수를 모두 지워도 같다
    for(int y=1;y<N;y++){ bool isY=false; for(auto&p:B) if(E[p[1]].t==y) isY=true; if(isY) continue; R.clear(); if(ent(y,full,X,0)<=(int)B.size()+1){ cor++; int e=0; for(int i=0;i<n;i++) if(E[i].t==X&&i) e|=1<<i; if(win(y,full)!=win(y,full&~e)) cb++; } }
    // 재진입 횟수 조건만 뺀 것
    if(k>(int)B.size()&&B.size()>0){ dn[0]++; if(!win(X,full)) drop[0]++; }
  }
  printf("판 %ld | 정리 적용 %ld 틀림 %ld | 짝 비교 %ld 틀림 %ld | 따름 %ld 틀림 %ld | 한 번 복귀 식 %ld 틀림 %ld | 횟수 조건을 뺀 경우 %ld 가운데 패 %ld | 재진입별",games,hit[0],bad[0],pairs,pb,cor,cb,one,ob,dn[0],drop[0]); for(auto&p:byk) printf(" %d:%ld",p.first,p.second); puts(""); }

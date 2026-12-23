// 여벌 정리: X에 전용 고리 h 하나, 서로소 전용 짝 m개(X→Z, X→Y→Z; Y는 X에서만 들어오고 나가는 단어는 전부 Z행).
// 주장: X 밖의 자리에서 'X로 들어가는 단어를 모두 뺀 판'이 차례인 사람(A)의 패라면, 진짜 판에서도 A가 X를 m+2번 넘기지 않는 한 A의 패다(B는 제한 없음).
// 비교: 한도를 m+2번으로 늘리면 A가 이기는 판이 실제로 나오는가(정리가 더 늘어날 여지가 없는지).
#include <bits/stdc++.h>
using namespace std; struct Wd{int s,t,s2;}; int N; vector<Wd> E; unordered_map<long,char> M,D; int X=0;
bool can(int i,int y){return E[i].s==y||E[i].s2==y;}
bool dw(int y,int m){ long k=((long)m<<4)|y; auto it=D.find(k); if(it!=D.end()) return it->second; bool r=false; for(int i=0;i<(int)E.size()&&!r;i++) if(m>>i&1&&can(i,y)&&!(E[i].t==X&&E[i].s!=X)&&!dw(E[i].t,m&~(1<<i))) r=true; return D[k]=r; }
// p=0: A 차례, c: A가 X로 더 넘길 수 있는 횟수
bool w(int y,int m,int p,int c){ long k=((((long)m<<4)|y)<<4)|(p<<3)|c; auto it=M.find(k); if(it!=M.end()) return it->second; bool r=false; for(int i=0;i<(int)E.size()&&!r;i++) if(m>>i&1&&can(i,y)){ int c2=c; if(E[i].t==X&&y!=X&&p==0){ if(!c) continue; c2--; } if(!w(E[i].t,m&~(1<<i),1-p,c2)) r=true; } return M[k]=r; }
int main(int a,char**v){ mt19937 g(atoi(v[1])); double T=atof(v[2]); auto t0=chrono::steady_clock::now(); long app[3]={},bad[3]={},more[3]={},used[3]={};
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){ int mm=g()%3; N=4+mm+g()%3; E.clear(); E.push_back({0,0,-1}); int Y0=N-mm; for(int p=0;p<mm;p++){ int Y=N-1-p,Z=1+g()%(Y0-1); int a1=1+(g()%5==0),a2=1+(g()%5==0),a3=1+(g()%6==0); while(a1--) E.push_back({0,Z,-1}); while(a2--) E.push_back({0,Y,-1}); while(a3--) E.push_back({Y,Z,-1}); }
    while((int)E.size()<12+(int)(g()%5)){ int s=g()%Y0,t=g()%3?g()%Y0:0; if(s==0&&t==0) t=1; int s2=-1; if(s&&g()%6==0){ s2=1+g()%(Y0-1); if(s2==s) s2=-1; } E.push_back({s,t,s2}); }
    int n=E.size(),full=(1<<n)-1; M.clear(); D.clear(); for(int y=1;y<Y0;y++){ if(dw(y,full)) continue; app[mm]++; if(w(y,full,0,mm+1)) bad[mm]++; if(w(y,full,0,mm+2)) more[mm]++; } }
  for(int m=0;m<3;m++) printf("짝 %d개: 적용 %ld | A가 %d번까지 넘길 때 A 승(반례) %ld | %d번까지면 A 승 %ld\n",m,app[m],m+1,bad[m],m+2,more[m]); }

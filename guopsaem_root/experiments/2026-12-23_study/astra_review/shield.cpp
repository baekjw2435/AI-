// 방패 정리 확인: X의 전용 고리 h(하나뿐)와 전용 두 수 길 X→Y→Z(Y는 X에서만 들어오고 나가는 단어는 모두 전용이고 Z로만 간다).
// 전제: 시작 자리에서 갈 수 있는 X 자리 가운데 '방패가 없는 자리'는 모두 받은 쪽 승.
//   방패가 없는 자리 = h가 쓰였고, (X→Y가 다 쓰였거나, X→Z가 다 쓰였다).
// 결론: 갈 수 있는 모든 X 자리가 받은 쪽 승이고, X·Y 밖의 모든 자리는 'X로 들어가는 수를 지운 판'과 승패가 같다.
#include <bits/stdc++.h>
using namespace std; struct Wd{int s,t,s2;}; int N; vector<Wd> E; unordered_map<long,char> M,D; set<long> V; int DEAD;
bool can(int i,int y){return E[i].s==y||E[i].s2==y;}
bool win(int y,int m,unordered_map<long,char>&C){ long k=((long)m<<4)|y; auto it=C.find(k); if(it!=C.end()) return it->second; bool r=false; for(int i=0;i<(int)E.size()&&!r;i++) if(m>>i&1&&can(i,y)&&!win(E[i].t,m&~(1<<i),C)) r=true; return C[k]=r; }
void reach(int y,int m){ long k=((long)m<<4)|y; if(!V.insert(k).second) return; for(int i=0;i<(int)E.size();i++) if(m>>i&1&&can(i,y)) reach(E[i].t,m&~(1<<i)); }
int main(int c,char**v){ mt19937 g(atoi(v[1])); double T=atof(v[2]); int noprem=c>3; auto t0=chrono::steady_clock::now(); long games=0,app=0,bad=0,xs=0,xb=0,ot=0,obad=0,deep=0,fail=0;
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){ N=4+g()%3; int X=0,Y=N-1,Z=1+g()%(N-2); E.clear(); E.push_back({X,X,-1}); int nxz=1+g()%2,nxy=1+g()%2; for(int i=0;i<nxz;i++) E.push_back({X,Z,-1}); for(int i=0;i<nxy;i++) E.push_back({X,Y,-1}); int nyz=1+(g()%4==0); for(int i=0;i<nyz;i++) E.push_back({Y,Z,-1}); int fixedn=E.size();
    int ex=4+g()%6; for(int i=0;i<ex&&(int)E.size()<14;i++){ int s=g()%(N-1),t=g()%3?g()%(N-1):0; if(s==X&&t==X) t=1; int s2=-1; if(s!=X&&g()%6==0){ s2=1+g()%(N-2); if(s2==s) s2=-1; } E.push_back({s,t,s2}); }
    int n=E.size(),full=(1<<n)-1; M.clear(); D.clear(); V.clear(); games++; int st=1+g()%(N-2); reach(st,full); int XZ=0,XY=0,ENT=0; for(int i=0;i<n;i++){ if(E[i].s==X&&E[i].s2<0&&E[i].t==Z) XZ|=1<<i; if(E[i].s==X&&E[i].t==Y) XY|=1<<i; if(E[i].t==X&&i) ENT|=1<<i; }
    bool prem=true; int nx=0; for(long k:V) if((k&15)==X){ int m=k>>4; nx++; bool sh=(m&1)||((m&XY)&&(m&XZ)); if(!sh&&!win(X,m,M)) prem=false; } if(!nx) continue; if(!prem){ fail++; if(!noprem) continue; }
    app++; bool b=false; for(long k:V){ int y=k&15,m=k>>4; if(y==X){ xs++; if(!win(X,m,M)) xb++,b=true; } else if(y!=Y){ ot++; if(win(y,m,M)!=win(y,m&~ENT,D)) obad++,b=true; } } bad+=b; }
  printf("%s 판 %ld | 적용 %ld 어긋난 판 %ld | X 자리 %ld 중 패 %ld | 바깥 자리 %ld 중 다름 %ld | 전제가 거짓인 판 %ld\n",noprem?"[전제 무시]":"[전제 지킴]",games,app,bad,xs,xb,ot,obad,fail); }

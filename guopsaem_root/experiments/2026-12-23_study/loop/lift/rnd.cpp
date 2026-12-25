// local() (전파 + 겹말 규칙)과 이름표 정리를 작은 임의 게임에서 전수 계산과 견준다
#define main main_unused
#include "repair.cpp"
#undef main
#include <random>
int brute(int s,VI&c,map<pair<int,VI>,int>&mm){ auto k=make_pair(s,c); auto it=mm.find(k); if(it!=mm.end())return it->second; int r=0; for(int g:out[s]) if(c[g]){c[g]--; if(!brute(en[g],c,mm)) r=1; c[g]++; if(r)break;} return mm[k]=r; }
int main(){ mt19937 R(7); long tested=0,concl=0,wrong=0,states=0; for(int T=0;T<200000;T++){ m=3+R()%5; n=3+R()%8; sz.assign(n,0);en=sz;out.assign(m,{});in_=out;src.assign(n,{}); VI cv(m); for(int i=0;i<m;i++) cv[i]=R()%4==0?R()%m:i;
  for(int g=0;g<n;g++){ int f=R()%m; en[g]=R()%3==0?f:R()%m; sz[g]=1+(R()%5==0); for(int s=0;s<m;s++) if(s==f||cv[s]==f){src[g].push_back(s);out[s].push_back(g);} in_[en[g]].push_back(g);} 
  Iv lo(n),hi(n); for(int g=0;g<n;g++){ hi[g]=R()%8==0?0:sz[g]; lo[g]=R()%4==0?0:hi[g]; }
  int s0=R()%m; vector<char> al,S; for(int a=0;a<2;a++){ tested++; if(!local(s0,a,lo,hi,[](int){return false;},al,S)) continue; concl++; map<pair<int,VI>,int> mm; VI c(n); function<void(int)> rec=[&](int g){ if(g==n){ states++; if(brute(s0,c,mm)!=a) wrong++; return;} for(int x=lo[g];x<=hi[g];x++){c[g]=x;rec(g+1);} }; rec(0); } }
 printf("시험 %ld 결론 %ld 견준 상태 %ld 틀림 %ld\n",tested,concl,states,wrong); }

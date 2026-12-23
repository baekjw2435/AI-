// real dictionary, real groups (with real one-way conv sharing): cut out random small sub-boards and compare the reducer with exact search
// usage: fuzz_real dict syl grp N seed
#include "ax.hpp"
#include <fstream>
#include <random>
using namespace ax;
int main(int c,char**v){ Checker K; std::ifstream a(v[1]),b(v[2]),d(v[3]); K.loadBoard(a,b,d); Board&B=K.B; int N=atoi(v[4]); std::mt19937 R(atoi(v[5])); auto rnd=[&](int n){return (int)(R()%n);};
  std::vector<int> shared; for(int g=0;g<B.G;g++) if(B.src[g].size()>1) shared.push_back(g); printf("groups playable from more than one listed syllable: %zu\n",shared.size());
  std::vector<int> cvs; for(int g:shared) for(int s:B.src[g]) if(!B.out[s].empty()) cvs.push_back(s);
  std::vector<u8> lo(B.G,0),hi(B.G,0); i64 fired=0,win=0,lose=0,states=0,wrong=0,withShared=0,open=0,cov[5]={};
  for(int it=0;it<N;it++){ int y=rnd(3)?cvs[rnd(cvs.size())]:rnd(B.S); if(B.out[y].empty()) continue; std::vector<int> R0{y},G; int want=3+rnd(7);
    for(int t=0;t<40&&(int)G.size()<want;t++){ int x=R0[rnd(R0.size())]; if(B.out[x].empty()) continue; int g=-1; if(rnd(5)<4){ std::vector<int> cd; for(int h:B.out[x]) if(std::count(R0.begin(),R0.end(),B.end[h])&&!std::count(G.begin(),G.end(),h)) cd.push_back(h); if(!cd.empty()) g=cd[rnd(cd.size())]; } if(g<0) g=B.out[x][rnd(B.out[x].size())]; if(std::count(G.begin(),G.end(),g)) continue; G.push_back(g); if(!std::count(R0.begin(),R0.end(),B.end[g])) R0.push_back(B.end[g]); }
    int n=G.size(); std::vector<int> mul(n+1,1),mx(n); bool sh=false; int prod=1; for(int i=0;i<n;i++){ int s=std::min(B.size[G[i]],3); int l=rnd(s+1),h=rnd(s+1); if(l>h)std::swap(l,h); int st=rnd(3); if(st==0) l=h; if(st==1){h=std::max(h,1);l=std::max(l,1);} mx[i]=h; mul[i+1]=mul[i]*(h+1); if(mul[i+1]>60000){n=i;G.resize(n);mul.resize(n+1);break;} lo[G[i]]=l;hi[G[i]]=h; if(h&&B.src[G[i]].size()>1) sh=true; prod*=h+1; }
    std::unordered_map<i64,char> memo; std::function<int(int,int)> val=[&](int s,int cd)->int{ i64 k=(i64)cd*B.S+s; auto z=memo.find(k); if(z!=memo.end()) return z->second; int r=0; for(int i=0;i<n&&!r;i++) if(cd/mul[i]%(mx[i]+1)&&std::count(B.src[G[i]].begin(),B.src[G[i]].end(),s)&&!val(B.end[G[i]],cd-mul[i])) r=1; memo[k]=r; return r; };
    i64 f0=0,f1=0; i64 b0[5]; for(int i=0;i<5;i++){f0+=K.rd->fired[i];b0[i]=K.rd->fired[i];} Verdict V=K.rd->run(y,lo.data(),hi.data(),F_ALL); for(int i=0;i<5;i++){f1+=K.rd->fired[i]; cov[i]+=K.rd->fired[i]>b0[i];}
    if(f1>f0||V!=OPEN){ fired++; if(sh)withShared++; if(V==WIN)win++; else if(V==LOSE)lose++; else open++; std::function<void(int,int)> rec=[&](int i,int cd){ if(i==n){ states++; int t=val(y,cd); if(V!=OPEN){ if(t!=(V==WIN)) wrong++; } else { int r=0; for(int j=0;j<n;j++) if(!K.rd->dead[G[j]]&&cd/mul[j]%(mx[j]+1)&&std::count(B.src[G[j]].begin(),B.src[G[j]].end(),y)&&!val(B.end[G[j]],cd-mul[j])) r=1; if(r!=t) wrong++; } return; } for(int k=lo[G[i]];k<=hi[G[i]];k++) rec(i+1,cd+k*mul[i]); }; rec(0,0); }
    for(int g:G) lo[g]=hi[g]=0; }
  printf("sub-boards %d, rule results %lld (W %lld, L %lld, reduced-but-open %lld), with a shared word present %lld, states compared %lld, WRONG %lld\nboards on which each rule fired: closure %lld, odd at y %lld, odd door %lld, even at y %lld, even door %lld\n",N,(long long)fired,(long long)win,(long long)lose,(long long)open,(long long)withShared,(long long)states,(long long)wrong,(long long)cov[0],(long long)cov[1],(long long)cov[2],(long long)cov[3],(long long)cov[4]); }

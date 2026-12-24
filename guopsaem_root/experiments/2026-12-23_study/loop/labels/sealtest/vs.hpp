#pragma once
#include <bits/stdc++.h>
namespace vh { using namespace std; typedef vector<int> VI; inline void die(const string&s){ throw runtime_error("vh die "+s); }
struct Box{ int y,res; vector<array<int,3>> c; vector<pair<int,int>> k; };
struct Ctx{ int E,N,hole; bool seal=false; vector<char> virt; vector<VI> src,out,in; VI to,cap; unordered_map<int,Box> B; map<string,long> st; };
inline bool check(Ctx&C){
  int hole=C.hole; set<int> forb; if(hole>=0)  forb.insert(hole); bool NODOOR=false; map<string,long>&st=C.st; vector<int> failed;
  int E=C.E,N=C.N; auto&src=C.src; auto&to=C.to; auto&cap=C.cap; auto&out=C.out; auto&in=C.in; auto&B=C.B;
  auto canplay=[&](int g,int s){ return find(src[g].begin(),src[g].end(),s)!=src[g].end(); };
  auto bounds=[&](const Box&x,VI&lo,VI&hi){ lo.assign(E,0); hi=cap; for(auto&c:x.c){ lo[c[0]]=max(lo[c[0]],c[1]); if(c[2]>=0) hi[c[0]]=min(hi[c[0]],c[2]); } for(int g=0;g<E;g++) if(lo[g]>hi[g]) die("empty box"); };
  VI lo,hi,cl,ch; 
  bool SEAL=C.seal; auto&virt=C.virt;
  auto sealed=[&](int z,int dg){ for(int g:in[z]){ if(virt[g]) return false; if(src[g].size()==1&&src[g][0]==z) continue; if(canplay(g,z)) return false; if(g==dg){ if(hi[g]!=1) return false; continue; } if(hi[g]>0) return false; } return true; };
  for(auto&bp:B){ if(bp.first) continue; const Box&x=bp.second; bounds(x,lo,hi);
    unordered_multimap<int,int> kid(x.k.begin(),x.k.end());
    // after one word of g is used from ANY state in the box with cnt[g]>=1, is the child in box b with the opposite result?
    auto goes=[&](int g){ auto r=kid.equal_range(g); for(auto it=r.first;it!=r.second;++it){ auto q=B.find(it->second); if(q==B.end()) die("missing child"); const Box&b=q->second; if(b.y!=to[g]||b.res!=1-x.res) continue; bool ok=true; for(auto&c:b.c){ int l=lo[c[0]],h=hi[c[0]]; if(c[0]==g){ l=max(l,1)-1; h=h-1; } int bl=max(0,c[1]),bh=c[2]<0?cap[c[0]]:c[2]; if(l<bl||h>bh){ ok=false; break; } } if(ok) return true; } return false; };
    if(x.res==1){ bool ok=false; for(auto&k:x.k) if(canplay(k.first,x.y)&&lo[k.first]>=1&&goes(k.first)){ ok=true; break; } if(ok){ st["move"]++; continue; } }
    // reduced game: alive groups. state per syllable: T (no alive exit => receiver lost), V (sure exit into a T syllable => receiver wins)
    vector<char> alive(E); for(int g=0;g<E;g++) alive[g]=hi[g]>0; vector<char> S(N,0); string how="closure";
    auto settle=[&](){ for(bool c=true;c;){ c=false; for(int s=0;s<N;s++) if(!S[s]&&!forb.count(s)){ bool any=false,win=false; for(int g:out[s]) if(alive[g]){ any=true; if(lo[g]>=1&&S[to[g]]=='T') win=true; } if(!any){ S[s]='T'; c=true; } else if(win){ S[s]='V'; c=true; for(int g:in[s]) alive[g]=0; } } } };
    bool ok=false;
    auto lossdone=[&](){ for(int g:out[x.y]) if(alive[g]&&!goes(g)) return false; return true; };
    if(x.res==0){ bool q=true; for(int g:out[x.y]) if(hi[g]&&!goes(g)){ q=false; break; } if(q){ st["move"]++; continue; } }
    settle();
    while(true){ if(S[x.y]){ ok=(S[x.y]=='V')==(x.res==1); break; } if(x.res==0&&lossdone()){ ok=true; break; }
      if(NODOOR) break; // reachable set in the reduced game
      vector<char> R(N,0); VI q{x.y}; R[x.y]=1; for(size_t i=0;i<q.size();i++) for(int g:out[q[i]]) if(alive[g]&&!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); }
      bool ch=false;
      // 끝 고리: z에서 나갈 수 있는 단어가 모두 z로 돌아오고 R 안에서 z에서만 낼 수 있으며 수가 정확하면, z를 받은 쪽의 승패는 홀짝이다(들어오는 길의 수와 무관)
      for(int z:q){ if(S[z]||forb.count(z)) continue; int n=0; bool good=true; for(int g:out[z]) if(alive[g]){ if(to[g]!=z||lo[g]!=hi[g]) good=false; for(int s:src[g]) if(s!=z&&R[s]) good=false; if(!good) break; n+=hi[g]; } if(!good||!n) continue; S[z]=n&1?'V':'T'; if(n&1) for(int g:in[z]) alive[g]=0; how="term"; settle(); ch=true; break; }
      if(ch) continue;
      bool HR=hole>=0&&R[hole]; if(HR&&!SEAL) break;
      for(int z:q){ if(S[z]||forb.count(z)) continue; int nl=0,nlo=0,doors=0,dg=-1; VI lgs; for(int g:in[z]) if(alive[g]){ bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; if(oth){ doors+=hi[g]; dg=g; } else if(self){ nl+=hi[g]; nlo+=lo[g]; lgs.push_back(g); } }
        if(!nl||nlo!=nl) continue; // 고리 수가 정확히 정해진 때만
        if(HR&&!sealed(z,z==x.y?-1:doors==1?dg:-1)) continue;
        if(nl%2==0){ if(z==x.y?doors==0:doors==1){ for(int g:lgs) alive[g]=0; how="even"; settle(); ch=true; break; } continue; } // 짝수: 없는 셈
        if(nl>1&&(z==x.y?!doors:doors==1)) st["(odd>1)"]++;
        if(z==x.y){ if(!doors){ S[z]='V'; how="loop"; ch=true; break; } } else if(doors==1){ alive[dg]=0; how="door"; settle(); ch=true; break; } }
      if(!ch) break; }
    if(!ok){ failed.push_back(bp.first);   } else st[how]++; }
  return failed.empty(); }
inline bool neg_ghost(Ctx&C){
  int hole=C.hole; set<int> forb; if(hole>=0)  forb.insert(hole); bool NODOOR=false; map<string,long>&st=C.st; vector<int> failed;
  int E=C.E,N=C.N; auto&src=C.src; auto&to=C.to; auto&cap=C.cap; auto&out=C.out; auto&in=C.in; auto&B=C.B;
  auto canplay=[&](int g,int s){ return find(src[g].begin(),src[g].end(),s)!=src[g].end(); };
  auto bounds=[&](const Box&x,VI&lo,VI&hi){ lo.assign(E,0); hi=cap; for(auto&c:x.c){ lo[c[0]]=max(lo[c[0]],c[1]); if(c[2]>=0) hi[c[0]]=min(hi[c[0]],c[2]); } for(int g=0;g<E;g++) if(lo[g]>hi[g]) die("empty box"); };
  VI lo,hi,cl,ch; 
  bool SEAL=C.seal; auto&virt=C.virt;
  auto sealed=[&](int z,int dg){ for(int g:in[z]){  if(src[g].size()==1&&src[g][0]==z) continue; if(canplay(g,z)) return false; if(g==dg){ if(hi[g]!=1) return false; continue; } if(hi[g]>0) return false; } return true; };
  for(auto&bp:B){ if(bp.first) continue; const Box&x=bp.second; bounds(x,lo,hi);
    unordered_multimap<int,int> kid(x.k.begin(),x.k.end());
    // after one word of g is used from ANY state in the box with cnt[g]>=1, is the child in box b with the opposite result?
    auto goes=[&](int g){ auto r=kid.equal_range(g); for(auto it=r.first;it!=r.second;++it){ auto q=B.find(it->second); if(q==B.end()) die("missing child"); const Box&b=q->second; if(b.y!=to[g]||b.res!=1-x.res) continue; bool ok=true; for(auto&c:b.c){ int l=lo[c[0]],h=hi[c[0]]; if(c[0]==g){ l=max(l,1)-1; h=h-1; } int bl=max(0,c[1]),bh=c[2]<0?cap[c[0]]:c[2]; if(l<bl||h>bh){ ok=false; break; } } if(ok) return true; } return false; };
    if(x.res==1){ bool ok=false; for(auto&k:x.k) if(canplay(k.first,x.y)&&lo[k.first]>=1&&goes(k.first)){ ok=true; break; } if(ok){ st["move"]++; continue; } }
    // reduced game: alive groups. state per syllable: T (no alive exit => receiver lost), V (sure exit into a T syllable => receiver wins)
    vector<char> alive(E); for(int g=0;g<E;g++) alive[g]=hi[g]>0; vector<char> S(N,0); string how="closure";
    auto settle=[&](){ for(bool c=true;c;){ c=false; for(int s=0;s<N;s++) if(!S[s]&&!forb.count(s)){ bool any=false,win=false; for(int g:out[s]) if(alive[g]){ any=true; if(lo[g]>=1&&S[to[g]]=='T') win=true; } if(!any){ S[s]='T'; c=true; } else if(win){ S[s]='V'; c=true; for(int g:in[s]) alive[g]=0; } } } };
    bool ok=false;
    auto lossdone=[&](){ for(int g:out[x.y]) if(alive[g]&&!goes(g)) return false; return true; };
    if(x.res==0){ bool q=true; for(int g:out[x.y]) if(hi[g]&&!goes(g)){ q=false; break; } if(q){ st["move"]++; continue; } }
    settle();
    while(true){ if(S[x.y]){ ok=(S[x.y]=='V')==(x.res==1); break; } if(x.res==0&&lossdone()){ ok=true; break; }
      if(NODOOR) break; // reachable set in the reduced game
      vector<char> R(N,0); VI q{x.y}; R[x.y]=1; for(size_t i=0;i<q.size();i++) for(int g:out[q[i]]) if(alive[g]&&!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); }
      bool ch=false;
      // 끝 고리: z에서 나갈 수 있는 단어가 모두 z로 돌아오고 R 안에서 z에서만 낼 수 있으며 수가 정확하면, z를 받은 쪽의 승패는 홀짝이다(들어오는 길의 수와 무관)
      for(int z:q){ if(S[z]||forb.count(z)) continue; int n=0; bool good=true; for(int g:out[z]) if(alive[g]){ if(to[g]!=z||lo[g]!=hi[g]) good=false; for(int s:src[g]) if(s!=z&&R[s]) good=false; if(!good) break; n+=hi[g]; } if(!good||!n) continue; S[z]=n&1?'V':'T'; if(n&1) for(int g:in[z]) alive[g]=0; how="term"; settle(); ch=true; break; }
      if(ch) continue;
      bool HR=hole>=0&&R[hole]; if(HR&&!SEAL) break;
      for(int z:q){ if(S[z]||forb.count(z)) continue; int nl=0,nlo=0,doors=0,dg=-1; VI lgs; for(int g:in[z]) if(alive[g]){ bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; if(oth){ doors+=hi[g]; dg=g; } else if(self){ nl+=hi[g]; nlo+=lo[g]; lgs.push_back(g); } }
        if(!nl||nlo!=nl) continue; // 고리 수가 정확히 정해진 때만
        if(HR&&!sealed(z,z==x.y?-1:doors==1?dg:-1)) continue;
        if(nl%2==0){ if(z==x.y?doors==0:doors==1){ for(int g:lgs) alive[g]=0; how="even"; settle(); ch=true; break; } continue; } // 짝수: 없는 셈
        if(nl>1&&(z==x.y?!doors:doors==1)) st["(odd>1)"]++;
        if(z==x.y){ if(!doors){ S[z]='V'; how="loop"; ch=true; break; } } else if(doors==1){ alive[dg]=0; how="door"; settle(); ch=true; break; } }
      if(!ch) break; }
    if(!ok){ failed.push_back(bp.first);   } else st[how]++; }
  return failed.empty(); }
inline bool neg_in(Ctx&C){
  int hole=C.hole; set<int> forb; if(hole>=0)  forb.insert(hole); bool NODOOR=false; map<string,long>&st=C.st; vector<int> failed;
  int E=C.E,N=C.N; auto&src=C.src; auto&to=C.to; auto&cap=C.cap; auto&out=C.out; auto&in=C.in; auto&B=C.B;
  auto canplay=[&](int g,int s){ return find(src[g].begin(),src[g].end(),s)!=src[g].end(); };
  auto bounds=[&](const Box&x,VI&lo,VI&hi){ lo.assign(E,0); hi=cap; for(auto&c:x.c){ lo[c[0]]=max(lo[c[0]],c[1]); if(c[2]>=0) hi[c[0]]=min(hi[c[0]],c[2]); } for(int g=0;g<E;g++) if(lo[g]>hi[g]) die("empty box"); };
  VI lo,hi,cl,ch; 
  bool SEAL=C.seal; auto&virt=C.virt;
  auto sealed=[&](int z,int dg){ for(int g:in[z]){ if(virt[g]) return false; if(src[g].size()==1&&src[g][0]==z) continue; if(canplay(g,z)) return false; if(g==dg){ if(hi[g]!=1) return false; continue; }  } return true; };
  for(auto&bp:B){ if(bp.first) continue; const Box&x=bp.second; bounds(x,lo,hi);
    unordered_multimap<int,int> kid(x.k.begin(),x.k.end());
    // after one word of g is used from ANY state in the box with cnt[g]>=1, is the child in box b with the opposite result?
    auto goes=[&](int g){ auto r=kid.equal_range(g); for(auto it=r.first;it!=r.second;++it){ auto q=B.find(it->second); if(q==B.end()) die("missing child"); const Box&b=q->second; if(b.y!=to[g]||b.res!=1-x.res) continue; bool ok=true; for(auto&c:b.c){ int l=lo[c[0]],h=hi[c[0]]; if(c[0]==g){ l=max(l,1)-1; h=h-1; } int bl=max(0,c[1]),bh=c[2]<0?cap[c[0]]:c[2]; if(l<bl||h>bh){ ok=false; break; } } if(ok) return true; } return false; };
    if(x.res==1){ bool ok=false; for(auto&k:x.k) if(canplay(k.first,x.y)&&lo[k.first]>=1&&goes(k.first)){ ok=true; break; } if(ok){ st["move"]++; continue; } }
    // reduced game: alive groups. state per syllable: T (no alive exit => receiver lost), V (sure exit into a T syllable => receiver wins)
    vector<char> alive(E); for(int g=0;g<E;g++) alive[g]=hi[g]>0; vector<char> S(N,0); string how="closure";
    auto settle=[&](){ for(bool c=true;c;){ c=false; for(int s=0;s<N;s++) if(!S[s]&&!forb.count(s)){ bool any=false,win=false; for(int g:out[s]) if(alive[g]){ any=true; if(lo[g]>=1&&S[to[g]]=='T') win=true; } if(!any){ S[s]='T'; c=true; } else if(win){ S[s]='V'; c=true; for(int g:in[s]) alive[g]=0; } } } };
    bool ok=false;
    auto lossdone=[&](){ for(int g:out[x.y]) if(alive[g]&&!goes(g)) return false; return true; };
    if(x.res==0){ bool q=true; for(int g:out[x.y]) if(hi[g]&&!goes(g)){ q=false; break; } if(q){ st["move"]++; continue; } }
    settle();
    while(true){ if(S[x.y]){ ok=(S[x.y]=='V')==(x.res==1); break; } if(x.res==0&&lossdone()){ ok=true; break; }
      if(NODOOR) break; // reachable set in the reduced game
      vector<char> R(N,0); VI q{x.y}; R[x.y]=1; for(size_t i=0;i<q.size();i++) for(int g:out[q[i]]) if(alive[g]&&!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); }
      bool ch=false;
      // 끝 고리: z에서 나갈 수 있는 단어가 모두 z로 돌아오고 R 안에서 z에서만 낼 수 있으며 수가 정확하면, z를 받은 쪽의 승패는 홀짝이다(들어오는 길의 수와 무관)
      for(int z:q){ if(S[z]||forb.count(z)) continue; int n=0; bool good=true; for(int g:out[z]) if(alive[g]){ if(to[g]!=z||lo[g]!=hi[g]) good=false; for(int s:src[g]) if(s!=z&&R[s]) good=false; if(!good) break; n+=hi[g]; } if(!good||!n) continue; S[z]=n&1?'V':'T'; if(n&1) for(int g:in[z]) alive[g]=0; how="term"; settle(); ch=true; break; }
      if(ch) continue;
      bool HR=hole>=0&&R[hole]; if(HR&&!SEAL) break;
      for(int z:q){ if(S[z]||forb.count(z)) continue; int nl=0,nlo=0,doors=0,dg=-1; VI lgs; for(int g:in[z]) if(alive[g]){ bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; if(oth){ doors+=hi[g]; dg=g; } else if(self){ nl+=hi[g]; nlo+=lo[g]; lgs.push_back(g); } }
        if(!nl||nlo!=nl) continue; // 고리 수가 정확히 정해진 때만
        if(HR&&!sealed(z,z==x.y?-1:doors==1?dg:-1)) continue;
        if(nl%2==0){ if(z==x.y?doors==0:doors==1){ for(int g:lgs) alive[g]=0; how="even"; settle(); ch=true; break; } continue; } // 짝수: 없는 셈
        if(nl>1&&(z==x.y?!doors:doors==1)) st["(odd>1)"]++;
        if(z==x.y){ if(!doors){ S[z]='V'; how="loop"; ch=true; break; } } else if(doors==1){ alive[dg]=0; how="door"; settle(); ch=true; break; } }
      if(!ch) break; }
    if(!ok){ failed.push_back(bp.first);   } else st[how]++; }
  return failed.empty(); }
inline bool neg_door(Ctx&C){
  int hole=C.hole; set<int> forb; if(hole>=0)  forb.insert(hole); bool NODOOR=false; map<string,long>&st=C.st; vector<int> failed;
  int E=C.E,N=C.N; auto&src=C.src; auto&to=C.to; auto&cap=C.cap; auto&out=C.out; auto&in=C.in; auto&B=C.B;
  auto canplay=[&](int g,int s){ return find(src[g].begin(),src[g].end(),s)!=src[g].end(); };
  auto bounds=[&](const Box&x,VI&lo,VI&hi){ lo.assign(E,0); hi=cap; for(auto&c:x.c){ lo[c[0]]=max(lo[c[0]],c[1]); if(c[2]>=0) hi[c[0]]=min(hi[c[0]],c[2]); } for(int g=0;g<E;g++) if(lo[g]>hi[g]) die("empty box"); };
  VI lo,hi,cl,ch; 
  bool SEAL=C.seal; auto&virt=C.virt;
  auto sealed=[&](int z,int dg){ for(int g:in[z]){ if(virt[g]) return false; if(src[g].size()==1&&src[g][0]==z) continue; if(canplay(g,z)) return false; if(g==dg){ continue; } if(hi[g]>0) return false; } return true; };
  for(auto&bp:B){ if(bp.first) continue; const Box&x=bp.second; bounds(x,lo,hi);
    unordered_multimap<int,int> kid(x.k.begin(),x.k.end());
    // after one word of g is used from ANY state in the box with cnt[g]>=1, is the child in box b with the opposite result?
    auto goes=[&](int g){ auto r=kid.equal_range(g); for(auto it=r.first;it!=r.second;++it){ auto q=B.find(it->second); if(q==B.end()) die("missing child"); const Box&b=q->second; if(b.y!=to[g]||b.res!=1-x.res) continue; bool ok=true; for(auto&c:b.c){ int l=lo[c[0]],h=hi[c[0]]; if(c[0]==g){ l=max(l,1)-1; h=h-1; } int bl=max(0,c[1]),bh=c[2]<0?cap[c[0]]:c[2]; if(l<bl||h>bh){ ok=false; break; } } if(ok) return true; } return false; };
    if(x.res==1){ bool ok=false; for(auto&k:x.k) if(canplay(k.first,x.y)&&lo[k.first]>=1&&goes(k.first)){ ok=true; break; } if(ok){ st["move"]++; continue; } }
    // reduced game: alive groups. state per syllable: T (no alive exit => receiver lost), V (sure exit into a T syllable => receiver wins)
    vector<char> alive(E); for(int g=0;g<E;g++) alive[g]=hi[g]>0; vector<char> S(N,0); string how="closure";
    auto settle=[&](){ for(bool c=true;c;){ c=false; for(int s=0;s<N;s++) if(!S[s]&&!forb.count(s)){ bool any=false,win=false; for(int g:out[s]) if(alive[g]){ any=true; if(lo[g]>=1&&S[to[g]]=='T') win=true; } if(!any){ S[s]='T'; c=true; } else if(win){ S[s]='V'; c=true; for(int g:in[s]) alive[g]=0; } } } };
    bool ok=false;
    auto lossdone=[&](){ for(int g:out[x.y]) if(alive[g]&&!goes(g)) return false; return true; };
    if(x.res==0){ bool q=true; for(int g:out[x.y]) if(hi[g]&&!goes(g)){ q=false; break; } if(q){ st["move"]++; continue; } }
    settle();
    while(true){ if(S[x.y]){ ok=(S[x.y]=='V')==(x.res==1); break; } if(x.res==0&&lossdone()){ ok=true; break; }
      if(NODOOR) break; // reachable set in the reduced game
      vector<char> R(N,0); VI q{x.y}; R[x.y]=1; for(size_t i=0;i<q.size();i++) for(int g:out[q[i]]) if(alive[g]&&!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); }
      bool ch=false;
      // 끝 고리: z에서 나갈 수 있는 단어가 모두 z로 돌아오고 R 안에서 z에서만 낼 수 있으며 수가 정확하면, z를 받은 쪽의 승패는 홀짝이다(들어오는 길의 수와 무관)
      for(int z:q){ if(S[z]||forb.count(z)) continue; int n=0; bool good=true; for(int g:out[z]) if(alive[g]){ if(to[g]!=z||lo[g]!=hi[g]) good=false; for(int s:src[g]) if(s!=z&&R[s]) good=false; if(!good) break; n+=hi[g]; } if(!good||!n) continue; S[z]=n&1?'V':'T'; if(n&1) for(int g:in[z]) alive[g]=0; how="term"; settle(); ch=true; break; }
      if(ch) continue;
      bool HR=hole>=0&&R[hole]; if(HR&&!SEAL) break;
      for(int z:q){ if(S[z]||forb.count(z)) continue; int nl=0,nlo=0,doors=0,dg=-1; VI lgs; for(int g:in[z]) if(alive[g]){ bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; if(oth){ doors+=hi[g]; dg=g; } else if(self){ nl+=hi[g]; nlo+=lo[g]; lgs.push_back(g); } }
        if(!nl||nlo!=nl) continue; // 고리 수가 정확히 정해진 때만
        if(HR&&!sealed(z,z==x.y?-1:doors==1?dg:-1)) continue;
        if(nl%2==0){ if(z==x.y?doors==0:doors==1){ for(int g:lgs) alive[g]=0; how="even"; settle(); ch=true; break; } continue; } // 짝수: 없는 셈
        if(nl>1&&(z==x.y?!doors:doors==1)) st["(odd>1)"]++;
        if(z==x.y){ if(!doors){ S[z]='V'; how="loop"; ch=true; break; } } else if(doors==1){ alive[dg]=0; how="door"; settle(); ch=true; break; } }
      if(!ch) break; }
    if(!ok){ failed.push_back(bp.first);   } else st[how]++; }
  return failed.empty(); }
inline bool neg_all(Ctx&C){
  int hole=C.hole; set<int> forb; if(hole>=0)  forb.insert(hole); bool NODOOR=false; map<string,long>&st=C.st; vector<int> failed;
  int E=C.E,N=C.N; auto&src=C.src; auto&to=C.to; auto&cap=C.cap; auto&out=C.out; auto&in=C.in; auto&B=C.B;
  auto canplay=[&](int g,int s){ return find(src[g].begin(),src[g].end(),s)!=src[g].end(); };
  auto bounds=[&](const Box&x,VI&lo,VI&hi){ lo.assign(E,0); hi=cap; for(auto&c:x.c){ lo[c[0]]=max(lo[c[0]],c[1]); if(c[2]>=0) hi[c[0]]=min(hi[c[0]],c[2]); } for(int g=0;g<E;g++) if(lo[g]>hi[g]) die("empty box"); };
  VI lo,hi,cl,ch; 
  bool SEAL=C.seal; auto&virt=C.virt;
  auto sealed=[&](int z,int dg){ return true; };
  for(auto&bp:B){ if(bp.first) continue; const Box&x=bp.second; bounds(x,lo,hi);
    unordered_multimap<int,int> kid(x.k.begin(),x.k.end());
    // after one word of g is used from ANY state in the box with cnt[g]>=1, is the child in box b with the opposite result?
    auto goes=[&](int g){ auto r=kid.equal_range(g); for(auto it=r.first;it!=r.second;++it){ auto q=B.find(it->second); if(q==B.end()) die("missing child"); const Box&b=q->second; if(b.y!=to[g]||b.res!=1-x.res) continue; bool ok=true; for(auto&c:b.c){ int l=lo[c[0]],h=hi[c[0]]; if(c[0]==g){ l=max(l,1)-1; h=h-1; } int bl=max(0,c[1]),bh=c[2]<0?cap[c[0]]:c[2]; if(l<bl||h>bh){ ok=false; break; } } if(ok) return true; } return false; };
    if(x.res==1){ bool ok=false; for(auto&k:x.k) if(canplay(k.first,x.y)&&lo[k.first]>=1&&goes(k.first)){ ok=true; break; } if(ok){ st["move"]++; continue; } }
    // reduced game: alive groups. state per syllable: T (no alive exit => receiver lost), V (sure exit into a T syllable => receiver wins)
    vector<char> alive(E); for(int g=0;g<E;g++) alive[g]=hi[g]>0; vector<char> S(N,0); string how="closure";
    auto settle=[&](){ for(bool c=true;c;){ c=false; for(int s=0;s<N;s++) if(!S[s]&&!forb.count(s)){ bool any=false,win=false; for(int g:out[s]) if(alive[g]){ any=true; if(lo[g]>=1&&S[to[g]]=='T') win=true; } if(!any){ S[s]='T'; c=true; } else if(win){ S[s]='V'; c=true; for(int g:in[s]) alive[g]=0; } } } };
    bool ok=false;
    auto lossdone=[&](){ for(int g:out[x.y]) if(alive[g]&&!goes(g)) return false; return true; };
    if(x.res==0){ bool q=true; for(int g:out[x.y]) if(hi[g]&&!goes(g)){ q=false; break; } if(q){ st["move"]++; continue; } }
    settle();
    while(true){ if(S[x.y]){ ok=(S[x.y]=='V')==(x.res==1); break; } if(x.res==0&&lossdone()){ ok=true; break; }
      if(NODOOR) break; // reachable set in the reduced game
      vector<char> R(N,0); VI q{x.y}; R[x.y]=1; for(size_t i=0;i<q.size();i++) for(int g:out[q[i]]) if(alive[g]&&!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); }
      bool ch=false;
      // 끝 고리: z에서 나갈 수 있는 단어가 모두 z로 돌아오고 R 안에서 z에서만 낼 수 있으며 수가 정확하면, z를 받은 쪽의 승패는 홀짝이다(들어오는 길의 수와 무관)
      for(int z:q){ if(S[z]||forb.count(z)) continue; int n=0; bool good=true; for(int g:out[z]) if(alive[g]){ if(to[g]!=z||lo[g]!=hi[g]) good=false; for(int s:src[g]) if(s!=z&&R[s]) good=false; if(!good) break; n+=hi[g]; } if(!good||!n) continue; S[z]=n&1?'V':'T'; if(n&1) for(int g:in[z]) alive[g]=0; how="term"; settle(); ch=true; break; }
      if(ch) continue;
      bool HR=hole>=0&&R[hole]; if(HR&&!SEAL) break;
      for(int z:q){ if(S[z]||forb.count(z)) continue; int nl=0,nlo=0,doors=0,dg=-1; VI lgs; for(int g:in[z]) if(alive[g]){ bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; if(oth){ doors+=hi[g]; dg=g; } else if(self){ nl+=hi[g]; nlo+=lo[g]; lgs.push_back(g); } }
        if(!nl||nlo!=nl) continue; // 고리 수가 정확히 정해진 때만
        if(HR&&!sealed(z,z==x.y?-1:doors==1?dg:-1)) continue;
        if(nl%2==0){ if(z==x.y?doors==0:doors==1){ for(int g:lgs) alive[g]=0; how="even"; settle(); ch=true; break; } continue; } // 짝수: 없는 셈
        if(nl>1&&(z==x.y?!doors:doors==1)) st["(odd>1)"]++;
        if(z==x.y){ if(!doors){ S[z]='V'; how="loop"; ch=true; break; } } else if(doors==1){ alive[dg]=0; how="door"; settle(); ch=true; break; } }
      if(!ch) break; }
    if(!ok){ failed.push_back(bp.first);   } else st[how]++; }
  return failed.empty(); }
inline bool neg_shared(Ctx&C){
  int hole=C.hole; set<int> forb; if(hole>=0)  forb.insert(hole); bool NODOOR=false; map<string,long>&st=C.st; vector<int> failed;
  int E=C.E,N=C.N; auto&src=C.src; auto&to=C.to; auto&cap=C.cap; auto&out=C.out; auto&in=C.in; auto&B=C.B;
  auto canplay=[&](int g,int s){ return find(src[g].begin(),src[g].end(),s)!=src[g].end(); };
  auto bounds=[&](const Box&x,VI&lo,VI&hi){ lo.assign(E,0); hi=cap; for(auto&c:x.c){ lo[c[0]]=max(lo[c[0]],c[1]); if(c[2]>=0) hi[c[0]]=min(hi[c[0]],c[2]); } for(int g=0;g<E;g++) if(lo[g]>hi[g]) die("empty box"); };
  VI lo,hi,cl,ch; 
  bool SEAL=C.seal; auto&virt=C.virt;
  auto sealed=[&](int z,int dg){ for(int g:in[z]){ if(virt[g]) return false; if(src[g].size()==1&&src[g][0]==z) continue; if(canplay(g,z)) continue; if(g==dg){ if(hi[g]!=1) return false; continue; } if(hi[g]>0) return false; } return true; };
  for(auto&bp:B){ if(bp.first) continue; const Box&x=bp.second; bounds(x,lo,hi);
    unordered_multimap<int,int> kid(x.k.begin(),x.k.end());
    // after one word of g is used from ANY state in the box with cnt[g]>=1, is the child in box b with the opposite result?
    auto goes=[&](int g){ auto r=kid.equal_range(g); for(auto it=r.first;it!=r.second;++it){ auto q=B.find(it->second); if(q==B.end()) die("missing child"); const Box&b=q->second; if(b.y!=to[g]||b.res!=1-x.res) continue; bool ok=true; for(auto&c:b.c){ int l=lo[c[0]],h=hi[c[0]]; if(c[0]==g){ l=max(l,1)-1; h=h-1; } int bl=max(0,c[1]),bh=c[2]<0?cap[c[0]]:c[2]; if(l<bl||h>bh){ ok=false; break; } } if(ok) return true; } return false; };
    if(x.res==1){ bool ok=false; for(auto&k:x.k) if(canplay(k.first,x.y)&&lo[k.first]>=1&&goes(k.first)){ ok=true; break; } if(ok){ st["move"]++; continue; } }
    // reduced game: alive groups. state per syllable: T (no alive exit => receiver lost), V (sure exit into a T syllable => receiver wins)
    vector<char> alive(E); for(int g=0;g<E;g++) alive[g]=hi[g]>0; vector<char> S(N,0); string how="closure";
    auto settle=[&](){ for(bool c=true;c;){ c=false; for(int s=0;s<N;s++) if(!S[s]&&!forb.count(s)){ bool any=false,win=false; for(int g:out[s]) if(alive[g]){ any=true; if(lo[g]>=1&&S[to[g]]=='T') win=true; } if(!any){ S[s]='T'; c=true; } else if(win){ S[s]='V'; c=true; for(int g:in[s]) alive[g]=0; } } } };
    bool ok=false;
    auto lossdone=[&](){ for(int g:out[x.y]) if(alive[g]&&!goes(g)) return false; return true; };
    if(x.res==0){ bool q=true; for(int g:out[x.y]) if(hi[g]&&!goes(g)){ q=false; break; } if(q){ st["move"]++; continue; } }
    settle();
    while(true){ if(S[x.y]){ ok=(S[x.y]=='V')==(x.res==1); break; } if(x.res==0&&lossdone()){ ok=true; break; }
      if(NODOOR) break; // reachable set in the reduced game
      vector<char> R(N,0); VI q{x.y}; R[x.y]=1; for(size_t i=0;i<q.size();i++) for(int g:out[q[i]]) if(alive[g]&&!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); }
      bool ch=false;
      // 끝 고리: z에서 나갈 수 있는 단어가 모두 z로 돌아오고 R 안에서 z에서만 낼 수 있으며 수가 정확하면, z를 받은 쪽의 승패는 홀짝이다(들어오는 길의 수와 무관)
      for(int z:q){ if(S[z]||forb.count(z)) continue; int n=0; bool good=true; for(int g:out[z]) if(alive[g]){ if(to[g]!=z||lo[g]!=hi[g]) good=false; for(int s:src[g]) if(s!=z&&R[s]) good=false; if(!good) break; n+=hi[g]; } if(!good||!n) continue; S[z]=n&1?'V':'T'; if(n&1) for(int g:in[z]) alive[g]=0; how="term"; settle(); ch=true; break; }
      if(ch) continue;
      bool HR=hole>=0&&R[hole]; if(HR&&!SEAL) break;
      for(int z:q){ if(S[z]||forb.count(z)) continue; int nl=0,nlo=0,doors=0,dg=-1; VI lgs; for(int g:in[z]) if(alive[g]){ bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; if(oth){ doors+=hi[g]; dg=g; } else if(self){ nl+=hi[g]; nlo+=lo[g]; lgs.push_back(g); } }
        if(!nl||nlo!=nl) continue; // 고리 수가 정확히 정해진 때만
        if(HR&&!sealed(z,z==x.y?-1:doors==1?dg:-1)) continue;
        if(nl%2==0){ if(z==x.y?doors==0:doors==1){ for(int g:lgs) alive[g]=0; how="even"; settle(); ch=true; break; } continue; } // 짝수: 없는 셈
        if(nl>1&&(z==x.y?!doors:doors==1)) st["(odd>1)"]++;
        if(z==x.y){ if(!doors){ S[z]='V'; how="loop"; ch=true; break; } } else if(doors==1){ alive[dg]=0; how="door"; settle(); ch=true; break; } }
      if(!ch) break; }
    if(!ok){ failed.push_back(bp.first);   } else st[how]++; }
  return failed.empty(); }
}

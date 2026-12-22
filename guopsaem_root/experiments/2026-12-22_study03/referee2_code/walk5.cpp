#include "solver2.h"
// Walk ALL of A's legal words with the raw rules. B's word comes from an oracle (untrusted): layered retrograde, else df-pn.
// The proof depends only on: legal(), used[], visited set of 128-bit state hashes.
static vector<string> W; static vector<u32> F1,L1; static vector<char> used; static map<u32,vector<int>> by;
static vector<int> legal(u32 s){vector<int> r; auto it=by.find(s); if(it!=by.end())for(int w:it->second)if(!used[w])r.push_back(w); u32 c=conv(s); if(c!=s){it=by.find(c); if(it!=by.end())for(int w:it->second)if(!used[w])r.push_back(w);} return r;}
static set<pair<u64,int>> ban; static u64 bkey=0; static long btr=0;
struct Orc{ Solver*S; TT*tt; vector<int> e_of; long searches=0,fails=0; vector<int> rk;
  int pick(u32 s){ // returns raw word
    Solver&S=*this->S; int n=S.n,m=S.m; vector<int> rem(m,0); for(size_t w=0;w<W.size();w++)if(!used[w])rem[e_of[w]]++;
    // layered retrograde
    rk.assign(n,-1); vector<int> o(n,0),q; vector<char> stt(n,0); for(int v=0;v<n;v++)if(S.recv[v]){for(int e:S.out[v])if(rem[e])o[v]++; if(!o[v]){stt[v]=2;rk[v]=0;q.push_back(v);}}
    vector<char> dead(m,0); for(size_t i=0;i<q.size();i++){int v=q[i]; if(stt[v]==2){for(int e:S.in[v])if(rem[e])for(int u:S.src[e])if(!stt[u]){stt[u]=1;rk[u]=rk[v]+1;q.push_back(u);}}else{for(int e:S.in[v])if(rem[e]&&!dead[e]){dead[e]=1;for(int u:S.src[e])if(!stt[u]&&--o[u]==0){stt[u]=2;rk[u]=rk[v]+1;q.push_back(u);}}}}
    int cv=S.vid[s]; int best=-1;
    if(stt[cv]==1){int br=1<<30;for(int e:S.out[cv])if(rem[e]&&!ban.count({bkey,e})&&stt[S.et[e]]==2&&rk[S.et[e]]<br){br=rk[S.et[e]];best=e;}}
    else { searches++; S.undo(0); // choose by solver
      vector<pair<int,int>> cand; 
      for(int pass=0;pass<2&&best<0;pass++){ int bo=1<<30; for(int e:S.out[cv])if(rem[e]&&!ban.count({bkey,e})){ rem[e]--; S.qL.clear();S.qW.clear();S.qD.clear(); S.cur=S.et[e]; for(int x=0;x<m;x++)S.setc(x,rem[x]); int r=S.start(S.et[e]); if(!r){u32 p,d; if(tt->get(S.key(),p,d)){if(d==0)r=2;else if(p==0)r=1;} if(!r&&pass==1){S.deadline=now()+1;r=S.solve();} } int ou=S.outn[S.et[e]]; S.undo(0); rem[e]++; if(r==2&&ou<bo){bo=ou;best=e;if(pass==1)break;} } } }
    if(best<0){fails++;return -1;}
    for(size_t w=0;w<W.size();w++)if(!used[w]&&e_of[w]==best)return w; return -1; } };
static unordered_set<u64> vis; static vector<u64> z1; static unordered_map<u32,u64> zs1; static u64 h=0; static long An=0,Bn=0,Aends=0,mxd=0; static double T0,LIM; static bool stop_=false; static FILE*fo=0;
static bool walkA(u32 s,Orc&O,int dep){ // returns true if A loses in all lines
  if(stop_)return false; auto key=h^zs1[s]; if(!vis.insert(key).second)return true; An++; mxd=max<long>(mxd,dep); if((An&1023)==0&&now()-T0>LIM){stop_=true;return false;}
  auto a=legal(s); if(a.empty()){Aends++;return true;}
  for(int w:a){ used[w]=1;h^=z1[w]; auto b=legal(L1[w]); if(b.empty()){printf("B stuck after %s\n",W[w].c_str());return false;} u64 sh=h; bool okk=false; while(1){ bkey=sh^zs1[L1[w]]; int x=O.pick(L1[w]); if(stop_)break; if(x<0)break;
    if(find(b.begin(),b.end(),x)==b.end()){printf("ILLEGAL oracle word\n");return false;} Bn++; if(fo)fprintf(fo,"%llx %s %s %llx\n",key,W[w].c_str(),W[x].c_str(),h^z1[x]^zs1[L1[x]]);
    used[x]=1;h^=z1[x]; bool ok=walkA(L1[x],O,dep+2); used[x]=0;h^=z1[x]; if(ok){okk=true;break;} if(stop_)break; btr++; ban.insert({sh^zs1[L1[w]],O.e_of[x]}); } used[w]=0;h^=z1[w]; if(!okk){vis.erase(key);return false;} }
  return true; }
int main(int c,char**v){ string D="/home/user/AI-/.work/research/guopsaem_root/theory/2026-12-22/"; auto A0=readw(D+"루트단어_2276.txt"); vector<string> A; {set<string> R; string y; stringstream ss(getenv("RM")?getenv("RM"):""); while(getline(ss,y,','))R.insert(y); for(auto&w:A0)if(!R.count(w))A.push_back(w); printf("words %zu\n",A.size());} setvbuf(stdout,0,_IOLBF,0);LIM=atof(v[1]); TT tt;tt.init(22); double t00=now(); if(getenv("DUMP"))fo=fopen(getenv("DUMP"),"w");
  for(int a=2;a<c;a++){ if(now()-t00>50){printf("SKIP %s\n",v[a]);continue;} set<string> K; string x=v[a],y; stringstream ss(x); while(getline(ss,y,','))K.insert(y); W.clear();F1.clear();L1.clear();by.clear(); for(auto&w:A)if(w.substr(0,3)!="면"||K.count(w)){auto d=dec8(w);by[d[0]].push_back(W.size());W.push_back(w);F1.push_back(d[0]);L1.push_back(d.back());}
    used.assign(W.size(),0); mt19937_64 r(99); z1.resize(W.size());for(auto&q:z1)q=r(); zs1.clear();for(auto&w:W){auto d=dec8(w);if(!zs1.count(d.back()))zs1[d.back()]=r();} zs1[dec8("면")[0]]=r(); vis.clear();h=0;ban.clear();btr=0;An=Bn=Aends=mxd=0;
    tt.clear(); Solver S(W,{"면"},&tt); S.start(S.vid[dec8("면")[0]]); if(!S.st[S.cur]){S.deadline=now()+15;int q=S.solve();if(q!=2){printf("%s solver says %d\n",v[a],q);continue;}} S.undo(0);
    Orc O;O.S=&S;O.tt=&tt; map<string,int> we; for(int e=0;e<S.m;e++)for(auto&w:S.ew[e])we[w]=e; for(auto&w:W)O.e_of.push_back(we[w]);
    T0=now();stop_=false; bool ok=walkA(dec8("면")[0],O,0); printf("%s: %s | distinct A-states %ld, B replies %ld, A stuck Aends %ld, longest %ld, oracle searches %ld fails %ld, B backtracks %ld, %.1fs\n",v[a],ok?"verified A loses":(stop_?"TIME":"FAILED"),An,Bn,Aends,mxd,O.searches,O.fails,btr,now()-T0); fflush(stdout);} if(fo)fclose(fo);}

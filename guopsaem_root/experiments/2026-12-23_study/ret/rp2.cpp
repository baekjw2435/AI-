// 되돌리기 증명기. B는 (1) 면을 되돌리는 억지 길 (2) 제자리 단어로 떠넘기기 (3) 고리 규칙만 후보로 쓴다. A는 모든 단어를 둔다. 실패는 "모름"일 뿐 A 승이 아니다.
// 쓰기: rp 사전 제한노드 제한초 후보수 남길첫단어들... [-- 미리 쓴 단어들]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<int> VI;
VI dec(const string&s){ VI r; for(size_t i=0;i+2<s.size()+0||i+2==s.size()-0;){ if(i+3>s.size()) break; r.push_back(((s[i]&15)<<12)|((s[i+1]&63)<<6)|(s[i+2]&63)); i+=3; } return r; }
int du(int c){ int o=c-0xAC00,t=o%28,m=o/28%21,l=o/588,n=l; auto in=[&](initializer_list<int> v){for(int x:v)if(x==m)return true;return false;}; if(l==5) n=in({2,6,7,12,17,20})?11:in({0,1,8,11,13,18})?2:l; else if(l==2&&in({6,12,17,20})) n=11; return 0xAC00+n*588+m*28+t; }
int N=0,S=0,MY; vector<string> W; VI fs,to_,first; vector<VI> out,in_,srcs; map<int,int> id; vector<string> nm; vector<char> used; VI loopw; vector<u64> Z,ZY; u64 H=0; long nodes=0,LIM; double T0,TL; int CAND; bool stopf=false;
double now(){ return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
unordered_map<u64,char> memo; int far=0; vector<string> path; map<string,long> bw; unordered_map<u64,int> choice;
struct Fx{ VI ga,gb; };
void fix(Fx&F){ F.ga.assign(S,-1); F.gb.assign(S,-1); VI cnt(S,0); for(int s=0;s<S;s++) for(int w:out[s]) cnt[s]+=!used[w]; deque<pair<int,int>> q; F.ga[MY]=0; q.push_back({MY,0}); for(int s=0;s<S;s++) if(!cnt[s]&&s!=MY){ F.ga[s]=0; q.push_back({s,0}); }
  for(int z=0;z<S;z++){ int l=loopw[z]; if(z==MY||F.ga[z]>=0||l<0||used[l]||srcs[l].size()!=1) continue; int e=0; for(int w:in_[z]) if(w!=l&&!used[w]) e++; if(e<=1){ F.gb[z]=1; q.push_back({z,1}); } }
  while(!q.empty()){ auto [z,k]=q.front(); q.pop_front(); if(k==0){ for(int w:in_[z]) if(!used[w]) for(int s:srcs[w]) if(F.gb[s]<0){ F.gb[s]=F.ga[z]+1; q.push_back({s,1}); } }
    else for(int w:in_[z]) if(!used[w]) for(int s:srcs[w]) if(F.ga[s]<0&&--cnt[s]==0){ F.ga[s]=F.gb[z]; q.push_back({s,0}); } } }
bool A(int s,int d,int b); int B0; unordered_set<u64> good; unordered_map<u64,signed char> badb; long fights=0;
bool loop(int z){ int l=loopw[z]; if(l<0||used[l]||srcs[l].size()!=1) return false; for(int w:in_[z]) if(w!=l&&!used[w]) return false; return true; }
bool lim(){ if(++nodes>LIM||((nodes&255)==0&&now()-T0>TL)) stopf=true; return stopf; }
bool B(int s,int d,int b){ if(stopf) return false; if(loop(s)) return true; u64 k=H^ZY[s]^0x9e3779b97f4a7c15ull; if(good.count(k)) return true; auto it=badb.find(k); if(it!=badb.end()&&it->second>=b) return false; if(lim()) return false;
  Fx F; fix(F); VI m(S,0); struct C{int c,o,w;}; vector<C> c; map<int,int> per; for(int w:out[s]) if(!used[w]){ int z=to_[w]; if(per[z]++) continue; if(F.ga[z]>=0){ c.push_back({0,F.ga[z],w}); continue; } int q=0; map<int,int> pz; for(int x:out[z]) if(!used[x]&&x!=w&&F.gb[to_[x]]<0&&!pz[to_[x]]++) q++; int co=1+(q>2)+(q>5)+(q>10); if(co<=b) c.push_back({co,q,w}); }
  stable_sort(c.begin(),c.end(),[](const C&x,const C&y){ return x.c!=y.c?x.c<y.c:x.o<y.o; }); int n=0; bool r=false; for(auto&p:c){ int w=p.w; if(++n>CAND) break; used[w]=1; H^=Z[w]; bool a=A(to_[w],d+1,b-p.c); used[w]=0; H^=Z[w]; if(a){ r=true; choice[k]=w; break; } if(stopf) break; }
  if(r) good.insert(k); else if(!stopf) badb[k]=b; return r; }
bool A(int s,int d,int b){ far=max(far,d); if(stopf) return false; if(s==MY) b=B0; u64 k=H^ZY[s]; if(good.count(k)) return true; auto it=badb.find(k); if(it!=badb.end()&&it->second>=b) return false; if(lim()) return false;
  Fx F; fix(F); vector<pair<int,int>> c; for(int w:out[s]) if(!used[w]) c.push_back({F.gb[to_[w]]<0?-1000:-F.gb[to_[w]],w}); stable_sort(c.begin(),c.end()); bool r=true;
  for(auto&p:c){ int w=p.second; used[w]=1; H^=Z[w]; bool x=B(to_[w],d+1,b); used[w]=0; H^=Z[w]; if(!x){ r=false; if(!stopf) choice[k]=w; break; } }
  if(r) good.insert(k); else if(!stopf) badb[k]=b; return r; }
int main(int a,char**v){ ifstream f(v[1]); LIM=atol(v[2]); TL=atof(v[3]); CAND=atoi(v[4]); string w; while(f>>w) W.push_back(w); N=W.size(); auto gid=[&](int c){ auto it=id.find(c); if(it!=id.end()) return it->second; int i=id.size(); id[c]=i; return i; };
  VI lc; for(auto&x:W){ VI d=dec(x); fs.push_back(d[0]); lc.push_back(d.back()); gid(d.back()); } VI my=dec("면"); MY=gid(my[0]); S=id.size(); out.resize(S); in_.resize(S); srcs.resize(N); loopw.assign(S,-1); nm.resize(S); VI code(S); for(auto&p:id) code[p.second]=p.first;
  for(int i=0;i<N;i++) to_.push_back(id[lc[i]]); for(int i=0;i<N;i++) in_[to_[i]].push_back(i);
  for(int s=0;s<S;s++) for(int i=0;i<N;i++) if(fs[i]==code[s]||fs[i]==du(code[s])){ out[s].push_back(i); srcs[i].push_back(s); }
  VI lcnt(S,0); for(int s=0;s<S;s++) for(int i:out[s]) if(to_[i]==s){ lcnt[s]++; loopw[s]=i; } for(int s=0;s<S;s++) if(lcnt[s]!=1) loopw[s]=-1;
  mt19937_64 r(11); Z.resize(N); for(auto&x:Z) x=r(); ZY.resize(S); for(auto&x:ZY) x=r(); used.assign(N,0); set<string> keep; vector<string> pre; bool sw=false; for(int i=5;i<a;i++){ string t=v[i]; if(t=="--"){ sw=true; continue; } if(sw) pre.push_back(t); else keep.insert(t); }
  map<string,int> ix; for(int i=0;i<N;i++) ix[W[i]]=i; for(auto&k:keep) if(!ix.count(k)){ puts("단어 없음"); return 2; } for(int w:out[MY]) if(!keep.count(W[w])){ used[w]=1; H^=Z[w]; } for(auto&p:pre){ if(!ix.count(p)) return 2; int w=ix[p]; if(!used[w]){ used[w]=1; H^=Z[w]; } }
  double TT=now(); int BM=getenv("BM")?atoi(getenv("BM")):6; bool ok=false; TL=atof(v[3]); T0=now(); for(B0=0;B0<=BM&&!ok&&!stopf;B0++){ long n0=nodes; ok=A(MY,0,B0); if(getenv("VB")) printf("  예산 %d %s 노드 %ld %.1fs\n",B0,ok?"증명":stopf?"시간":"안 됨",nodes-n0,now()-TT),fflush(stdout); }
  printf("%s 예산 %d 남긴 %zu개 | 노드 %ld 가장 긴 진행 %d %.1fs\n",ok?"A 패배(증명)":stopf?"모름(시간)":"모름",B0-1,keep.size(),nodes,far,now()-TT);
  if(getenv("LINE")&&!ok){ int s=MY; for(int d=0;d<60;d++){ u64 k=H^ZY[s]^(d%2?0x9e3779b97f4a7c15ull:0); if(d%2||!choice.count(k)) break; int w=choice[k]; printf("A:%s ",W[w].c_str()); used[w]=1; H^=Z[w]; s=to_[w]; } puts(""); }
}

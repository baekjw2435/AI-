// 추상 판: 고리만 한 번씩 쓰이고 다른 단어는 무한. 상태 (글자, 태운 고리 모임 B). 깊이 D까지 태우는 것을 따지고 그 아래는 "산 고리=승"으로 침.
// 입력: N M, (출발들, 도착, 개수), Q 글자들(이름) ; 인자: 깊이
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; struct Q4{ u64 w[4]={0,0,0,0}; bool has(int i)const{return w[i>>6]>>(i&63)&1;} void set(int i){w[i>>6]|=1ull<<(i&63);} void clr(int i){w[i>>6]&=~(1ull<<(i&63));} bool operator<(const Q4&b)const{return memcmp(w,b.w,32)<0;} bool operator==(const Q4&b)const{return !memcmp(w,b.w,32);} };
struct Hh{ size_t operator()(const Q4&q)const{ u64 h=0; for(u64 x:q.w) h=(h^x)*0x9E3779B97F4A7C15ull,h^=h>>29; return h; } };
#define FQ(x,b) for(int _k=0;_k<4;_k++) for(u64 _v=(b).w[_k];_v;_v&=_v-1) for(int x=_k*64+__builtin_ctzll(_v),_o=1;_o;_o=0)
int N,M; Q4 Ex[256],Et[256],ALL,LV; struct R{ Q4 W,L; }; vector<unordered_map<Q4,R,Hh>> memo; long nev=0;
static inline bool sub(const Q4&a,const Q4&b){ return !((a.w[0]&~b.w[0])|(a.w[1]&~b.w[1])|(a.w[2]&~b.w[2])|(a.w[3]&~b.w[3])); }
struct Cl{ Q4 W,L,noL; int st[1024],sp=0; void chk(int s){ if(!W.has(s)&&!L.has(s)&&!noL.has(s)&&sub(Ex[s],W)){ L.set(s); st[sp++]=s; } } void mw(int s){ if(!W.has(s)&&!L.has(s)){ W.set(s); st[sp++]=s; } } void run(){ while(sp){ int y=st[--sp]; if(L.has(y)){ FQ(q,Et[y]) mw(q); } else FQ(q,Et[y]) chk(q); } } };
struct Wd{ vector<int> s; int t; }; vector<Wd> WD; long big=0;
// 닫힘이 못 정한 작은 순환: 단어를 한 번씩만 쓰는 정확한 탐색
struct Sm{ vector<vector<pair<int,int>>> out; unordered_map<u64,bool> m[256]; long n=0; bool over=false; bool f(int y,u64 u){ auto it=m[y].find(u); if(it!=m[y].end()) return it->second; if(++n>4000){ over=true; return false; } bool r=false; for(auto&p:out[y]) if(!(u>>p.first&1)&&!f(p.second,u|1ull<<p.first)){ r=true; break; } if(!over) m[y][u]=r; return r; } };

int cntM[256][256], lp_[256]; vector<vector<int>> srcs; vector<int> tos; 
void addw(int w,int d){ int t=tos[w]; auto&S=srcs[w]; if(S.size()==1&&S[0]==t){ lp_[t]+=d; return; } for(int x:S) if(x!=t){ int&c=cntM[x][t]; c+=d; if(c==0&&d<0){ Ex[x].clr(t); Et[t].clr(x);} else if(c==1&&d>0){ Ex[x].set(t); Et[t].set(x);} } }
vector<char> usedw;
R val(const Q4&T,const Q4&BD=Q4()){ Cl c; FQ(u,BD){ c.L.set(u); c.st[c.sp++]=u; } FQ(u,T) c.mw(u); for(int s=0;s<N;s++) c.chk(s); c.run(); Q4 un; for(int s=0;s<N;s++) if(!c.W.has(s)&&!c.L.has(s)) un.set(s); bool any=false; FQ(u,un) any=true;
  if(any){ Sm S; S.out.resize(N); int k=0; for(size_t i=0;i<srcs.size();i++) if(!usedw[i]&&un.has(tos[i])){ int t=tos[i]; if(srcs[i].size()==1&&srcs[i][0]==t) continue; bool z=false; for(int x:srcs[i]) if(un.has(x)) z=true; if(!z) continue; if(k>=64){ S.over=true; break; } for(int x:srcs[i]) if(un.has(x)) S.out[x].push_back({k,t}); k++; } if(!S.over) FQ(u,un){ S.over=false; S.n=0; bool v=S.f(u,0); if(S.over) continue; (v?c.W:c.L).set(u); } } return R{c.W,c.L}; }


// ---- 단계 안전 게임: 넉넉한 글자(좋은 답 수 >= 들어올 수 있는 횟수)의 단어는 세지 않고, 모자란 글자에서 쓴 단어와 고리만 상태로 기억
vector<vector<int>> grp; // 무리 -> 단어들
struct G_{ vector<int> s; int t; }; vector<G_> gs; vector<int> gc; vector<int> outg[256],ing[256],lpg; vector<vector<int>> wsx;
void useg(int g){ int w=wsx[g][--gc[g]]; addw(w,-1); usedw[w]=1; } void unuseg(int g){ int w=wsx[g][gc[g]++]; addw(w,1); usedw[w]=0; }
struct St{ R r; Q4 T; unordered_map<int,int> ok,no; }; // ok[x]=D에서 증명됨, no[x]=D까지 실패
struct Vh{ size_t operator()(const vector<u64>&v)const{ u64 h=7; for(u64 x:v) h=(h^x)*0x9E3779B97F4A7C15ull,h^=h>>31; return h; } }; unordered_map<u64,St> ST; vector<u64> zg; u64 K=0; long nst=0,nev2=0; double tend=1e18; bool stop_=false; double now(){ return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
void ug(int g){ useg(g); K+=zg[g]; } void ung(int g){ unuseg(g); K-=zg[g]; }
St& get(){ auto it=ST.find(K); if(it!=ST.end()) return it->second; nst++; if((nst&63)==0&&now()>tend) stop_=true; St s; for(int i=0;i<N;i++) if(lp_[i]&1) s.T.set(i); s.r=val(s.T); return ST.emplace(K,s).first->second; }
bool prove(int x0,int D); 
bool evnt(int g,int D){ // A가 무리 g의 단어로 모자란 글자 y를 넘김. B가 이기는 답이 있나
  nev2++; int y=gs[g].t; ug(g); bool res=false; vector<pair<int,int>> c; { St&s=get(); if(s.r.L.has(y)&&!(lp_[y]&1)){ ung(g); return false; } for(int h:outg[y]) if(gc[h]>0&&gs[h].t!=y&&s.r.L.has(gs[h].t)) c.push_back({0,h}); } 
  if(D>0) for(int h:outg[y]) if(gc[h]>0&&gs[h].t==y) c.push_back({1,h}); sort(c.begin(),c.end());
  for(auto&p:c){ int h=p.second; ug(h); St&s=get(); if(s.r.L.has(gs[h].t)&&prove(gs[h].t,D-1)) res=true; ung(h); if(res||stop_) break; } ung(g); return res; }
bool prove(int x0,int D){ if(D<0) return false; { St&s=get(); auto a=s.ok.find(x0); if(a!=s.ok.end()&&a->second<=D) return true; auto b=s.no.find(x0); if(b!=s.no.end()&&b->second>=D) return false; }
  Q4 L,WW; { St&s=get(); L=s.r.L; WW=s.r.W; for(auto&p:s.no) if(p.second>=D) L.clr(p.first); } map<int,bool> evc;
  while(!stop_){ if(!L.has(x0)) break; // 영역 만들기
    vector<int> q{x0}; Q4 in; in.set(x0); Q4 seenY; int fail=-1; for(size_t i=0;i<q.size()&&fail<0;i++){ int x=q[i]; for(int g:outg[x]) if(gc[g]>0){ int y=gs[g].t; if(y==x){ // A가 고리를 태움
            // 받은 B는 x(고리 없음)에 있음
            auto it=evc.find(g); bool r; if(it!=evc.end()) r=it->second; else { r=evnt(g,D); evc[g]=r; } if(!r){ fail=x; break; } continue; }
          if(!WW.has(y)){ fail=x; break; } if(seenY.has(y)) continue; int d=0,e=0; bool end=false; vector<pair<int,int>> pool; for(int h:outg[y]) if(gc[h]>0&&L.has(gs[h].t)&&gs[h].t!=y){ int z=gs[h].t; bool dead=true; for(int k:outg[z]) if(gc[k]>0){ dead=false; break; } if(dead) end=true; d+=gc[h]; pool.push_back({in.has(z)?0:1,h}); } if(end){ seenY.set(y); continue; }
          St&s0=get(); for(int h:ing[y]) if(gc[h]>0&&gs[h].t==y){ bool f=false; for(int z:gs[h].s) if(z!=y&&s0.r.L.has(z)) f=true; if(f) e+=gc[h]; }
          if(d>=e){ seenY.set(y); sort(pool.begin(),pool.end()); int c=0; for(auto&p:pool){ if(c>=e) break; int z=gs[p.second].t; c+=gc[p.second]; if(!in.has(z)){ in.set(z); q.push_back(z); } } continue; }
          auto it=evc.find(g); bool r; if(it!=evc.end()) r=it->second; else { r=evnt(g,D); evc[g]=r; } if(stop_) return false; if(!r){ fail=x; break; } } }
    if(stop_) return false; St&s=get(); if(fail<0){ for(int x:q){ auto a=s.ok.find(x); if(a==s.ok.end()||a->second>D) s.ok[x]=D; } return true; } L.clr(fail); auto b=s.no.find(fail); if(b==s.no.end()||b->second<D) s.no[fail]=D; }
  return false; }

vector<string> WN,SN; string gn(int g){ return WN[wsx[g][0]]; } int budget=60; set<pair<u64,int>> shown;
void why(int x0,int D,int ind){ // x0(A 차례)이 왜 증명 안 되나: 실패한 첫 이유를 따라 적는다
  if(budget--<0) return; string pad(ind*2,' '); if(!shown.insert({K,x0}).second){ printf("%s(%s 위에서 설명)\n",pad.c_str(),SN[x0].c_str()); return; } St s=get(); if(!s.r.L.has(x0)){ printf("%s%s: 표시가 패가 아님(%s)\n",pad.c_str(),SN[x0].c_str(),s.r.W.has(x0)?"승":"모름"); return; }
  Q4 L=s.r.L; map<int,pair<int,int>> cause; // x -> (g, 종류)
  bool ch=true; while(ch){ ch=false; for(int x=0;x<N;x++) if(L.has(x)) for(int g:outg[x]) if(gc[g]>0){ int y=gs[g].t; int kind=0; if(y==x){ if(!evnt(g,D)) kind=1; } else if(!s.r.W.has(y)) kind=2; else { int d=0,e=0; bool end=false; for(int h:outg[y]) if(gc[h]>0&&L.has(gs[h].t)&&gs[h].t!=y){ int z=gs[h].t; bool dead=true; for(int k:outg[z]) if(gc[k]>0) dead=false; if(dead) end=true; d+=gc[h]; } if(end) continue; for(int h:ing[y]) if(gc[h]>0){ bool f=false; for(int z:gs[h].s) if(z!=y&&s.r.L.has(z)) f=true; if(f) e+=gc[h]; } if(d>=e&&d>0) continue; if(!evnt(g,D)) kind=3; } if(kind){ L.clr(x); cause[x]={g,kind}; ch=true; break; } } if(!L.has(x0)) break; }
  if(L.has(x0)){ printf("%s%s: 증명됨?\n",pad.c_str(),SN[x0].c_str()); return; }
  int g=cause[x0].first,k=cause[x0].second,y=gs[g].t; printf("%s%s: A가 %s → B는 %s에서 답 없음 (%s)",pad.c_str(),SN[x0].c_str(),gn(g).c_str(),SN[y].c_str(),k==1?"A가 고리 태움":k==2?"그 글자 값이 승이 아님":"모자란 글자"); if(k==2){ puts(""); return; } ug(g); St t=get(); printf(" 지금 표시 %s, 고리 %d\n",t.r.W.has(y)?"승":t.r.L.has(y)?"패":"모름",lp_[y]); int c=0; for(int h:outg[y]) if(gc[h]>0){ int z=gs[h].t; ug(h); St u=get(); bool l=u.r.L.has(z); if(l){ printf("%s  B %s →\n",pad.c_str(),gn(h).c_str()); if(D>0) why(z,D-1,ind+2); c++; } ung(h); } if(!c) printf("%s  B에게 표시가 패인 출구가 하나도 없음\n",pad.c_str()); ung(g); }
int main(int a,char**v){ int Dm=atoi(v[1]); double TL=atof(v[2]); int M; cin>>N>>M; srcs.resize(M); tos.resize(M); usedw.assign(M,0); map<pair<vector<int>,int>,int> gi; for(int g=0;g<M;g++){ int n; cin>>n; srcs[g].resize(n); for(int&x:srcs[g]) cin>>x; sort(srcs[g].begin(),srcs[g].end()); cin>>tos[g]; addw(g,1); if(a>3){ string z; cin>>z; WN.push_back(z); } auto k=make_pair(srcs[g],tos[g]); if(!gi.count(k)){ gi[k]=gs.size(); gs.push_back({srcs[g],tos[g]}); wsx.push_back({}); } wsx[gi[k]].push_back(g); }
  int E=gs.size(); mt19937_64 rg(5); zg.resize(E); gc.resize(E); for(int g=0;g<E;g++){ zg[g]=rg(); gc[g]=wsx[g].size(); for(int x:gs[g].s) outg[x].push_back(g); ing[gs[g].t].push_back(g); }
  int y; string nm; if(a>3){ SN.resize(N); for(auto&z:SN) cin>>z; int o; cin>>o; while(o--){ int h; cin>>h; for(int g=0;g<E;g++) for(int w=0;w<gc[g];w++) if(wsx[g][w]==h){ swap(wsx[g][w],wsx[g][gc[g]-1]); ug(g); break; } } cin>>y; why(y,atoi(v[1]),0); return 0; } while(cin>>y>>nm){ St&s=get(); char e=s.r.W.has(y)?'W':s.r.L.has(y)?'L':'?'; double t0=now(); tend=t0+TL; stop_=false; int got=-1; long n0=nst; for(int D=0;D<=Dm&&!stop_;D++){ bool ok=false; if(e=='L') ok=prove(y,D); else if(e=='W'){ vector<int> c; for(int h:outg[y]) if(gc[h]>0){ if(gs[h].t==y) c.push_back(h); else if(get().r.L.has(gs[h].t)) c.insert(c.begin(),h); } for(int h:c){ ug(h); if(get().r.L.has(gs[h].t)&&prove(gs[h].t,D)) ok=true; ung(h); if(ok||stop_) break; } } if(ok){ got=D; break; } } printf("%s %c %d 상태 %ld 시간 %.2f\n",nm.c_str(),e,got,nst-n0,now()-t0); fflush(stdout); if(ST.size()>2000000) ST.clear(); } }

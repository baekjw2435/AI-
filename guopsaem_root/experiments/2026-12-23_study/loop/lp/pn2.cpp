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

struct Sg{ R r; Q4 F,P; }; struct Vh{ size_t operator()(u64 x)const{ return x; } }; unordered_map<u64,Sg,Vh> ST; struct PD{ unsigned p,d; }; unordered_map<u64,PD,Vh> TB; vector<u64> zg; u64 zy[512],K=0; long nst=0,nmid=0; double tend=1e18; bool stop_=false; const unsigned INF=1u<<30; Q4 L0; double now(){ return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
void ug(int g){ useg(g); K+=zg[g]; } void ung(int g){ unuseg(g); K-=zg[g]; }
Sg& get(){ auto it=ST.find(K); if(it!=ST.end()) return it->second; nst++; if((nst&63)==0&&now()>tend) stop_=true; Sg s; Q4 T; for(int i=0;i<N;i++) if(lp_[i]&1) T.set(i); s.r=val(T); return ST.emplace(K,s).first->second; }
inline unsigned ad(unsigned a,unsigned b){ return min<u64>(INF,(u64)a+b); }
PD look(int node){ auto it=TB.find(K^zy[node]); return it==TB.end()?PD{1,1}:it->second; } void put(int node,PD v){ TB[K^zy[node]]=v; }
int OUT0[256]; // 처음에 있던 단어 수
bool deadend(int z){ for(int k:outg[z]) if(gc[k]>0) return false; return true; }
struct Rg{ vector<int> q,ev; bool ok; };
// x0에서 시작해 B가 지키는 영역. 넉넉한 글자: 지금 좋은 답 수 >= 처음 판에서 (처음 패 글자 또는 지금 패 글자)에서 들어오는 단어 수
bool region(Sg&s,int x0,Rg&R){ const Q4 L=s.r.L,Wm=s.r.W; while(true){ if(!L.has(x0)||s.F.has(x0)) return false; R.q.assign(1,x0); R.ev.clear(); Q4 in,sy; in.set(x0); int fail=-1; for(size_t i=0;i<R.q.size()&&fail<0;i++){ int x=R.q[i]; if(s.P.has(x)) continue; for(int g:outg[x]) if(gc[g]>0){ int y=gs[g].t; if(y==x){ R.ev.push_back(g); continue; } if(!Wm.has(y)){ fail=x; break; } if(sy.has(y)) continue; int d=0,e=0; bool end=false; static vector<pair<int,int>> pool; pool.clear(); for(int h:outg[y]) if(gc[h]>0&&gs[h].t!=y){ int z=gs[h].t; if(!L.has(z)||s.F.has(z)) continue; if(deadend(z)){ end=true; break; } bool sh=false; for(int u:gs[h].s) if(u!=y&&!L.has(u)) sh=true; if(sh) continue; d+=gc[h]; pool.push_back({s.P.has(z)?0:in.has(z)?1:2,h}); } if(end){ sy.set(y); continue; }
        for(int h:ing[y]) if(gs[h].t==y){ bool f=false; for(int z:gs[h].s) if(z!=y&&(L.has(z)||L0.has(z))) f=true; if(f) e+=wsx[h].size(); }
        if(d>=e){ sy.set(y); sort(pool.begin(),pool.end()); int c=0; for(auto&p:pool){ if(c>=e) break; c+=gc[p.second]; int z=gs[p.second].t; if(!in.has(z)){ in.set(z); R.q.push_back(z); } } continue; }
        R.ev.push_back(g); } } 
    if(fail>=0){ s.F.set(fail); continue; } return true; } }
PD midB(int y,unsigned tp,unsigned td);
PD midA(int x0,unsigned tp,unsigned td){ nmid++; Rg R; while(true){ if(stop_) return {1,1}; Sg&s=get(); if(s.P.has(x0)) return {0,INF}; if(!region(s,x0,R)){ put(x0,{INF,0}); return {INF,0}; }
    unsigned p=0,d=INF,d2=INF; int b=-1; PD bv{1,1}; bool again=false; sort(R.ev.begin(),R.ev.end()); R.ev.erase(unique(R.ev.begin(),R.ev.end()),R.ev.end()); for(int g:R.ev){ ug(g); PD v=look(256+gs[g].t); ung(g); if(v.d==0){ Sg&t=get(); for(int z:gs[g].s) if(find(R.q.begin(),R.q.end(),z)!=R.q.end()) t.F.set(z); again=true; break; } if(v.p==0) continue; p=ad(p,v.p); if(v.d<d||(v.d==d&&v.p<bv.p)){ d2=d; d=v.d; b=g; bv=v; } else d2=min(d2,v.d); }
    if(again) continue; if(b<0){ Sg&t=get(); for(int x:R.q) t.P.set(x); put(x0,{0,INF}); return {0,INF}; }
    if(p>=tp||d>=td){ put(x0,{p,d}); return {p,d}; }
    int y=gs[b].t; ug(b); PD v=midB(y,ad(tp-p,bv.p),min(td,d2>=INF?INF:d2+1+d2/4)); if(!stop_) put(256+y,v); ung(b); } }
PD midB(int y,unsigned tp,unsigned td){ static thread_local int dep=0; vector<int> c; { Sg&s=get(); if(s.r.L.has(y)&&!(lp_[y]&1)) return {INF,0}; for(int h:outg[y]) if(gc[h]>0&&(gs[h].t==y||s.r.L.has(gs[h].t))) c.push_back(h); }
  vector<int> k; for(int h:c){ ug(h); Sg&s=get(); if(s.r.L.has(gs[h].t)) k.push_back(h); ung(h); } if(k.empty()) return {INF,0};
  while(true){ if(stop_) return {1,1}; unsigned p=INF,p2=INF,d=0; int b=-1; PD bv{1,1}; for(int h:k){ int z=gs[h].t; ug(h); Sg&s=get(); PD v=s.P.has(z)?PD{0,INF}:s.F.has(z)?PD{INF,0}:look(z); ung(h); d=ad(d,v.d); if(v.p<p){ p2=p; p=v.p; b=h; bv=v; } else p2=min(p2,v.p); } if(p==0) return {0,INF}; if(d==0||p>=INF) return {INF,0}; if(p>=tp||d>=td) return {p,d};
    int z=gs[b].t; ug(b); PD v=midA(z,min(tp,p2>=INF?INF:p2+1+p2/4),ad(td-d,bv.d)); ung(b); } }

int main(int a,char**v){ double TL=atof(v[2]); int M; cin>>N>>M; srcs.resize(M); tos.resize(M); usedw.assign(M,0); map<pair<vector<int>,int>,int> gi; for(int g=0;g<M;g++){ int n; cin>>n; srcs[g].resize(n); for(int&x:srcs[g]) cin>>x; sort(srcs[g].begin(),srcs[g].end()); cin>>tos[g]; addw(g,1); auto k=make_pair(srcs[g],tos[g]); if(!gi.count(k)){ gi[k]=gs.size(); gs.push_back({srcs[g],tos[g]}); wsx.push_back({}); } wsx[gi[k]].push_back(g); }
  int E=gs.size(); mt19937_64 rg(5); zg.resize(E); for(auto&z:zy) z=rg(); gc.resize(E); for(int g=0;g<E;g++){ zg[g]=rg(); gc[g]=wsx[g].size(); for(int x:gs[g].s) outg[x].push_back(g); ing[gs[g].t].push_back(g); } L0=get().r.L;
  int y; string nm; while(cin>>y>>nm){ Sg s=get(); char e=s.r.W.has(y)?'W':s.r.L.has(y)?'L':'?'; double t0=now(); tend=t0+TL; stop_=false; long n0=nst; PD r{1,1}; if(e=='L') r=midA(y,INF,INF); else if(e=='W') r=midB(y,INF,INF); printf("%s %c %d 상태 %ld 시간 %.2f\n",nm.c_str(),e,stop_?-1:r.p==0?1:-2,nst-n0,now()-t0); fflush(stdout); if(ST.size()>6000000){ ST.clear(); TB.clear(); } } }

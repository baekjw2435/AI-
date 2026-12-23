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

int MD=1; R full(){ Q4 T,bad; for(int i=0;i<N;i++) if(lp_[i]&1) T.set(i); R r; for(int it=0;it<20;it++){ r=val(T,bad); if(MD==0) break; Q4 nw; bool any=false; FQ(t,T){ bool e=false,q=false; FQ(x,Ex[t]){ if(r.L.has(x)) e=true; else if(!r.W.has(x)) q=true; } if(e||q) continue; Q4 T2=T; T2.clr(t); R r1=val(T2,bad); if(r1.W.has(t)){ nw.set(t); any=true; } } if(!any) break; FQ(t,nw){ T.clr(t); bad.set(t); } } return r; }
void use(int x){ addw(x,-1); usedw[x]=1; } void unuse(int x){ addw(x,1); usedw[x]=0; }
// d수 앞보기: 1 승 0 패 -1 모름
int look(int y,int d){ if(d==0){ R r=full(); return r.W.has(y)?1:r.L.has(y)?0:-1; } bool q=false; set<pair<vector<int>,int>> seen; for(size_t w=0;w<srcs.size();w++) if(!usedw[w]&&find(srcs[w].begin(),srcs[w].end(),y)!=srcs[w].end()&&seen.insert({srcs[w],tos[w]}).second){ use(w); int v=look(tos[w],d-1); unuse(w); if(v==0) return 1; if(v<0) q=true; } return q?-1:0; }
int main(int a,char**v){ MD=a>1?atoi(v[1]):1; int M; cin>>N>>M; srcs.resize(M); tos.resize(M); usedw.assign(M,0); for(int g=0;g<M;g++){ int n; cin>>n; srcs[g].resize(n); for(int&x:srcs[g]) cin>>x; cin>>tos[g]; addw(g,1); }
  int k; while(cin>>k){ int y=-1,d=0; if(k<0){ cin>>y>>d>>k; } vector<int> u(k); for(int&x:u){ cin>>x; use(x); } if(y>=0) printf("%d\n",look(y,d)); else { R r=full(); string o(N,'?'); for(int i=0;i<N;i++) o[i]=r.W.has(i)?'W':r.L.has(i)?'L':'?'; puts(o.c_str()); } fflush(stdout); for(int x:u) unuse(x); } }

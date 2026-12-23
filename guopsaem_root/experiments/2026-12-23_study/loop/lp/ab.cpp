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
const R& ev(const Q4&B,int D){ auto it=memo[D].find(B); if(it!=memo[D].end()) return it->second; nev++; Cl c; Q4 lv; for(int i=0;i<4;i++) lv.w[i]=LV.w[i]&~B.w[i];
  if(D==0){ FQ(u,lv) c.mw(u); } else { vector<int> bw; FQ(u,lv){ Q4 B2=B; B2.set(u); const R&r=ev(B2,D-1); if(r.L.has(u)) bw.push_back(u); else if(!r.W.has(u)) c.noL.set(u); } for(int u:bw) c.mw(u); }
  for(int s=0;s<N;s++) c.chk(s); c.run(); if(D>0){ Q4 un; FQ(u,lv) if(!c.W.has(u)&&!c.L.has(u)&&c.noL.has(u)) un.set(u); FQ(u,un) c.mw(u); c.run(); } /* 태우면 지는 고리는 보통 글자로 본다 */
  Q4 un; for(int s=0;s<N;s++) if(!c.W.has(s)&&!c.L.has(s)) un.set(s); bool any=false; FQ(u,un) any=true;
  if(any){ static unordered_map<Q4,pair<Q4,Q4>,Hh> cache; auto ci=cache.find(un); if(ci==cache.end()){ Sm S; S.out.resize(N); int k=0; for(auto&w:WD) if(un.has(w.t)){ bool z=false; for(int x:w.s) if(un.has(x)) z=true; if(!z) continue; if(k>=64){ S.over=true; break; } for(int x:w.s) if(un.has(x)) S.out[x].push_back({k,w.t}); k++; } Q4 a,b; if(S.over) big++; else FQ(u,un){ S.over=false; S.n=0; bool v=S.f(u,0); if(S.over){ big++; continue; } (v?a:b).set(u); } ci=cache.emplace(un,make_pair(a,b)).first; } for(int i=0;i<4;i++){ c.W.w[i]|=ci->second.first.w[i]; c.L.w[i]|=ci->second.second.w[i]; } }
  return memo[D].emplace(B,R{c.W,c.L}).first->second; }
int main(int a,char**v){ int D=atoi(v[1]); cin>>N>>M; vector<int> cnt(256,0); for(int g=0;g<M;g++){ int n; cin>>n; vector<int> s(n); for(int&x:s) cin>>x; int t,c; cin>>t>>c; if(n==1&&s[0]==t){ cnt[t]+=c; continue; } if(true) for(int i=0;i<c;i++) WD.push_back({s,t}); for(int x:s) if(x!=t){ Ex[x].set(t); Et[t].set(x); } } for(int i=0;i<N;i++) if(cnt[i]&1) LV.set(i); int Q; cin>>Q; vector<string> nm(N,""); while(Q--){ int y; string s; cin>>y>>s; nm[y]=s; }
  for(int d=0;d<=D;d++){ memo.assign(d+1,{}); nev=0; auto t=chrono::steady_clock::now(); R r=ev(Q4(),d); printf("%d ",d); for(int y=0;y<N;y++) if(nm[y]!="") printf("%s%c",nm[y].c_str(),r.W.has(y)?'W':r.L.has(y)?'L':'?'); printf(" %ld/%ld %.1f\n",nev,big,chrono::duration<double>(chrono::steady_clock::now()-t).count()); fflush(stdout); } }

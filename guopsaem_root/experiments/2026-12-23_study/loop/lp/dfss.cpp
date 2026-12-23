// duo.cpp — 글자 64개 이하 판의 df-pn. 보통 자리 말고 '두 판' 자리도 증명 대상으로 쓴다.
// 홀 자리 S(y): 받은 쪽 승인가. 두 판 자리: R(고리 h를 뺀 판)와 R+h.
//  D(a): V(a;R+h)=승 또는 V(a;R)=패.   E(b): V(b;R+h)=패 또는 V(b;R)=승.
//  D(a) ⇐ 모든 단어 a→b(R)에 대해 E(b;R−그 단어).  E(b) ⇐ 모든 단어 b→a에 대해 D(a;…).
//  고리 h가 남은 s: V(s)=승 ⇐ 모든 출구 x에 대해 E(x의 도착;R−x).
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32; const u32 INF=1u<<30;
static u64 sm(u64 x){ x+=0x9E3779B97F4A7C15ull; x=(x^(x>>30))*0xBF58476D1CE4E5B9ull; x=(x^(x>>27))*0x94D049BB133111EBull; return x^(x>>31); }
int S,E; u64 src[2048]; int to[2048],cnt[2048],cap_[2048]; vector<int> outE[64],inE[64]; u64 Mx[64],Mt[64]; int cst[64][64]; int hloop[64]; // 전용 고리 묶음
int DUO=1,STAT=1,GSON=0; double tend; bool stopf; u64 nodes=0,snodes=0,dnodes=0,stat_[4];
static double now(){ timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+t.tv_nsec*1e-9; }
#define FB(x,b) for(u64 _v=(b);_v;_v&=_v-1) for(int x=__builtin_ctzll(_v),_o=1;_o;_o=0)
inline void sub(int g){ if(--cnt[g]==0) FB(s,src[g]) if(--cst[s][to[g]]==0){ Mx[s]&=~(1ull<<to[g]); Mt[to[g]]&=~(1ull<<s); } }
inline void add(int g){ if(cnt[g]++==0) FB(s,src[g]) if(cst[s][to[g]]++==0){ Mx[s]|=1ull<<to[g]; Mt[to[g]]|=1ull<<s; } }
u64 ALL; struct Cl{ u64 W,D; };
inline void clo(Cl&c,u64 GS,int unk){ u64 U=unk>=0?1ull<<unk:0; u64 W=GS&~U,D=0; u64 q=0; FB(s,ALL&~W&~U) if(!(Mx[s]&~W)) q|=1ull<<s; D=q; 
  while(q){ int d=__builtin_ctzll(q); q&=q-1; u64 n=Mt[d]&~W&~D&~U; W|=n; u64 pr=0; FB(s,n) pr|=Mt[s]; pr&=~W&~D&~U; FB(s,pr) if(!(Mx[s]&~W)){ D|=1ull<<s; q|=1ull<<s; } } c.W=W; c.D=D; }
inline u64 reachm(u64 st,u64 C){ u64 R=st,q=st; while(q){ int s=__builtin_ctzll(q); q&=q-1; u64 n=Mx[s]&~C&~R; R|=n; q|=n; } return R; }
// (고침) a자리로 s에 오는 것도 이어서 본다. 그 자리의 출구까지 새지 않아야 귀납이 선다.
// 새는가: b자리들 B에서 시작, a자리 A에서 시작 (상수 C 제외). 고리 h는 판에서 빠져 있다고 본다(Mx[s]의 s비트 무시)
inline bool leakf(u64 A,u64 B,u64 C,int s){ u64 sb=1ull<<s; if(B&sb) return true; u64 qa=A,qb=B; while(qa|qb){ if(qb){ int b=__builtin_ctzll(qb); qb&=qb-1; u64 n=Mx[b]&~C&~A; A|=n; qa|=n; } else { int a=__builtin_ctzll(qa); qa&=qa-1; u64 t=Mx[a]&~C; if(a==s) t&=~sb; if(t&sb) return true; u64 n=t&~B; B|=n; qb|=n; } } return false; }
inline bool priv(int s,u64 R,u64 C){ int h=hloop[s]; if(h<0||cnt[h]!=1) return false; if((src[h]&R&~C)!=(1ull<<s)&&(src[h]&R&~C&~(1ull<<s))) return false; return cst[s][s]==1; }
u64 strat(Cl&c,int y){ u64 GS=0; clo(c,0,-1); if(!GSON) return 0; bool ch=true; while(ch){ ch=false; if((c.W|c.D)>>y&1) return GS; u64 R=reachm(1ull<<y,c.W|c.D); FB(s,R&~(c.W|c.D)&~GS) if(priv(s,R,c.W|c.D)){ Cl k; clo(k,GS,s); u64 C=k.W|k.D; if(!leakf(0,Mx[s]&~(1ull<<s)&~C,C,s)){ GS|=1ull<<s; clo(c,GS,-1); ch=true; break; } } } return GS; }
struct Ent{ u64 k; u32 p,d; }; vector<Ent> T; u64 Tm; u64 tn=0; Ent* tg(u64 k){ for(u64 i=k&Tm;;i=(i+1)&Tm){ if(T[i].k==k) return &T[i]; if(!T[i].k) return nullptr; } } void tp_(u64 k,u32 p,u32 d){ for(u64 i=k&Tm;;i=(i+1)&Tm){ if(T[i].k==k){ T[i].p=p;T[i].d=d; return; } if(!T[i].k){ if(tn*10>T.size()*8){ stopf=true; return; } T[i]={k,p,d}; tn++; return; } } }
u64 ZG[2048][16];
int CAP=1;
// 단어 묶음의 남은 수는 '앞으로 쓸 수 있는 최대 횟수'까지만 구별한다: 도착 글자의 남은 출구 수+1, 출발 글자에 들어올 수 있는 횟수.
inline u64 rowkey(u64 R,u64 W,int y,int sx=-1){ static int oc[64],ic[64]; if(CAP){ FB(s,R){ oc[s]=1; ic[s]=(s==y); } FB(s,R) for(int g:outE[s]) if(cnt[g]&&!(W>>to[g]&1)){ int t=to[g]; oc[s]+=cnt[g]; if(R>>t&1&&(src[g]&R&(0-(src[g]&R)))==(1ull<<s)) ic[t]+=cnt[g]; } if(sx>=0&&(R>>sx&1)){ oc[sx]++; ic[sx]++; } }
  u64 k=0; FB(s,R) for(int g:outE[s]) if(cnt[g]&&!(W>>to[g]&1)){ int c=cnt[g]; if(CAP&&c>1){ int t=to[g]; if(R>>t&1) c=min(c,oc[t]); else c=1; int v=0; FB(q,src[g]&R) v+=ic[q]; c=min(c,max(v,1)); } k^=sm(ZG[g][min(c,15)]+s); } return k; }
// kind 0: S(y)  1: D(y)  2: E(y)  3: copyD(y)  4: copyE(y) ; h: 고리의 글자 s (판에서 빠져 있음)
struct Nd{ int k,y,s; };
// 정적 평가: 1 참, 0 거짓, -1 모름 ; key
int stat(const Nd&n,u64&key,int&mob){ nodes++; if(n.k==0){ Cl c; strat(c,n.y); if(c.W>>n.y&1) return 1; if(c.D>>n.y&1) return 0; u64 C=c.W|c.D; u64 R=reachm(1ull<<n.y,C); if(STAT&&priv(n.y,R,C)){ Cl k; clo(k,0,n.y); u64 K=k.W|k.D; if(!leakf(0,Mx[n.y]&~(1ull<<n.y)&~K,K,n.y)){ stat_[0]++; return 1; } }
    key=sm(rowkey(R,c.W,n.y)+n.y*5+0); mob=__builtin_popcountll(Mx[n.y]&~c.W); return -1; }
  // 두 판: 양쪽에서 같은 닫힘(s 미정)
  Cl k; clo(k,0,n.s); u64 K=k.W|k.D; if(n.y!=n.s&&K>>n.y&1){ stat_[1]++; return 1; } bool aRole=n.k==1||n.k==3; if(n.k==1&&n.y==n.s) { } 
  u64 yb=1ull<<n.y; bool lk; if(n.y==n.s&&n.k==3){ lk=leakf(0,Mx[n.y]&~yb&~K,K,n.s); } else lk=aRole?leakf(yb,0,K,n.s):leakf(0,yb,K,n.s); if(!lk){ stat_[2]++; return 1; }
  u64 R=reachm(yb,K); key=sm(rowkey(R,k.W,n.y,n.s)+n.y*5+n.k+977*(n.s+1)); mob=__builtin_popcountll(Mx[n.y]&~k.W); return -1; }
struct Ch{ Nd n; int g; int addh; bool neg; u64 key; u32 p,d; }; // addh: 1이면 판에 h를 넣고, 2면 h를 뺀다 ; neg: 참 거짓 뒤집기
inline void doo(const Ch&c,int s){ if(c.g>=0) sub(c.g); if(c.addh==1) add(hloop[s]); } inline void und(const Ch&c,int s){ if(c.addh==1) sub(hloop[s]); if(c.g>=0) add(c.g); }
void gen(const Nd&n,vector<Ch>&c){ c.clear(); if(n.k==0){ for(int g:outE[n.y]) if(cnt[g]) c.push_back({{0,to[g],-1},g,0,true,0,1,1}); int h=hloop[n.y]; if(DUO&&h>=0&&cnt[h]==1&&cst[n.y][n.y]==1&&src[h]==(1ull<<n.y)) c.push_back({{3,n.y,n.y},h,0,false,0,1,1}); return; }
  if(n.k==1){ c.push_back({{0,n.y,n.s},-1,1,false,0,1,1}); c.push_back({{0,n.y,n.s},-1,0,true,0,1,1}); c.push_back({{3,n.y,n.s},-1,0,false,0,1,1}); return; }
  if(n.k==2){ c.push_back({{0,n.y,n.s},-1,1,true,0,1,1}); c.push_back({{0,n.y,n.s},-1,0,false,0,1,1}); if(n.y!=n.s) c.push_back({{4,n.y,n.s},-1,0,false,0,1,1}); return; }
  for(int g:outE[n.y]) if(cnt[g]) c.push_back({{n.k==3?2:1,to[g],n.s},g,0,false,0,1,1}); }
u32 cadd(u32 a,u32 b){ return min<u64>(INF,(u64)a+b); }
void mid(const Nd&n,u64 key,u32 tp,u32 td,u32&rp,u32&rd,int dep){ (n.k?dnodes:snodes)++; if((snodes+dnodes)%256==0&&now()>tend) stopf=true; vector<Ch> c; gen(n,c); bool AND=n.k>=3; size_t j=0; Cl cc; if(n.k==0) clo(cc,0,-1);
  for(size_t i=0;i<c.size();i++){ Ch x=c[i]; if(n.k==0&&x.neg&&(cc.W>>to[x.g]&1)&&!(to[x.g]==n.y)) { continue; } // 상수 승으로 가는 수는 진다
    doo(x,n.s); int mob=1; int v=stat(x.n,x.key,mob); if(v>=0){ if(x.neg) v=!v; x.p=v?0:INF; x.d=v?INF:0; x.key=0; } else { Ent*e=tg(x.key); if(e){ x.p=e->p;x.d=e->d; } else { x.p=1; x.d=max(1,mob); if(x.n.k){ x.p=x.n.k==1||x.n.k==2?2:mob; x.d=x.n.k>=3?2:3; } } if(x.neg) swap(x.p,x.d); } und(x,n.s);
    if(AND?(x.p==INF):(x.p==0)){ rp=AND?INF:0; rd=AND?0:INF; tp_(key,rp,rd); return; } if(AND?(x.p==0):(x.p==INF)) continue; bool dup=false; for(size_t q=0;q<j;q++) if(c[q].key==x.key&&c[q].neg==x.neg){dup=true;break;} if(!dup) c[j++]=x; }
  c.resize(j); if(c.empty()){ rp=AND?0:INF; rd=AND?INF:0; tp_(key,rp,rd); return; }
  while(true){ u32 b1=INF,b2=INF; u64 sum=0; int bi=0; for(size_t i=0;i<c.size();i++){ u32 a=AND?c[i].d:c[i].p, b=AND?c[i].p:c[i].d; if(a<b1){ b2=b1;b1=a;bi=i; } else b2=min(b2,a); sum+=b; if(b>=INF) sum=INF; } u32 s1=min<u64>(sum,INF); 
    // 닫힌 자식 처리
    bool win=false; size_t k=0; for(size_t i=0;i<c.size();i++){ u32 a=AND?c[i].d:c[i].p; if(a==0) win=true; if(a<INF) c[k++]=c[i]; } if(win){ rp=AND?INF:0; rd=AND?0:INF; tp_(key,rp,rd); return; } if(k<c.size()){ c.resize(k); if(c.empty()){ rp=AND?0:INF; rd=AND?INF:0; tp_(key,rp,rd); return; } continue; }
    u32 P=AND?s1:b1, D=AND?b1:s1; if(P>=INF) P=INF-1; if(D>=INF) D=INF-1; if(P>=tp||D>=td||stopf){ rp=P; rd=D; tp_(key,P,D); return; }
    u32 t1=AND?td:tp, t2=AND?tp:td; u32 ca=min<u32>(t1,b2>=INF?INF:(u32)min<u64>(INF,b2+b2/4+1)); Ch&x=c[bi]; u32 cb=t2>=INF?INF:cadd(t2-s1,AND?x.p:x.d); // ca: 고르는 쪽 한계, cb: 합 쪽 한계
    u32 ptp=AND?cb:ca, ptd=AND?ca:cb; if(x.neg) swap(ptp,ptd); u32 a,b; doo(x,n.s); mid(x.n,x.key,ptp,ptd,a,b,dep+1); und(x,n.s); if(x.neg) swap(a,b); x.p=a; x.d=b; for(size_t i=0;i<c.size();i++) if((int)i!=bi&&c[i].key){ Ent*e=tg(c[i].key); if(e){ c[i].p=e->p;c[i].d=e->d; if(c[i].neg) swap(c[i].p,c[i].d); } } } }
int solve(int y,double secs){ tend=now()+secs; stopf=false; nodes=snodes=dnodes=0; memset(stat_,0,sizeof stat_); u64 k; int m; Nd n{0,y,-1}; int v=stat(n,k,m); if(v>=0) return v; u32 p,d; mid(n,k,INF,INF,p,d,0); return p==0?1:d==0?0:-1; }
void setup(){ for(int s=0;s<64;s++){ outE[s].clear(); inE[s].clear(); Mx[s]=Mt[s]=0; hloop[s]=-1; for(int t=0;t<64;t++) cst[s][t]=0; } for(int g=0;g<E;g++){ int c=cnt[g]; cnt[g]=0; FB(s,src[g]) outE[s].push_back(g); inE[to[g]].push_back(g); if(src[g]==1ull<<to[g]) hloop[to[g]]=g; for(int i=0;i<c;i++) add(g); } ALL=S==64?~0ull:(1ull<<S)-1; }
void clearT(size_t n){ T.assign(n,{0,0,0}); Tm=n-1; tn=0; }

// ---- 예상 순서 깊이우선. 예상: 면=패, 고리 남은 글자=승 으로 놓은 닫힘. 예상은 순서에만 쓴다.
int MY=0; u64 cntN[64]; u64 dn=0,wrong=0,dhit=0; int maxd=0;
inline void pcl(Cl&c,int y){ u64 GS=0; FB(s,ALL) if(hloop[s]>=0&&cnt[hloop[s]]==1) GS|=1ull<<s; u64 F=1ull<<MY; u64 W=GS&~F,D=F,q=F; FB(s,ALL&~W&~D) if(!(Mx[s]&~W)){ D|=1ull<<s; q|=1ull<<s; } while(q){ int d=__builtin_ctzll(q); q&=q-1; u64 n=Mt[d]&~W&~D; W|=n; u64 pr=0; FB(s,n) pr|=Mt[s]; pr&=~W&~D; FB(s,pr) if(!(Mx[s]&~W)){ D|=1ull<<s; q|=1ull<<s; } } c.W=W; c.D=D; }
unordered_map<u64,char> H; map<pair<int,int>,array<long,6>> ST;
int dfs(int y,int dep){ dn++; maxd=max(maxd,dep); if((dn&255)==0&&now()>tend){ stopf=true; return -1; } Cl c; clo(c,0,-1); if(c.W>>y&1) return 1; if(c.D>>y&1) return 0; u64 C=c.W|c.D,R=reachm(1ull<<y,C); if(STAT&&priv(y,R,C)){ Cl k; clo(k,0,y); u64 K=k.W|k.D; if(!leakf(0,Mx[y]&~(1ull<<y)&~K,K,y)) return 1; }
  u64 key=sm(rowkey(R,c.W,y)+y*5); auto it=H.find(key); if(it!=H.end()){ dhit++; return it->second; }
  Cl p; pcl(p,y); struct M{ int g; int o; }; M m[64]; int n=0; for(int g:outE[y]) if(cnt[g]&&!((c.W>>to[g]&1)&&to[g]!=y)){ int t=to[g]; int o; if(t==y){ bool alt=false; for(int h:outE[y]) if(cnt[h]&&to[h]!=y&&(p.D>>to[h]&1)) alt=true; o=alt?3:1; } else if(t==MY) o=0; else o=p.D>>t&1?1:p.W>>t&1?4:2; if(n<64) m[n++]={g,o}; }
  stable_sort(m,m+n,[](const M&a,const M&b){return a.o<b.o;}); int r=0; for(int i=0;i<n;i++){ sub(m[i].g); int v=dfs(to[m[i].g],dep+1); add(m[i].g); if(stopf) return -1; if(v==0){ if(i) wrong++; r=1; break; } } H[key]=r; { int f=0; for(int g:outE[MY]) f+=cnt[g]; ST[{f,y}][(p.W>>y&1?0:p.D>>y&1?1:2)*2+r]++; } return r; }
int main(int a,char**v){ for(int g=0;g<2048;g++) for(int c=0;c<16;c++) ZG[g][c]=sm(g*16+c+12345);
  if(string(v[1])=="test"){ mt19937 R(atoi(v[2])); double end=now()+atof(v[3]); long n=0,bad=0; vector<int8_t> mem; while(now()<end){ S=3+R()%4; E=0; for(int s=0;s<S;s++) if(R()%2){ src[E]=1ull<<s; to[E]=s; cnt[E++]=1; } int ex=4+R()%8; for(int i=0;i<ex;i++){ int x=R()%S,y=R()%S; if(x==y&&R()%4) continue; u64 m=1ull<<x; if(R()%5==0) m|=1ull<<(R()%S); bool f=false; for(int g=0;g<E;g++) if(src[g]==m&&to[g]==y){ cnt[g]++; f=true; break; } if(!f){ src[E]=m; to[E]=y; cnt[E++]=1; } }
      setup(); H.clear(); vector<int> gs; for(int g=0;g<E;g++) for(int i=0;i<cnt[g];i++) gs.push_back(g); int K=gs.size(); if(K>15) continue; mem.assign((size_t)S<<K,-1); function<bool(int,int)> f=[&](int y,int m)->bool{ int8_t&r=mem[((size_t)y<<K)|m]; if(r>=0) return r; r=0; for(int i=0;i<K;i++) if(m>>i&1&&src[gs[i]]>>y&1&&!f(to[gs[i]],m&~(1<<i))){ r=1; break; } return r; };
      tend=now()+9; for(int y=0;y<S;y++){ n++; bad+=dfs(y,0)!=(int)f(y,(1<<K)-1); } } printf("대조 %ld 틀림 %ld\n",n,bad); return 0; }
  MY=atoi(v[1]); if(scanf("%d %d",&S,&E)!=2) return 1; for(int g=0;g<E;g++){ int k; scanf("%d",&k); src[g]=0; while(k--){ int s; scanf("%d",&s); src[g]|=1ull<<s; } scanf("%d %d",&to[g],&cnt[g]); } setup(); double secs; int y,np; while(scanf("%lf %d %d",&secs,&y,&np)==3){ vector<int> pr(np); for(int&x:pr){ scanf("%d",&x); sub(x); } double t0=now(); tend=t0+secs; stopf=false; dn=wrong=dhit=0; maxd=0; int r=dfs(y,0); printf("%s %.2f초 노드 %.2fM 적중 %.2fM 첫수 빗나감 %.3fM 깊이 %d 표 %.1fM\n",r<0?"?":r?"W":"L",now()-t0,dn/1e6,dhit/1e6,wrong/1e6,maxd,H.size()/1e6); fflush(stdout); for(int x:pr) add(x); if(H.size()>60000000) H.clear(); } vector<pair<long,pair<int,int>>> o; for(auto&q:ST){ long t=0; for(long v:q.second) t+=v; o.push_back({t,q.first}); } sort(o.rbegin(),o.rend()); for(int i=0;i<70&&i<(int)o.size();i++){ auto&q=ST[o[i].second]; fprintf(stderr,"%d %d %ld %ld %ld %ld %ld %ld\n",o[i].second.first,o[i].second.second,q[0],q[1],q[2],q[3],q[4],q[5]); } }

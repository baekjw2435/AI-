// core.cpp - faster box solver (df-pn with generalised proofs).  Same line protocol as box14/rep4.
// New against rep4: bit-parallel incremental closure with journal, watched-literal box lists scanned with AVX-512, child lists cached in the table,
// loop-parity rule (LEMMA=2), learned value guess (per syllable, linear in the used words) for the first pn/dn, noise seeds for restarts.
// args: secs maxTT(M) scan(ignored) LEMMA(0/1/2)  ; options through "-20 name value" lines
#include <bits/stdc++.h>
#include <immintrin.h>
#include <time.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
using namespace std; typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef uint64_t u64;
static double now(){timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static u64 sm64(u64 x){ x+=0x9E3779B97F4A7C15ull; x=(x^(x>>30))*0xBF58476D1CE4E5B9ull; x=(x^(x>>27))*0x94D049BB133111EBull; return x^(x>>31); }
int HOLE=-1; const unsigned UNK=1u<<29; // 모르는 자리: 이 글자를 받는 쪽의 승패는 주장하지 않는다
int S,E; vector<vector<int>> src,outE,inE; vector<int> to; vector<u8> cap_,fr,al; 
u64 nodes=0,hits=0,scans=0,lookups=0,fulls=0,nstore=0,redo=0,mism=0,evals=0,reent=0; int CHK=0,LEMMA=2; int NR=0,EVF=0; bool NOSUB=false; struct Ply{ int l,e; Ply(int p){ l=LEMMA; e=EVF; if(p<NR){ LEMMA=0; EVF=p+1<NR?3:1; } else EVF=0; } ~Ply(){ LEMMA=l; EVF=e; } }; struct NoSub{ bool o; NoSub(int d){ o=NOSUB; NOSUB=d+1<NR; } ~NoSub(){ NOSUB=o; } }; double tend; bool stopf=false; size_t MAXTT=16000000;
struct C{u16 g; u8 lb,ub;}; const u8 UI=255; struct Box{u32 off; u16 n; u8 res; u8 dead;}; vector<float> act; vector<u8> pin; vector<u8> DS; int leafDS=0; float AINC=1; 
// 조건 저장소: 앞쪽은 실은 묶음(공유 메모리)을 그대로 비추고, 뒤쪽 b0부터가 제 것이다. 묶음을 일꾼마다 베끼지 않는다
struct Pool{ C*p=nullptr; size_t n=0,b0=0; static const size_t OWN=1200000000ull; Pool(){ void*m=mmap(0,OWN*4,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS|MAP_NORESERVE,-1,0); if(m==MAP_FAILED){ perror("pool"); exit(9); } p=(C*)m; }
  void share(int fd,size_t bytes){ if(n){ fprintf(stderr,"pool in use\n"); exit(9); } munmap(p,OWN*4); size_t f=(bytes+4095)/4096*4096; char*m=(char*)mmap(0,f+OWN*4,PROT_NONE,MAP_PRIVATE|MAP_ANONYMOUS|MAP_NORESERVE,-1,0); if(m==MAP_FAILED||mmap(m,bytes,PROT_READ,MAP_SHARED|MAP_FIXED,fd,0)==MAP_FAILED||mmap(m+f,OWN*4,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS|MAP_NORESERVE|MAP_FIXED,-1,0)==MAP_FAILED){ perror("pool share"); exit(9); } p=(C*)(m+64); n=b0=(f-64)/4; }
  size_t size()const{return n;} size_t own()const{return n-b0;} C&operator[](size_t i){return p[i];} void push_back(C c){p[n++]=c;} C*begin(){return p;} C*end(){return p+n;} template<class I> void insert(C*,I a,I b){ for(;a!=b;++a) p[n++]=*a; }
  void resize(size_t o){ size_t a=((size_t)(p+o)+4095)&~4095ull,e=(size_t)(p+n)&~4095ull; if(e>a) madvise((void*)a,e-a,MADV_DONTNEED); n=o; } } pool;  vector<Box> boxes; vector<int> BY; vector<vector<pair<int,int>>> KD;
struct WL{ vector<u32> w,id; int K=0; size_t built=0; vector<u16> pg; vector<u8> gk; vector<u64> vb; }; /* vb: blocks of 512 boxes, K groups, 2 x 8 words: violated if unused / if used */ vector<WL> LB[2];
const u32 INF=1u<<30; struct V{u32 p,d;int box;};
vector<int> usedL,uat;
inline void dec(int g){ if(fr[g]==cap_[g]){uat[g]=usedL.size();usedL.push_back(g);} fr[g]--; } inline void inc(int g){ fr[g]++; if(fr[g]==cap_[g]){ int i=uat[g]; int h=usedL.back(); usedL[i]=h; uat[h]=i; usedL.pop_back(); } }
// ---------------- box lists
inline int viol(const Box&b){ if(b.dead) return 0; const C*c=&pool[b.off]; for(int i=0;i<b.n;i++) if(fr[c[i].g]<c[i].lb||fr[c[i].g]>c[i].ub) return i; return -1; }
inline bool ok(const Box&b){ return viol(b)<0; }
inline u32 pk(const C&c){ return c.g|(u32)c.lb<<16|(u32)c.ub<<24; }
void wlbits(WL&L,size_t i){ size_t b=i>>9; size_t need=(b+1)*L.K*16; if(L.vb.size()<need) L.vb.resize(need,0); u64*p=&L.vb[b*L.K*16]; const Box&B=boxes[L.id[i]]; for(int j=0;j<B.n;j++){ const C&c=pool[B.off+j]; int k=L.gk[c.g]; if(k==255) continue; if(c.ub<cap_[c.g]) p[k*16+(i>>6&7)]|=1ull<<(i&63); if(c.lb==cap_[c.g]) p[k*16+8+(i>>6&7)]|=1ull<<(i&63); } }
float usedRate(int g); const int KB=64;
int KB2=64; void wlbuild(WL&L,int KB=64){ L.built=L.w.size(); L.gk.assign(E,255); vector<float> sc(E,0); for(u32 id:L.id){ const Box&B=boxes[id]; for(int j=0;j<B.n;j++){ const C&c=pool[B.off+j]; if(c.ub<cap_[c.g]) sc[c.g]+=1-usedRate(c.g); if(c.lb==cap_[c.g]) sc[c.g]+=usedRate(c.g); } } vector<int> o(E); iota(o.begin(),o.end(),0); int K=min(KB,E); partial_sort(o.begin(),o.begin()+K,o.end(),[&](int a,int b){return sc[a]>sc[b];}); while(K>0&&sc[o[K-1]]<=0) K--; K=max(K,1); L.K=K; L.pg.assign(o.begin(),o.begin()+K); for(int k=0;k<K;k++) L.gk[o[k]]=k; L.vb.clear(); for(size_t i=0;i<L.id.size();i++) wlbits(L,i); }
void wlpush(WL&L,u32 w,u32 id,int KB=64){ L.w.push_back(w); L.id.push_back(id); size_t n=L.w.size(); if(n>=96&&n>=2*L.built) wlbuild(L,KB); else if(L.built) wlbits(L,n-1); }
template<class F> bool wlscan(WL&L,size_t from,F f){ // calls f(i) for possible matches; f returns true to stop
  size_t n=L.w.size(); if(from>=n) return false; const u8*FR=fr.data();
  if(L.built&&n-from>=80){ static int of[256]; int K=L.K; for(int k=0;k<K;k++) of[k]=k*16+(FR[L.pg[k]]<cap_[L.pg[k]]?8:0); size_t b0=from>>9; for(size_t b=b0;b<<9<n;b++){ const u64*p=&L.vb[b*K*16]; __m512i a=_mm512_setzero_si512(); int k=0; bool full=false; while(k<K){ int e=min(K,k+16); for(;k<e;k++) a=_mm512_or_si512(a,_mm512_loadu_si512(p+of[k])); if(_mm512_cmpneq_epi64_mask(a,_mm512_set1_epi64(-1))==0){full=true;break;} } if(full) continue; alignas(64) u64 r[8]; _mm512_store_si512(r,a); for(int q=0;q<8;q++){ u64 m=~r[q]; size_t base=(b<<9)+q*64; if(base>=n) break; if(n-base<64) m&=(1ull<<(n-base))-1; if(base<from){ if(from-base>=64) continue; m&=~0ull<<(from-base); } while(m){ size_t i=base+__builtin_ctzll(m); m&=m-1; u32 w=L.w[i]; int f0=FR[w&0xffff]; if(f0<(int)(w>>16&0xff)||f0>(int)(w>>24)) continue; if(f(i)) return true; } } } return false; }
  const __m512i ff=_mm512_set1_epi32(0xff); u32*W=L.w.data(); for(size_t i=from;i<n;i+=16){ __mmask16 m=n-i>=16?0xffff:(__mmask16)((1u<<(n-i))-1); __m512i w=_mm512_maskz_loadu_epi32(m,W+i); __m512i g=_mm512_and_epi32(w,_mm512_set1_epi32(0xffff)); __m512i f0=_mm512_and_epi32(_mm512_mask_i32gather_epi32(_mm512_setzero_si512(),m,g,FR,1),ff);
    __mmask16 k=_mm512_mask_cmpge_epu32_mask(m,f0,_mm512_and_epi32(_mm512_srli_epi32(w,16),ff)); k=_mm512_mask_cmple_epu32_mask(k,f0,_mm512_srli_epi32(w,24)); while(k){ int j=__builtin_ctz(k); k&=k-1; if(f(i+j)) return true; } } return false; }
// scans list from index 'from'; small: smallest matching box, otherwise first match (newest first is not kept)
template<bool SMALL> int probe(int r,int y,size_t fromid=0,int lim=1<<30){ WL&L=LB[r][y]; if(L.id.empty()||L.id.back()<fromid) return -1; size_t from=fromid?lower_bound(L.id.begin(),L.id.end(),(u32)fromid)-L.id.begin():0; int best=-1,bn=lim; scans+=L.w.size()-min(from,L.w.size()); wlscan(L,from,[&](size_t i){ u32 id=L.id[i]; const Box&b=boxes[id]; if(SMALL&&b.n>=bn) return false; fulls++; int v=viol(b); if(v>=0){ L.w[i]=pk(pool[b.off+v]); return false; } best=id; bn=b.n; return !SMALL; }); if(best>=0) act[best]+=AINC; return best; }
// 실은 묶음: 따로 두고 버리지 않는다. 여기서 맞으면 평소 목록에도 넣는다
vector<WL> LL[2]; int LIBU=0; u64 lprobe=0,lhit=0;
int libprobe(int r,int y,size_t fromid=0){ if(LL[r].empty()) return -1; WL&L=LL[r][y]; if(L.id.empty()||L.id.back()<fromid) return -1; lprobe++; size_t from=fromid?lower_bound(L.id.begin(),L.id.end(),(u32)fromid)-L.id.begin():0; int best=-1; wlscan(L,from,[&](size_t i){ const Box&b=boxes[L.id[i]]; int v=viol(b); if(v>=0){ L.w[i]=pk(pool[b.off+v]); return false; } best=L.id[i]; return true; });
  if(best>=0){ lhit++; Box b=boxes[best]; auto kd=KD[best]; int id=boxes.size(); boxes.push_back(b); act.push_back(AINC*1.5f); pin.push_back(0); DS.push_back(DS[best]); KD.push_back(kd); BY.push_back(y); wlpush(LB[r][y],b.n?pk(pool[b.off]):0xff000000u,id); best=id; } return best; } // 맞은 상자는 새 번호로 평소 목록에도 넣는다(번호 차례를 지킨다)
inline int find(int y){ lookups++; int b=probe<false>(0,y); if(b<0) b=probe<false>(1,y); if(b<0&&LIBU){ b=libprobe(0,y); if(b<0) b=libprobe(1,y); } if(b>=0) hits++; return b; }
inline int findRes(int y,int r,int lim=1<<30){ return probe<true>(r,y,0,lim); }
// ---------------- learned value guess
float rate(int y); float LR=1.5f,PC=15,PN=0; int LEARN=1; vector<float> LWt,bias; vector<float> wn,ln_; u64 seed=1; u64 lcnt=0,lgood=0;
inline float logit(int y){ float s=bias[y]; const float*w=&LWt[(size_t)y*E]; for(int g:usedL) s+=w[g]; return s; }
u64 gn[2]={0,0},gg[2]={0,0}; bool inMid=false; void learn(int y,int res){ if(inMid){ gn[res]++; gg[res]+=(rate(y)>0.5f)==(res==1); inMid=false; } wn[y]+=res; ln_[y]+=1-res; if(!LEARN) return; float z=logit(y),p=1/(1+expf(-z)); lcnt++; lgood+=(p>0.5f)==(res==1); float d=LR*((res?1.f:0.f)-p); float*w=&LWt[(size_t)y*E]; bias[y]+=d; float e=d/sqrtf(1+usedL.size()); for(int g:usedL) w[g]+=e; }
float rate(int y){ if(LEARN){ float z=logit(y); if(z>8) z=8; if(z<-8) z=-8; return 1/(1+expf(-z)); } return (wn[y]+1)/(wn[y]+ln_[y]+2); }
// ---------------- how often a count occurs among solved positions: cost of an interval = -log P(count inside)
vector<array<float,4>> uh; float uN=1; int WC=1; // uh[g][k]: positions with exactly k words of g used (k=3: 3 or more)
inline float ic(int g,int lb,int ub){ int cap=cap_[g]; if(ub>cap) ub=cap; if(lb<0) lb=0; float bad=0; auto&h=uh[g]; float z=uN; for(int k=1;k<4;k++) z-=h[k]; // k used -> count cap-k
  for(int k=0;k<4&&k<=cap;k++){ int c=cap-k; if(k==3&&cap>3){ if(lb>0) bad+=h[3]; } else if(c<lb||c>ub) bad+=k?h[k]:z; } float p=(uN-bad+0.5f)/(uN+1); return -logf(p)+0.02f; }
float usedRate(int g){ return (uh[g][1]+uh[g][2]+uh[g][3])/uN; }
void useStat(){ uN+=1; for(int g:usedL){ int k=cap_[g]-fr[g]; uh[g][k>3?3:k]+=1; } if(uN>40000){ uN/=2; for(auto&h:uh) for(float&x:h) x/=2; } }
// ---------------- building boxes
vector<pair<int,int>> CM; 
struct M{ vector<C> v; vector<int> at; void init(){at.assign(E,-1);v.clear();} void clear(){for(auto&c:v)at[c.g]=-1;v.clear();}
  void add(u32 g,int lb,int ub){ if(ub>=cap_[g]) ub=UI; if(lb<=0&&ub==UI) return; int i=at[g]; if(i<0){at[g]=v.size();v.push_back({(u16)g,(u8)max(lb,0),(u8)ub});} else {v[i].lb=max<int>(v[i].lb,lb);v[i].ub=min<int>(v[i].ub,ub);} }
  void child(const Box&b,int g){ for(int i=0;i<b.n;i++){C c=pool[b.off+i]; if((int)c.g==g){ add(g,c.lb?c.lb+1:0,c.ub==UI?UI:c.ub+1); } else add(c.g,c.lb,c.ub);} }
  int cost(const Box&b,int g){ int s=0; for(int i=0;i<b.n;i++){C c=pool[b.off+i]; int j=at[c.g]; if(j<0) s++; else if(c.lb>v[j].lb||c.ub<v[j].ub) s++; } return s; }
  float mcost(const Box&b,int g){ float s=0; for(int i=0;i<b.n;i++){C c=pool[b.off+i]; int l=c.lb,u=c.ub==UI?255:c.ub; if((int)c.g==g){ l=l?l+1:0; if(u<255) u++; } int j=at[c.g]; if(u>=cap_[c.g]) u=255; if(j<0){ if(l>0||u<255) s+=ic(c.g,l,u); } else { int l2=max<int>(l,v[j].lb),u2=min<int>(u,v[j].ub); if(l2!=v[j].lb||u2!=v[j].ub) s+=ic(c.g,l2,u2)-ic(c.g,v[j].lb,v[j].ub); } } return s; }
  float total(){ float s=0; for(auto&c:v) s+=ic(c.g,c.lb,c.ub); return s; }
  int store(int y,int res){ nstore++; useStat(); Box b; b.off=pool.size(); b.n=v.size(); b.res=res; b.dead=0; pool.insert(pool.end(),v.begin(),v.end()); stable_partition(pool.begin()+b.off,pool.end(),[](const C&c){return c.ub!=UI;}); int id=boxes.size(); boxes.push_back(b); act.push_back(AINC*0.5f); pin.push_back(0); { int m=255; for(auto&k:CM) m=min<int>(m,DS[k.second]); DS.push_back(CM.empty()?leafDS:m==255?255:min(254,m+1)); } KD.push_back(CM); CM.clear(); BY.push_back(y); learn(y,res); if(!(NR>0&&KD.back().empty())) wlpush(LB[res][y],b.n?pk(pool[b.off]):0xff000000u,id); return id; }
} mg;
// best matching box at y (result r) after word g was played (fr already decremented), judged by the marginal cost on top of mg
int bestBox(int r,int y,int g,float lim,float*out=nullptr,int maxc=24){ WL&L=LB[r][y]; int best=-1; int cnt=0; float bc=lim; wlscan(L,0,[&](size_t i){ const Box&b=boxes[L.id[i]]; int v=viol(b); if(v>=0){ L.w[i]=pk(pool[b.off+v]); return false; } float c=mg.mcost(b,g); if(c<bc){bc=c;best=L.id[i];} return ++cnt>=maxc; }); if(out)*out=bc; if(best>=0) act[best]+=AINC; return best; }
// ---------------- sharing between processes
int PI_=0,PN_=1; u64 XMIN=8; struct Log{ volatile u64*h; u32*d; u64 cur; }; vector<Log> LG; const u64 LCAP=(3ull<<30)/4; u64 nexp=0,nimp=0;
void parInit(){ const char*nm=getenv("PARNAME"); if(!nm) return; PI_=atoi(getenv("PARID")); PN_=atoi(getenv("PARN")); if(getenv("XMIN")) XMIN=atoll(getenv("XMIN")); if(getenv("LIBU")) LIBU=atoi(getenv("LIBU")); if(getenv("KB2")) KB2=atoi(getenv("KB2")); for(int j=0;j<PN_;j++){ string p=string("/dev/shm/")+nm+"."+to_string(j); int fd=open(p.c_str(),O_RDWR|O_CREAT,0600); if(fd<0||ftruncate(fd,LCAP*4+64)) { perror("shm"); exit(9); } char*m=(char*)mmap(0,LCAP*4+64,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0); if(m==MAP_FAILED){ perror("mmap"); exit(9); } if(LIBU&&j==PN_-1) pool.share(fd,LCAP*4+64); close(fd); LG.push_back({(volatile u64*)m,(u32*)(m+64),0}); } }
void exportBox(int id){ if(LG.empty()) return; const Box&b=boxes[id]; if(!KD[id].empty()&&KD[id][0].first<0) return; Log&L=LG[PI_]; u64 o=L.cur; if(o+b.n+3>LCAP) return; L.d[o]=id; L.d[o+1]=BY[id]|(u32)b.res<<16; L.d[o+2]=b.n; for(int i=0;i<b.n;i++) L.d[o+3+i]=pk(pool[b.off+i]); L.cur=o+3+b.n; __atomic_store_n((u64*)L.h,L.cur,__ATOMIC_RELEASE); pin[id]=1; nexp++; }
void importAll(){ for(int j=0;j<(int)LG.size();j++) if(j!=PI_){ Log&L=LG[j]; u64 e=__atomic_load_n((u64*)L.h,__ATOMIC_ACQUIRE); bool lib=LIBU&&j==PN_-1; if(lib&&LL[0].empty()){ LL[0].resize(S); LL[1].resize(S); } while(L.cur<e){ u32*q=L.d+L.cur; int n=q[2],y=q[1]&0xffff,r=q[1]>>16&1; bool leaf=q[1]>>19&1; Box b; b.off=lib?L.cur+3:pool.size(); b.n=n; b.res=r; b.dead=0; if(!lib) for(int i=0;i<n;i++){ u32 w=q[3+i]; pool.push_back({(u16)(w&0xffff),(u8)(w>>16&0xff),(u8)(w>>24)}); } int id=boxes.size(); boxes.push_back(b); act.push_back(AINC*0.5f); pin.push_back(lib); DS.push_back(q[1]>>20&255); KD.push_back({{-1-j,(int)q[0]}}); BY.push_back(y); if(leaf&&NR>0){} else if(lib) wlpush(LL[r][y],n?pk(pool[b.off]):0xff000000u,id,KB2); else wlpush(LB[r][y],n?pk(pool[b.off]):0xff000000u,id); nimp++; L.cur+=3+n; } } }
// ---------------- closure from scratch with reasons (used only to build boxes)
vector<u8> SEALZ; // 봉인 규칙: 이 글자로 들어오는 단어가 풀이기가 아는 단어(와 정말 막은 단어)뿐이고 고리는 이 글자에서만 낼 수 있다(파이썬이 정해 준다)
inline bool sealedF(int y,int dg){ if(SEALZ.empty()||!SEALZ[y]) return false; for(int g:inE[y]){ if(src[g].size()==1&&src[g][0]==y) continue; if(g==dg){ if(fr[g]!=1) return false; continue; } if(fr[g]) return false; } return true; }
u64 nterm=0; int TERM=1; struct Norm{ vector<int> lit,lord; vector<u8> al,mk; vector<int> oc,wit,Q,why,ord,dit,dord,qi; vector<vector<u8>> R; int nR=0,t=0; int cur; bool lem; };
int norm(Norm&N,int cur){ // 0 undecided, 1 W, 2 L
  N.al.assign(fr.begin(),fr.begin()+E); N.mk.assign(S,0); N.oc.assign(S,0); N.wit.assign(S,-1); N.why.assign(E,-1); N.ord.assign(E,1<<30); N.dit.assign(S,-1); N.dord.assign(S,1<<30); N.lit.assign(S,-1); N.lord.assign(S,1<<30); N.Q.clear(); N.nR=0; N.t=0; N.cur=cur; N.lem=false; auto&al=N.al; auto&mk=N.mk; auto&oc=N.oc; auto&Q=N.Q;
  for(int g=0;g<E;g++) if(al[g]) for(int s:src[g]) oc[s]++;
  size_t h=0; auto del=[&](int g,int code){ if(!al[g]) return; al[g]=0; N.why[g]=code; N.ord[g]=N.t++; for(int s:src[g]) if(--oc[s]==0&&!mk[s]){mk[s]=2;Q.push_back(s);} };
  if(HOLE>=0) oc[HOLE]=1<<20; for(int y=0;y<S;y++) if(!oc[y]){mk[y]=2;Q.push_back(y);}
  auto run=[&](){ while(h<Q.size()){ int y=Q[h++]; if(mk[y]==2){ for(int g:inE[y]) if(al[g]) for(int s:src[g]) if(!mk[s]){mk[s]=1;N.wit[s]=g;Q.push_back(s);} } else for(int g:inE[y]) del(g,y); } };
  run(); static vector<int> B; 
  while(true){ if(mk[cur]) return mk[cur]; if((int)N.R.size()<=N.nR) N.R.emplace_back(); auto&R=N.R[N.nR]; R.assign(S,0); B.clear(); B.push_back(cur); R[cur]=1; for(size_t i=0;i<B.size();i++) for(int g:outE[B[i]]) if(al[g]&&!R[to[g]]){R[to[g]]=1;B.push_back(to[g]);}
    int it=N.nR++; bool ch=false; if(!LEMMA) break;
    // 끝 고리: 나가는 단어가 모두 자기에게 돌아오는(그리고 R 안에서 y에서만 낼 수 있는) 단어뿐이면 들어온 순간 홀짝으로 정해진다. 문의 수와 상관없다
    if(TERM) for(int y:B){ if(mk[y]) continue; int n=0; bool ok=true; for(int g:outE[y]) if(al[g]){ if(to[g]!=y){ ok=false; break; } for(int x:src[g]) if(x!=y&&R[x]) ok=false; if(!ok) break; n+=al[g]; } if(!ok||!n) continue; N.lit[y]=it; N.lord[y]=N.t; mk[y]=n&1?1:2; Q.push_back(y); ch=true; run(); if(mk[cur]) return mk[cur]; }
    if(ch) continue;
    bool HR=HOLE>=0&&R[HOLE]; if(HR&&SEALZ.empty()) break; // 모르는 자리에 닿을 수 있으면 고리 규칙(되돌아올 수 없음)을 봉인된 글자에만 쓴다
    for(int y:B){ if(mk[y]&&y!=cur) continue; if(N.dit[y]>=0) continue; int lc=0,dc=0,dg=-1; for(int g:inE[y]) if(al[g]){ bool at=false,ot=false; for(int x:src[g]) if(R[x]){ if(x==y) at=true; else ot=true; } if(at&&!ot) lc+=al[g]; else if(ot){ dc+=al[g]; dg=g; if(dc>1) break; } }
      if(!lc||dc>1||(LEMMA<2&&lc!=1)) continue; if(HR&&!sealedF(y,dc==1?dg:-1)) continue;
      if(lc&1){ if(y==cur){ if(!dc){ N.lem=true; N.dit[y]=it; N.dord[y]=N.t; return 1; } continue; } if(dc==1){ N.dit[y]=it; N.dord[y]=N.t; del(dg,-(2+y)); ch=true; run(); if(mk[cur]) return mk[cur]; } }
      else if((y==cur&&!dc)||(y!=cur&&dc==1)){ N.dit[y]=it; N.dord[y]=N.t; for(int g:inE[y]) if(al[g]){ bool at=false,ot=false; for(int x:src[g]) if(R[x]){ if(x==y) at=true; else ot=true; } if(at&&!ot) del(g,-(2+y)); } ch=true; run(); if(mk[cur]) return mk[cur]; } }
    if(!ch) break; }
  return 0; }
struct Clo{ vector<int> sm,sd,su,sy,sh; int st=0; void init(){sm.assign(S,0);sd.assign(E,0);su.assign(64,0);sy.assign(S,0);} void reset(){ st++; }
  void term(Norm&N,int y){ int it=N.lit[y]; for(int g:outE[y]){ if(!fr[g]){ mg.add(g,0,0); continue; } if(N.ord[g]<N.lord[y]){ del(N,g); continue; } mg.add(g,fr[g],fr[g]); for(int x:src[g]) if(x!=y){ unreach(N,it); break; } } }
  void mark(Norm&N,int y){ if(sm[y]==st) return; sm[y]=st; if(N.lit[y]>=0){ term(N,y); return; } if(N.mk[y]==2){ for(int g:outE[y]) if(!fr[g]) mg.add(g,0,0); else del(N,g); } else { int w=N.wit[y]; if(WC){ float bc=1e9; for(int g:outE[y]) if(fr[g]&&N.mk[to[g]]==2&&N.qi[to[g]]<N.qi[y]&&N.ord[g]==(1<<30)){ float c=ic(g,1,255)+(sm[to[g]]==st?0:0.3f); if(c<bc){bc=c;w=g;} } } mg.add(w,1,UI); mark(N,to[w]); } }
  void del(Norm&N,int g){ if(sd[g]==st) return; sd[g]=st; int c=N.why[g]; if(c>=0) mark(N,c); else if(c<=-2) door(N,-c-2); else abort(); }
  // 모르는 자리에 닿을 수 없다는 근거: R에서 나가는 단어 가운데 (R 밖으로) 모르는 자리까지 이어질 수 있는 것은 쓰였거나 지워져 있어야 한다
  void nohole(Norm&N,int it){ if((int)sh.size()<=it) sh.resize(it+64,0); if(sh[it]==st) return; sh[it]=st; auto&R=N.R[it]; vector<u8> q(S,0); vector<int> b{HOLE}; q[HOLE]=1; for(size_t i=0;i<b.size();i++) for(int g:inE[b[i]]) for(int s:src[g]) if(!q[s]&&!R[s]){ q[s]=1; b.push_back(s); }
    for(int s=0;s<S;s++) if(R[s]) for(int g:outE[s]) if(q[to[g]]){ if(!fr[g]) mg.add(g,0,0); else del(N,g); } }
  void door(Norm&N,int y){ if(sy[y]==st) return; sy[y]=st; int it=N.dit[y],o=N.dord[y]; if(HOLE>=0&&!N.R[it][HOLE]) nohole(N,it); for(int g:inE[y]){ if(!fr[g]){ mg.add(g,0,0); continue; } 
      if(N.ord[g]<o){ del(N,g); continue; } bool at=false,ot=false,un=false; for(int x:src[g]) if(N.R[it][x]){ if(x==y) at=true; else ot=true; } else un=true; if(at&&!ot){ mg.add(g,fr[g],fr[g]); if(un) unreach(N,it); } else if(ot){ mg.add(g,0,1); } else unreach(N,it); } }
  void unreach(Norm&N,int it){ if((int)su.size()<=it) su.resize(it+64,0); if(su[it]==st) return; su[it]=st; auto&R=N.R[it]; for(int s=0;s<S;s++) if(R[s]) for(int g:outE[s]) if(!R[to[g]]){ if(!fr[g]) mg.add(g,0,0); else del(N,g); } }
} clo;
void setqi(Norm&N){ N.qi.assign(S,1<<30); for(size_t i=0;i<N.Q.size();i++) N.qi[N.Q[i]]=i; }
int norm(Norm&N,int cur);
int staticBox(Norm&N,int y,int r){ if(NR>0){ static Norm N0; int o=LEMMA; LEMMA=0; int r0=norm(N0,y); LEMMA=o; if(r0==r){ setqi(N0); mg.clear(); clo.reset(); clo.mark(N0,y); leafDS=255; int id=mg.store(y,r==1); leafDS=0; return id; } leafDS=0; } setqi(N); mg.clear(); clo.reset(); if(N.lem) clo.door(N,y); else clo.mark(N,y); return mg.store(y,r==1); }
bool RT0=false; struct Rt0{ bool o; Rt0(int d){ o=RT0; RT0=NR>0&&d==0; } ~Rt0(){ RT0=o; } };
int bestDist(int r,int z){ int best=-1; for(int t=0;t<2;t++){ if(t&&LL[r].empty()) break; WL&L=t?LL[r][z]:LB[r][z]; if(L.id.empty()) continue; wlscan(L,0,[&](size_t i){ u32 id=L.id[i]; const Box&b=boxes[id]; int v=viol(b); if(v>=0){ L.w[i]=pk(pool[b.off+v]); return false; } if(best<0||DS[id]>DS[best]||(DS[id]==DS[best]&&b.n<boxes[best].n)) best=id; return false; }); } return best; }
int solvedW(int y,int g,int cb){ mg.clear(); if(RT0){ for(int q:outE[y]) if(fr[q]){ dec(q); int b=bestDist(0,to[q]); inc(q); if(b>=0&&DS[b]>DS[cb]){ g=q; cb=b; } } } else if(NOSUB){} else if(WC){ float bc=1e9; int bg=-1,bb=-1; for(int q:outE[y]) if(fr[q]){ float w=ic(q,1,255); if(w>=bc) continue; dec(q); float c; int b=bestBox(0,to[q],q,bc-w,&c); inc(q); if(b>=0){ bc=c+w; bg=q; bb=b; } } if(bg>=0){g=bg;cb=bb;} }
  else { int bn=boxes[cb].n; for(int q:outE[y]) if(fr[q]&&q!=g){ dec(q); int b=findRes(to[q],0,bn); inc(q); if(b>=0){bn=boxes[b].n;g=q;cb=b;} } } mg.child(boxes[cb],g); mg.add(g,1,UI); CM.assign(1,{g,cb}); return mg.store(y,1); }
struct Ch{int g; u64 k; u32 p,d; int box; u32 s0,s1; int mob=0;}; int GENL=1; u64 nd_box=0,nd_clo=0;
int solvedL0(int y,vector<Ch>&c0){ static Norm N; norm(N,y); vector<pair<int,int>> ex; vector<Ch> c=c0;
  for(int g:outE[y]) if(!fr[g]){ int b=findRes(to[g],1); if(b>=0) ex.push_back({g,b}); } 
  for(auto&x:c){ dec(x.g); int b=findRes(to[x.g],1,boxes[x.box].n); inc(x.g); if(b>=0) x.box=b; }
  vector<int> dl; for(int g:outE[y]) if(fr[g]){ bool f=false; for(auto&x:c) if(x.g==g){f=true;break;} if(!f){ dec(g); int b=findRes(to[g],1); inc(g); if(b>=0){ Ch q{}; q.g=g; q.box=b; c.push_back(q); } else dl.push_back(g); } }
  mg.clear(); clo.reset(); vector<pair<int,int>> Late; for(int g:outE[y]) if(!fr[g]){ int b=-1; for(auto&e:ex) if(e.first==g) b=e.second; if(b<0) mg.add(g,0,0); else { bool bad=false; for(int i=0;i<boxes[b].n;i++) if((int)pool[boxes[b].off+i].g==g) bad=true; if(bad) mg.add(g,0,0); else Late.push_back({g,b}); } }
  for(int g:dl){ if(N.why[g]==-1) abort(); clo.del(N,g); } CM.clear(); for(auto&x:c){ mg.child(boxes[x.box],x.g); CM.push_back({x.g,x.box}); }
  for(auto&e:Late){ int extra=mg.cost(boxes[e.second],e.first); if(extra<=1){ mg.child(boxes[e.second],e.first); CM.push_back(e); } else mg.add(e.first,0,0); } return mg.store(y,0); }
int solvedL(int y,vector<Ch>&c0){ if(!WC) return solvedL0(y,c0); static Norm N; norm(N,y); setqi(N); vector<u8> isc; vector<int> dl,ul; for(int g:outE[y]){ if(!fr[g]){ ul.push_back(g); continue; } bool f=false; for(auto&x:c0) if(x.g==g){f=true;break;} if(!f) dl.push_back(g); }
  vector<C> bv; vector<pair<int,int>> bc; float bt=1e9; 
  for(int var=0;var<2;var++){ mg.clear(); clo.reset(); CM.clear(); if(var==1&&(dl.empty()||NOSUB||RT0)) break;
    vector<int> dc; for(int g:dl){ if(var==1){ dec(g); int b=bestBox(1,to[g],g,1e9,nullptr,4); inc(g); if(b>=0){ dc.push_back(g); continue; } } if(N.why[g]==-1) abort(); clo.del(N,g); }
    if(var==1&&dc.empty()) break;
    // alive children: repeatedly take the one whose cheapest box is dearest? -> simple: larger first by own cost, then greedy
    vector<pair<float,int>> od; for(auto&x:c0) od.push_back({-(float)boxes[x.box].n,x.g}); for(int g:dc) od.push_back({0,g}); sort(od.begin(),od.end());
    for(auto&p:od){ int g=p.second; dec(g); int b=RT0?bestDist(1,to[g]):NOSUB?-1:bestBox(1,to[g],g,1e9); inc(g); for(auto&x:c0) if(x.g==g&&(b<0||(RT0&&DS[x.box]>DS[b]))) b=x.box; if(b<0) abort(); mg.child(boxes[b],g); CM.push_back({g,b}); }
    for(int g:ul){ float c0_=mg.at[g]>=0?ic(g,mg.v[mg.at[g]].lb,0)-ic(g,mg.v[mg.at[g]].lb,mg.v[mg.at[g]].ub):ic(g,0,0); int z=to[g]; WL&L=LB[1][z]; int best=-1; float bcst=c0_; int cnt=0; wlscan(L,0,[&](size_t i){ const Box&b=boxes[L.id[i]]; int v=viol(b); if(v>=0){ L.w[i]=pk(pool[b.off+v]); return false; } cnt++; bool bad=false; for(int j=0;j<b.n;j++) if((int)pool[b.off+j].g==g){bad=true;break;} if(bad) return cnt>=16; float c=mg.mcost(b,-1); if(c<bcst){bcst=c;best=L.id[i];} return cnt>=16; });
      if(best>=0){ mg.child(boxes[best],g); CM.push_back({g,best}); } else mg.add(g,0,0); }
    float t=mg.total(); if(t<bt){ bt=t; bv=mg.v; bc=CM; } }
  mg.clear(); for(auto&c:bv) mg.add(c.g,c.lb,c.ub); CM=bc; return mg.store(y,0); }
// ---------------- bit-parallel state
struct alignas(32) B4{ u64 w[4]; }; static inline __m256i ld(const B4&b){ return _mm256_load_si256((const __m256i*)&b); } static inline void stv(B4&b,__m256i v){ _mm256_store_si256((__m256i*)&b,v); }
static inline bool in(const B4&b,int x){return b.w[x>>6]>>(x&63)&1;} static inline void setb(B4&b,int x){b.w[x>>6]|=1ull<<(x&63);} static inline void clrb(B4&b,int x){b.w[x>>6]&=~(1ull<<(x&63));} static inline bool zero(__m256i v){return _mm256_testz_si256(v,v);} static inline bool any(const B4&b){return b.w[0]|b.w[1]|b.w[2]|b.w[3];}
#define FORB(x,b) for(int _k=0;_k<4;_k++) for(u64 _v=(b).w[_k];_v;_v&=_v-1) for(int x=_k*64+__builtin_ctzll(_v),_o=1;_o;_o=0)
template<class T,size_t A> struct AL{ typedef T value_type; template<class U> struct rebind{typedef AL<U,A> other;}; AL(){} template<class U> AL(const AL<U,A>&){} T*allocate(size_t n){ return (T*)aligned_alloc(A,(n*sizeof(T)+A-1)/A*A);} void deallocate(T*p,size_t){free(p);} bool operator==(const AL&)const{return true;} bool operator!=(const AL&)const{return false;} };
vector<B4,AL<B4,64>> Mx,Mt; vector<int> msrc; B4 Wm,Dm,Rm; vector<u64> rowH,ZV; vector<u64> Zt; vector<int> zoff; vector<vector<vector<int>>> sib; vector<int> loopS; B4 loopB;
struct J{ u32 i; int16_t o; }; vector<J> Jr; // o>=0: al[i] was o ; o==-1: syllable i was marked W
vector<int> Qd,Qw;
inline u64 zz(int g,int k,int c){ return Zt[zoff[g]+k*64+c]; }
inline void setal(int g,int v){ int o=al[g]; al[g]=v; int t=to[g]; bool tw=in(Wm,t); auto&sg=src[g]; for(size_t k=0;k<sg.size();k++){ int s=sg[k]; if(!tw) rowH[s]^=(o?zz(g,k,o):0)^(v?zz(g,k,v):0); if((o!=0)!=(v!=0)){ bool oth=false; for(int q:sib[g][k]) if(al[q]){oth=true;break;} if(!oth){ if(v){ setb(Mx[s],t); setb(Mt[t],s); } else { clrb(Mx[s],t); clrb(Mt[t],s); } } } } }
inline void rowx(int y){ for(int g:inE[y]) if(al[g]){ auto&sg=src[g]; for(size_t k=0;k<sg.size();k++) rowH[sg[k]]^=zz(g,k,al[g]); } }
inline void chkD(int s){ if(s!=HOLE&&!in(Wm,s)&&!in(Dm,s)&&zero(_mm256_andnot_si256(ld(Wm),ld(Mx[s])))){ setb(Dm,s); Qd.push_back(s); } }
inline void setalJ(int g,int v){ Jr.push_back({(u32)g,(int16_t)al[g]}); setal(g,v); if(!v) for(int s:src[g]) chkD(s); }
void runc(){ while(true){ if(!Qd.empty()){ int y=Qd.back(); Qd.pop_back(); B4 n; stv(n,_mm256_andnot_si256(_mm256_or_si256(ld(Wm),ld(Dm)),ld(Mt[y]))); FORB(s,n){ rowx(s); setb(Wm,s); Jr.push_back({(u32)s,-1}); Qw.push_back(s); } } else if(!Qw.empty()){ int y=Qw.back(); Qw.pop_back(); B4 n; stv(n,_mm256_andnot_si256(_mm256_or_si256(ld(Wm),ld(Dm)),ld(Mt[y]))); FORB(s,n) chkD(s); } else break; } }
static const __mmask8 KT[4]={0,0x0f,0xf0,0xff};
inline B4 reach(int cur){ const __m256i UB=_mm256_andnot_si256(ld(Wm),ld(Rm)); B4 R=Mx[cur]; stv(R,_mm256_andnot_si256(ld(Wm),ld(R))); setb(R,cur); const __m256i nW=ld(Wm); int nw=(S+63)>>6; const u64*base=(const u64*)Mx.data();
  while(true){ B4 o=R; for(int w=0;w<nw;w++){ u64 r=R.w[w]; if(!r) continue; __m512i acc=_mm512_setzero_si512(); int e=min(64,S-w*64); const u64*p=base+(size_t)w*256; for(int x=0;x<e;x+=2,p+=8) acc=_mm512_mask_or_epi64(acc,KT[r>>x&3],acc,_mm512_load_si512(p)); __m256i h=_mm256_or_si256(_mm512_castsi512_si256(acc),_mm512_extracti64x4_epi64(acc,1)); stv(R,_mm256_or_si256(ld(R),_mm256_andnot_si256(nW,h))); }
    if(zero(_mm256_xor_si256(ld(o),ld(R)))||zero(_mm256_andnot_si256(ld(R),UB))) return R; } }
int closure(int cur){ // state already has the word played; 0 undecided, 1 W, 2 L. Rm = reachable set
  runc(); while(true){ if(in(Wm,cur)) return 1; if(in(Dm,cur)) return 2; B4 R=reach(cur);
    Rm=R; if(!LEMMA) return 0; bool ch=false; B4 lp; stv(lp,_mm256_and_si256(ld(R),ld(loopB)));
    if(TERM){ FORB(y,lp){ if(in(Wm,y)||in(Dm,y)||!in(Mx[y],y)) continue; B4 e; stv(e,_mm256_andnot_si256(ld(Wm),ld(Mx[y]))); clrb(e,y); if(e.w[0]|e.w[1]|e.w[2]|e.w[3]) continue; int n=0; bool ok=true; for(int q:outE[y]) if(al[q]&&to[q]==y){ for(int x:src[q]) if(x!=y&&in(R,x)) ok=false; if(!ok) break; n+=al[q]; } if(!ok||!n) continue; nterm++; ch=true;
      if(n&1){ rowx(y); setb(Wm,y); Jr.push_back({(u32)y,-1}); Qw.push_back(y); } else { setb(Dm,y); Qd.push_back(y); } runc(); if(in(Wm,cur)) return 1; if(in(Dm,cur)) return 2; } if(ch) continue; }
    bool HR=HOLE>=0&&in(R,HOLE); if(HR&&SEALZ.empty()) return 0;
    FORB(y,lp){ if(in(Wm,y)||in(Dm,y)||!in(Mx[y],y)) continue; B4 e; stv(e,_mm256_and_si256(ld(Mt[y]),ld(R))); clrb(e,y); __m256i pv=_mm256_popcnt_epi64(ld(e)); int pc=_mm256_extract_epi64(pv,0)+_mm256_extract_epi64(pv,1)+_mm256_extract_epi64(pv,2)+_mm256_extract_epi64(pv,3); if(pc>msrc[y]) continue;
      int lc=0,dc=0,dg=-1; for(int q:inE[y]) if(al[q]){ bool at=false,ot=false; for(int x:src[q]) if(in(R,x)){ if(x==y) at=true; else ot=true; } if(at&&!ot) lc+=al[q]; else if(ot){ dc+=al[q]; dg=q; if(dc>1) break; } }
      if(!lc||dc>1||(LEMMA<2&&lc!=1)) continue; if(HR&&!sealedF(y,dc==1?dg:-1)) continue;
      if(lc&1){ if(y==cur){ if(!dc) return 1; continue; } if(dc==1){ setalJ(dg,0); ch=true; runc(); if(in(Wm,cur)) return 1; if(in(Dm,cur)) return 2; } }
      else if((y==cur&&!dc)||(y!=cur&&dc==1)){ for(int q:inE[y]) if(al[q]){ bool at=false,ot=false; for(int x:src[q]) if(in(R,x)){ if(x==y) at=true; else ot=true; } if(at&&!ot) setalJ(q,0); } ch=true; runc(); if(in(Wm,cur)) return 1; if(in(Dm,cur)) return 2; } }
    if(!ch) return 0; } }
inline u64 keyOf(int cur){ u64 k=ZV[cur]; FORB(s,Rm) k^=rowH[s]; return k; }
struct Save{ size_t j; B4 D,R; }; 
inline void sv(Save&s){ s.j=Jr.size(); s.D=Dm; s.R=Rm; } inline void back(const Save&s){ Qd.clear(); Qw.clear(); while(Jr.size()>s.j){ J j=Jr.back(); Jr.pop_back(); if(j.o>=0) setal(j.i,j.o); else { clrb(Wm,j.i); rowx(j.i); } } Dm=s.D; Rm=s.R; }
// 모르는 자리로 가는 단어를 가진 글자(못)는 '진다'고 증명될 수 없다. 그 글자를 늘 이기는 글자로 친 판(G1)에서 W면 이 판에서는 L이 증명될 수 없고, L이면 W가 증명될 수 없다
B4 SWm; int SEMI=1; u64 nsemi[3]={0,0,0};
int semi(int y){ SWm=B4{{0,0,0,0}}; if(HOLE<0||!SEMI||!in(Rm,HOLE)) return 0; Save s; sv(s); for(int g:inE[HOLE]) if(al[g]) for(int m:src[g]) if(!in(Wm,m)&&!in(Dm,m)){ rowx(m); setb(Wm,m); Jr.push_back({(u32)m,-1}); Qw.push_back(m); } int r=closure(y); SWm=Wm; back(s); nsemi[r]++; return r; }
void build(){ for(auto&m:Mx) m=B4{{0,0,0,0}}; for(auto&m:Mt) m=B4{{0,0,0,0}}; Wm=Dm=B4{{0,0,0,0}}; Rm=B4{{~0ull,~0ull,~0ull,~0ull}}; fill(rowH.begin(),rowH.end(),0); Jr.clear(); Qd.clear(); Qw.clear(); fill(al.begin(),al.end(),0); for(int g=0;g<E;g++) if(fr[g]) setal(g,fr[g]); for(int s=0;s<S;s++) chkD(s); }
inline void playS(int g){ dec(g); setalJ(g,al[g]-1); }
static Norm NX; int LA=1;
int solvedW(int y,int g,int cb);
int firstL(int y){ int b=probe<false>(0,y); return b<0&&LIBU>1?libprobe(0,y):b; }
int evalPos(int y,u64&key,int&mob){ // current position (word already played) ; box id or -1 with key; leaves the closure state in place
  evals++; if(!(EVF&1)){ int b=find(y); if(b>=0) return b; } int r=closure(y); if(!r){ key=keyOf(y); mob=0; for(int g:outE[y]) mob+=al[g]&&!in(Wm,to[g]); }
  if(r||CHK){ int r2=norm(NX,y); if(r2!=r) mism++; if(r2) return staticBox(NX,y,r2); if(r) { key=sm64(y); for(int g=0;g<E;g++) key=sm64(key*31+fr[g]); mob=1; return -1; } }
  if(LA&&!(EVF&2)) for(int g:outE[y]) if(al[g]&&!in(Wm,to[g])){ dec(g); int c=firstL(to[g]); inc(g); if(c>=0) return solvedW(y,g,c); }
  return -1; }
// ---------------- box store clean-up: lists keep the most used boxes; memory of boxes that nothing kept refers to is freed
vector<vector<struct Ch>*> frames; size_t hardMin=60000000; size_t LIVE=100000,liveN=0,lastHard=0; u64 ngc=0; double tgc=0;
size_t countLive(){ size_t n=0; for(int r=0;r<2;r++) for(auto&l:LB[r]) n+=l.id.size(); return n; }
void softGC(size_t target){ double t0=now(); ngc++; vector<float> v; for(int r=0;r<2;r++) for(auto&l:LB[r]) for(u32 id:l.id) v.push_back(act[id]); if(v.size()>target){ nth_element(v.begin(),v.begin()+(v.size()-target),v.end()); float th=v[v.size()-target]; for(int r=0;r<2;r++) for(auto&l:LB[r]){ size_t j=0; for(size_t i=0;i<l.id.size();i++){ u32 id=l.id[i]; if(act[id]>th){ l.id[j]=id; l.w[j]=l.w[i]; j++; } } if(j<l.id.size()){ l.id.resize(j); l.w.resize(j); l.built=0; l.vb.clear(); if(j>=96) wlbuild(l); } } } AINC*=2; if(AINC>1e30f){ for(float&x:act) x/=AINC; AINC=1; } liveN=countLive(); tgc+=now()-t0; }
void hardGC(){ double t0=now(); vector<u8> keep(boxes.size(),0); vector<u32> st; auto K=[&](u32 id){ if(!keep[id]&&!boxes[id].dead){ keep[id]=1; st.push_back(id); } }; for(int r=0;r<2;r++) for(auto&l:LB[r]) for(u32 id:l.id) K(id); for(size_t i=0;i<pin.size();i++) if(pin[i]) K(i); for(auto*f:frames) for(auto&x:*f) if(x.box>=0) K(x.box); while(!st.empty()){ u32 b=st.back(); st.pop_back(); for(auto&k:KD[b]) if(k.first>=0) K(k.second); }
  size_t o=pool.b0; for(size_t i=0;i<boxes.size();i++){ Box&b=boxes[i]; if(b.off<pool.b0){ if(!pin[i]&&!keep[i]&&!b.dead){ b.dead=1; b.n=0; vector<pair<int,int>>().swap(KD[i]); } continue; } /* 실은 묶음 자리의 조건은 옮기지 않는다: 옮기면 뒤 상자의 조건을 덮어써 거짓 상자가 생긴다 */ if(!keep[i]){ if(!b.dead){ b.dead=1; b.n=0; vector<pair<int,int>>().swap(KD[i]); } b.off=0; continue; } if(b.off!=o) memmove(&pool[o],&pool[b.off],b.n*sizeof(C)); b.off=o; o+=b.n; } pool.resize(o); lastHard=pool.own(); tgc+=now()-t0; }
u64 nextGC=1024; u64 nextRB=3000; void gcCheck(){ if(LIBU&&nstore>=nextRB){ nextRB*=8; for(int r=0;r<2;r++) for(auto&l:LL[r]) if(l.id.size()>=96) wlbuild(l,KB2); } if(nstore>=nextGC){ nextGC=nstore+1024; liveN=countLive(); if(liveN>LIVE) softGC(LIVE*0.6); if(pool.own()>max<size_t>(hardMin,lastHard*2)) hardGC(); } }
// ---------------- transposition table with child lists
struct Chd{ u64 k; int box; u32 s0,s1; u16 g,mob; }; vector<Chd> cp; struct Ent{ u64 k; u32 p,d; int box; u32 co; u16 cn; u8 has; }; 
struct TT{ vector<Ent> t; size_t n=0,mask=0; void init(size_t c){ t.assign(c,Ent{0,1,1,-1,0,0,0}); mask=c-1; n=0; } 
  Ent* get(u64 k){ if(!k) k=1; for(size_t i=k&mask;;i=(i+1)&mask){ if(t[i].k==k) return &t[i]; if(!t[i].k) return nullptr; } }
  Ent* put(u64 k){ if(!k) k=1; if(n*10>t.size()*6) grow(); for(size_t i=k&mask;;i=(i+1)&mask){ if(t[i].k==k) return &t[i]; if(!t[i].k){ t[i]=Ent{k,1,1,-1,0,0,0}; n++; return &t[i]; } } }
  void grow(){ vector<Ent> o; o.swap(t); init(o.size()*2); for(auto&e:o) if(e.k){ size_t i=e.k&mask; while(t[i].k) i=(i+1)&mask; t[i]=e; n++; } } } T;
void clearT(){ T.init(1<<20); cp.clear(); }
float SF=1; double EPS=1.25; int SUM=1; float MOB=1; int MINP=1; u64 noise=0;
int PF=0; inline void prior(int y,int mob,u64 k,u32&p,u32&d){ float r=rate(y); if(PF){ p=1+(u32)(-PC*logf(max(r,1e-3f))); d=max(1,(int)(MOB*mob))+(u32)(-PC*logf(max(1-r,1e-3f))); } else { p=1+(u32)(PC*2*(1-r)); d=max(1,(int)(MOB*mob))+(u32)(PC*2*r); } if(noise){ u64 h=sm64(k^seed*0x1234567ull); p+=h%(noise+1); d+=(h>>20)%(noise+1); } }
struct HN{ u64 n=0; u32 v=0; int y=0; bool solved=false; vector<u16> used; }; unordered_map<u64,HN> HM; int HUBY=-1; int hdep=0; u64 nodeStop=~0ull; bool rstf=false; void mid_(int y,u32 tp,u32 td,V&res,u64 K,int dep);
inline void mid(int y,u32 tp,u32 td,V&res,u64 K,int dep){ if(!LG.empty()){ u64 n0=nodes; mid_(y,tp,td,res,K,dep); if(res.box>=0&&nodes-n0>=XMIN) exportBox(res.box); return; } if((y!=HUBY&&HUBY!=-2)||dep==0||HM.size()>1500000||(HUBY==-2&&dep<6)){ mid_(y,tp,td,res,K,dep); return; } u64 n0=nodes; mid_(y,tp,td,res,K,dep); HN&h=HM[K]; h.y=y; h.n+=nodes-n0; h.v++; h.solved=res.box>=0; if(h.used.empty()&&(HUBY>=0||h.v==3)) for(int g:usedL) for(int c=fr[g];c<cap_[g];c++) h.used.push_back(g); }
void mid_(int y,u32 tp,u32 td,V&res,u64 K,int dep){ nodes++; if((nodes&1023)==0&&!LG.empty()) importAll(); if((nodes&15)==0) gcCheck(); if(nodes>=nodeStop&&!stopf){ stopf=true; rstf=true; } if(T.n>MAXTT&&!stopf){ stopf=true; rstf=true; } if((nodes&63)==0&&(now()>tend||pool.own()>700000000ull)){ stopf=true; rstf=false; }
  auto put=[&](const V&r,const vector<Ch>*c){ Ent*e=T.put(K); e->p=r.p; e->d=r.d; e->box=r.box; if(c){ if(!e->has){ e->has=1; e->co=cp.size(); e->cn=c->size(); cp.resize(cp.size()+c->size()); } Chd*q=&cp[e->co]; if(e->cn==c->size()) for(auto&x:*c){ *q++=Chd{x.k,x.box,x.s0,x.s1,(u16)x.g,(u16)x.mob}; } } };
  B4 sw; int sm_=semi(y); sw=SWm; if(SEMI&2) sw=B4{{0,0,0,0}}; if(SEMI&4) sm_=0; if(SEMI&8) sm_=sm_==1?0:sm_; if(SEMI&16) sm_=sm_==2?0:sm_;
  vector<Ch> c; struct FR{ FR(vector<Ch>*p){frames.push_back(p);} ~FR(){frames.pop_back();} } fr_(&c); auto win=[&](int g,int b){ inMid=true; { Ply p_(dep); NoSub n_(dep); Rt0 t_(dep); res={0,INF,solvedW(y,g,b)}; } put(res,nullptr); };
  auto fresh=[&](Ch&x){ Save s; sv(s); playS(x.g); int z=to[x.g]; int o=1; x.p=x.d=1; x.k=0; if(z==HOLE) abort(); int b; { Ply p_(dep+1); b=evalPos(z,x.k,o); } x.box=b; x.s0=x.s1=boxes.size(); if(b<0) prior(z,o,x.k,x.p,x.d); back(s); inc(x.g); return b; };
  auto lazy=[&](Ch&x){ dec(x.g); int z=to[x.g]; lookups++; int b=-1; if(dep+1>=NR){ b=probe<false>(0,z); if(b<0&&LIBU>1) b=libprobe(0,z); } if(b>=0) hits++; x.k=0; x.box=b; x.s0=boxes.size(); x.s1=0; if(b<0){ __m256i pv=_mm256_popcnt_epi64(_mm256_andnot_si256(ld(Wm),ld(Mx[z]))); x.mob=_mm256_extract_epi64(pv,0)+_mm256_extract_epi64(pv,1)+_mm256_extract_epi64(pv,2)+_mm256_extract_epi64(pv,3); prior(z,x.mob,sm64(K+x.g),x.p,x.d); } inc(x.g); return b; };
  Ent*e=T.get(K); if(e&&e->has){ reent++; c.resize(e->cn); const Chd*q=&cp[e->co]; for(int i=0;i<(int)e->cn;i++,q++){ Ch&x=c[i]; x.g=q->g; x.k=q->k; x.box=q->box; x.s0=q->s0; x.s1=q->s1; x.mob=q->mob; x.p=x.d=1; }
    for(auto&x:c){ int z=to[x.g]; if(x.box>=0){ dec(x.g); bool good=ok(boxes[x.box]); inc(x.g); if(!good) lazy(x); } else { dec(x.g); int b=-1; if(dep+1>=NR){ b=probe<false>(0,z,x.s0); if(b<0&&LIBU>1) b=libprobe(0,z,x.s0); } inc(x.g); x.s0=boxes.size(); x.box=b; if(b<0){ if(!x.k){ dec(x.g); prior(z,x.mob,sm64(K+x.g),x.p,x.d); inc(x.g); } else if(!T.get(x.k)) lazy(x); } }
      if(x.box>=0&&boxes[x.box].res==0){ win(x.g,x.box); return; } } }
  else { for(int g:outE[y]) if(al[g]&&!in(Wm,to[g])){ Ch x{}; x.g=g; int b=lazy(x); if(b>=0&&boxes[b].res==0){ win(g,b); return; } c.push_back(x); } }
  while(true){ u32 b1=INF,b2=INF,mx=0; u64 sm=0; int bi=-1,k=0;
    for(size_t i=0;i<c.size();i++){ auto&x=c[i]; if(to[x.g]==HOLE){ x.box=-1; x.k=0; x.p=x.d=UNK; } if(x.box<0&&x.k){ Ent*t=T.get(x.k); if(t){ x.p=t->p; x.d=t->d; if(x.p==0||x.d==0){ int tb=t->box; dec(x.g); bool good=tb>=0&&ok(boxes[tb]); inc(x.g); if(good) x.box=tb; else { int b=fresh(x); if(b<0){ redo++; V r; Ent*t2=T.put(x.k); t2->p=t2->d=1; t2->box=-1; t2->has=0; Save s; sv(s); playS(x.g); { Ply p_(dep+1); if(closure(to[x.g])) abort(); } mid(to[x.g],INF,INF,r,x.k,dep+1); b=r.box; back(s); inc(x.g); } if(b<0){ res={1,1,-1}; put(res,nullptr); return; } x.box=b; } } } }
      if(x.box>=0&&boxes[x.box].res==1) continue; if(x.box>=0){ win(x.g,x.box); return; } if(sm_!=9&&in(sw,to[x.g])) x.d=UNK;
      k++; mx=max(mx,x.p); sm+=x.p; if(x.d<b1||(x.d==b1&&x.p<c[bi].p)){b2=b1;b1=x.d;bi=i;} else b2=min(b2,x.d); }
    if(!k){ inMid=true; { Ply p_(dep); NoSub n_(dep); Rt0 t_(dep); res={INF,0,solvedL(y,c)}; } put(res,nullptr); return; }
    u32 P=min(b1,INF-1),D=SF<1?(u32)min<double>(INF-1,mx+(sm-mx)*SF):SUM?(u32)min<u64>(INF-1,sm):min<u32>(INF-1,mx+k-1); if(HOLE>=0){ P=min(P,UNK); D=min(D,UNK); if(sm_==1) D=UNK; if(sm_==2) P=UNK; if(P>=UNK&&D>=UNK){ res={UNK,UNK,-1}; put(res,&c); return; } } if((P>=tp&&(HOLE<0||P<UNK))||(D>=td&&(HOLE<0||D<UNK))||stopf){ res={P,D,-1}; put(res,&c); return; } // 한쪽이 불가능으로 정해졌으면 그 문턱은 보지 않는다
    u32 cp_=td>=INF||D>=UNK&&HOLE>=0?INF:SUM?(u32)min<u64>(INF,(u64)td-D+c[bi].p):td-(k-1), cd=min<u32>(P>=UNK&&HOLE>=0?INF:tp,b2>=INF?INF:(u32)min<double>(INF,b2*EPS+1)); Ch&x=c[bi]; if(dep+1>=NR&&x.s1<boxes.size()){ dec(x.g); int b=probe<false>(1,to[x.g],x.s1); if(b<0&&LIBU>1){ b=libprobe(1,to[x.g],x.s1); if(b<0) b=libprobe(0,to[x.g],x.s1); } inc(x.g); x.s1=boxes.size(); if(b>=0){ hits++; x.box=b; continue; } } Save s; sv(s); evals++; playS(x.g); V r; int z=to[x.g]; int cr; { Ply p_(dep+1); cr=closure(z); } if(!cr&&!x.k){ x.k=keyOf(z); if(CHK&&norm(NX,z)) mism++; if(T.get(x.k)){ back(s); inc(x.g); continue; } } if(cr){ // cannot happen unless keys clash
        Ply p_(dep+1); int r2=norm(NX,z); if(r2!=cr) mism++; if(r2) r={r2==1?0:INF,r2==1?INF:0,staticBox(NX,z,r2)}; else abort(); } else mid(z,cp_,cd,r,x.k,dep+1); back(s); inc(x.g); x.p=r.p;x.d=r.d;x.box=r.box; if(stopf&&x.box<0){res={P,D,-1};put(res,&c);return;} } }
double RST=0,RSG=1.5; u64 nrst=0; int solve(int y,V&R){ double lim=RST; if(NR>0) clearT(); while(true){ build(); u64 k=0; int m=0; int b; { Ply p_(0); NoSub n_(0); Rt0 t_(0); b=evalPos(y,k,m); } R={0,0,b}; if(b>=0) return b; nodeStop=RST>0?nodes+(u64)lim:~0ull; rstf=false; mid(y,INF,INF,R,k,0); if(R.box>=0||!rstf) return R.box; if(now()>tend) return -1; stopf=false; rstf=false; lim*=RSG; nrst++; seed=sm64(seed); clearT(); } }
void dump2(vector<int> st,unordered_set<int> seen,FILE*f){ while(!st.empty()){ int b=st.back(); st.pop_back(); auto&B=boxes[b]; fprintf(f,"%d %d %d %d",b,BY[b],(int)B.res,(int)B.n); for(int i=0;i<B.n;i++){auto&c=pool[B.off+i]; fprintf(f," %d,%d,%d",(int)c.g,(int)c.lb,c.ub==UI?-1:(int)c.ub);} fprintf(f," |"); for(auto&k:KD[b]){ fprintf(f," %d,%d",k.first,k.second); if(seen.insert(k.second).second) st.push_back(k.second);} fprintf(f,"\n"); } }
u64 gid(int b){ if(!KD[b].empty()&&KD[b][0].first<0) return (u64)KD[b][0].second*8+(-1-KD[b][0].first); return (u64)b*8+PI_; }
vector<u8> dumped; void dumpP(vector<int> st,FILE*f){ dumped.resize(boxes.size(),0); while(!st.empty()){ int b=st.back(); st.pop_back(); if(dumped[b]) continue; dumped[b]=1; if(!KD[b].empty()&&KD[b][0].first<0){ fprintf(f,"IMP %llu\n",(unsigned long long)gid(b)); continue; } auto&B=boxes[b]; if(B.dead){ fprintf(f,"DEAD %d\n",b); continue; } fprintf(f,"%llu %d %d %d",(unsigned long long)gid(b),BY[b],(int)B.res+(NR>0?2*(int)DS[b]:0),(int)B.n); for(int i=0;i<B.n;i++){auto&c=pool[B.off+i]; fprintf(f," %d,%d,%d",(int)c.g,(int)c.lb,c.ub==UI?-1:(int)c.ub);} fprintf(f," |"); for(auto&k:KD[b]){ fprintf(f," %d,%llu",k.first,(unsigned long long)gid(k.second)); if(!dumped[k.second]) st.push_back(k.second);} fprintf(f,"\n"); } }
int rd(){ int x; if(scanf("%d",&x)!=1) exit(1); return x; }
int main(int a,char**v){ double secs=a>1?atof(v[1]):5; if(a>2) MAXTT=atof(v[2])*1e6; if(a>4) LEMMA=atoi(v[4]); S=rd(); E=rd(); if(S>256||E>65000) return 3; src.resize(E);to.resize(E);outE.resize(S);inE.resize(S);cap_.resize(E);fr.assign(E+64,0);al.assign(E+64,0);
  for(int g=0;g<E;g++){int k=rd(); src[g].resize(k); for(int&s:src[g]){s=rd();outE[s].push_back(g);} to[g]=rd(); int c=rd(),f=rd(); cap_[g]=c;fr[g]=f;inE[to[g]].push_back(g); if(c>63)return 2;}
  int tot=0; zoff.resize(E); for(int g=0;g<E;g++){ zoff[g]=tot; tot+=64*src[g].size(); } Zt.resize(tot); for(int i=0;i<tot;i++) Zt[i]=sm64(i+77777); ZV.resize(S); for(int i=0;i<S;i++) ZV[i]=sm64(i+999999937);
  sib.resize(E); for(int g=0;g<E;g++) for(int s:src[g]){ vector<int> q; for(int h:outE[s]) if(h!=g&&to[h]==to[g]) q.push_back(h); sib[g].push_back(q); }
  Mx.resize(S+2);Mt.resize(S+2); msrc.assign(S,1); for(int g=0;g<E;g++) msrc[to[g]]=max<int>(msrc[to[g]],src[g].size());rowH.resize(S); loopB=B4{{0,0,0,0}}; for(int y=0;y<S;y++) for(int g:inE[y]) for(int x:src[g]) if(x==y) setb(loopB,y);
  LB[0].resize(S);LB[1].resize(S);uat.assign(E,-1);for(int g=0;g<E;g++)if(fr[g]<cap_[g]){uat[g]=usedL.size();usedL.push_back(g);} wn.assign(S,0);ln_.assign(S,0);LWt.assign((size_t)S*E,0);bias.assign(S,0); uh.assign(E,array<float,4>{0,0,0,0}); mg.init(); clo.init(); if(getenv("CHK")) CHK=1; clearT(); parInit();
  int q; while(scanf("%d",&q)==1){
    if(q==-2){ if(scanf("%lf",&secs)!=1) return 1; continue; }
    if(q==-3){ char fn[512]; if(scanf("%511s",fn)!=1) return 1; FILE*f=fopen(fn,"w"); vector<int> st; unordered_set<int> seen; int m=rd(); while(m--){int x=rd(); if(seen.insert(x).second) st.push_back(x);} dump2(st,seen,f); fclose(f); puts("D"); fflush(stdout); continue; }
    if(q==-20){ char nm[64]; double x; if(scanf("%63s %lf",nm,&x)!=2) return 1; string s=nm; if(s=="PC") PC=x; else if(s=="TERM") TERM=x; else if(s=="SF") SF=x; else if(s=="LIVE") LIVE=x; else if(s=="HARD") hardMin=x; else if(s=="PF") PF=x; else if(s=="RST") RST=x; else if(s=="RSG") RSG=x; else if(s=="WC") WC=x; else if(s=="LR") LR=x; else if(s=="XMIN") XMIN=x; else if(s=="LEARN") LEARN=x; else if(s=="EPS") EPS=x; else if(s=="SUM") SUM=x; else if(s=="MOB") MOB=x; else if(s=="LA") LA=x; else if(s=="NR") NR=x; else if(s=="HOLE") HOLE=x; else if(s=="SEMI") SEMI=x; else if(s=="SEALZ"){ SEALZ.resize(S,0); SEALZ[(int)x]=1; } else if(s=="LEMMA") LEMMA=x; else if(s=="NOISE") noise=x; else if(s=="SEED") seed=x; else if(s=="CLEAR") clearT(); else if(s=="MAXTT") MAXTT=x*1e6; else { fprintf(stderr,"option? %s\n",nm); return 1; } continue; }
    if(q==-33){ char fn[512]; if(scanf("%511s",fn)!=1) return 1; int m=rd(); if(m<0){ dumped.assign(boxes.size(),0); m=-m-1; } FILE*f=fopen(fn,"a"); vector<int> st; while(m--) st.push_back(rd()); dumpP(st,f); fclose(f); puts("D"); fflush(stdout); continue; }
    if(q==-35){ size_t tg=rd(); dumped.resize(boxes.size(),0); size_t k=0; for(size_t i=0;i<dumped.size();i++) if(dumped[i]){ act[i]=AINC*1e5f; k++; } softGC(max(tg,k)); printf("T %zu %zu\n",k,countLive()); fflush(stdout); continue; } // 증명에 쓰인 상자를 우선 남기고 정리
    if(q==-34){ printf("x exp %llu imp %llu live %zu\n",(unsigned long long)nexp,(unsigned long long)nimp,countLive()); fflush(stdout); continue; }
    if(q==-30){ HUBY=rd(); HM.clear(); continue; } // record visits at this syllable
    if(q==-31){ int k=rd(); vector<pair<u64,u64>> o; for(auto&p:HM) if(!p.second.solved) o.push_back({p.second.n,p.first}); sort(o.rbegin(),o.rend()); if((int)o.size()>k) o.resize(k); printf("H %zu\n",o.size()); for(auto&p:o){ auto&h=HM[p.second]; printf("%llu %u",(unsigned long long)h.n,h.v); for(int g:h.used) printf(" %d",g); puts(""); } HM.clear(); fflush(stdout); continue; }
    if(q==-32){ int k=rd(); vector<pair<u64,u64>> o; for(auto&p:HM) if(!p.second.solved&&p.second.v>=3) o.push_back({p.second.v,p.first}); sort(o.rbegin(),o.rend()); if((int)o.size()>k) o.resize(k); printf("H %zu\n",o.size()); for(auto&p:o){ auto&h=HM[p.second]; printf("%d %u %llu",h.y,h.v,(unsigned long long)h.n); for(int g:h.used) printf(" %d",g); puts(""); } HM.clear(); fflush(stdout); continue; } // most often re-entered unsolved positions, any syllable
    if(q==-10){ int m=rd(); vector<int> st; vector<u8> keep(boxes.size(),0); while(m--){int x=rd(); if(!keep[x]){keep[x]=1;st.push_back(x);} } while(!st.empty()){ int b=st.back(); st.pop_back(); for(auto&k:KD[b]) if(!keep[k.second]){keep[k.second]=1;st.push_back(k.second);} } size_t n=0; for(int r=0;r<2;r++) for(auto&l:LB[r]){ size_t j=0; for(size_t i=0;i<l.id.size();i++) if(keep[l.id[i]]){ l.id[j]=l.id[i]; l.w[j]=l.w[i]; j++; } l.id.resize(j); l.w.resize(j); n+=j; l.built=0; l.vb.clear(); if(j>=96) wlbuild(l); } clearT(); printf("K %zu\n",n); fflush(stdout); continue; }
    if(q<0) return 5;
    int np=rd(); vector<int> pr(np); for(int&x:pr){x=rd();dec(x);} double t0=now(); tend=t0+secs; stopf=false; if(!LG.empty()) importAll(); if(T.n>MAXTT*0.3) clearT(); u64 n0=nodes; V R; solve(q,R); if(R.box>=0) pin[R.box]=1; size_t nb=0; for(int r=0;r<2;r++) for(auto&l:LB[r]) nb+=l.id.size();
    printf("%s mism %llu redo %llu nodes %llu tt %zu boxes %zu gc %llu %.1fs pool %zuM avg %.1f scan/lookup %.0f full/lookup %.2f hit %.2f reent %.2f ev %llu guess %.3f mW %.3f/%llu mL %.3f/%llu %.2fs p %u d %u rootbox %d",R.box<0?"?":boxes[R.box].res?"W":"L",(unsigned long long)mism,(unsigned long long)redo,(unsigned long long)(nodes-n0),T.n,nb,(unsigned long long)ngc,tgc,pool.own()>>20,pool.own()/(double)max<size_t>(1,boxes.size()),scans/(double)max<u64>(1,lookups),fulls/(double)max<u64>(1,lookups),hits/(double)max<u64>(1,lookups),reent/(double)max<u64>(1,nodes),(unsigned long long)evals,lgood/(double)max<u64>(1,lcnt),gg[1]/(double)max<u64>(1,gn[1]),(unsigned long long)gn[1],gg[0]/(double)max<u64>(1,gn[0]),(unsigned long long)gn[0],now()-t0,R.p,R.d,R.box<0?0:boxes[R.box].n);
    if(R.box>=0){ if(!LG.empty()) exportBox(R.box); printf(" id %d :",R.box); for(int i=0;i<boxes[R.box].n;i++){C c=pool[boxes[R.box].off+i];printf(" %d,%d,%d",(int)c.g,c.lb,c.ub);} } puts(""); fflush(stdout); for(int i=np-1;i>=0;i--) inc(pr[i]); } }

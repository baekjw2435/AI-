// df-pn with GENERALISED PROOFS.  A solved node yields a box: intervals [lb,ub] on the free counts of a few word groups; every position with the same
// syllable whose counts lie in the box has the same result.  Raw rules + one lemma (sole loop, no door left -> receiver wins), which has its own box.
// input: S E ; per group: k src.. target count free ; then root ; args: secs maxnodes(M) scan useLemma
#include <bits/stdc++.h>
#include <time.h>
#include <immintrin.h>
using namespace std; typedef uint8_t u8; typedef uint32_t u32; typedef uint64_t u64;
static double now(){timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
int S,E,ROOT; vector<vector<int>> src,outE,inE; vector<int> to; vector<u8> cap_,fr; vector<int> sole; // sole[y]=unique loop group playable only at y with cap 1, or -1
u64 nodes=0,hits=0,scans=0,lookups=0; struct C{u32 g; u8 lb,ub;}; const u8 UI=255;
struct Box{u32 off; uint16_t n; u8 res;};        // res 0 = receiver loses, 1 = receiver wins
vector<C> pool; vector<Box> boxes; 
vector<vector<u32>> L[2];            // boxes without any 'must be used' constraint
vector<vector<u32>> Bk[2];           // Bk[res][y*E+g]: boxes watched by the constraint 'g must be (partly) used'
vector<int> usedL; vector<int> uat;  // groups with fr<cap
int SCAN=3000,LEMMA=1; double tend; bool stopf=false;  size_t MAXTT;
const u32 INF=1u<<30; struct V{u32 p,d;int box;}; 
struct H{size_t operator()(u64 k)const{return k;}}; unordered_map<u64,V,H> T; vector<array<u64,64>> Z; vector<u64> ZV; u64 HH=0;
vector<int> ZL,zat; inline void zadd(int g){ zat[g]=ZL.size(); ZL.push_back(g); } inline void zdel(int g){ int i=zat[g],h=ZL.back(); ZL[i]=h; zat[h]=i; ZL.pop_back(); }
struct Idx{ vector<u32> ids; vector<int> row; vector<vector<u64>> need; vector<pair<int,vector<u64>>> zero; vector<int> zrow; }; vector<Idx> IX[2];
static inline void sb(vector<u64>&v,size_t i){ if(v.size()<=(i>>6)) v.resize((i>>6)+1,0); v[i>>6]|=1ull<<(i&63); }
alignas(64) u64 zst[32]={0}; vector<__m512i> MSK; // state: bit g set iff no word of g is left; box: 4 x (must be >0), 4 x (must be 0)
inline bool ok(const Box&b){ scans++; const __m512i*m=&MSK[(size_t)(&b-&boxes[0])*8]; for(int i=0;i<4;i++){ __m512i z=_mm512_load_si512((const void*)(zst+8*i)); if(_mm512_test_epi64_mask(m[i],z)|_mm512_test_epi64_mask(m[4+i],_mm512_andnot_si512(z,_mm512_set1_epi64(-1)))) return false; } const C*c=&pool[b.off]; for(int i=0;i<b.n;i++) if(fr[c[i].g]<c[i].lb||fr[c[i].g]>c[i].ub) return false; return true; }
void ixadd(int r,int y,u32 id){ Idx&I=IX[r][y]; if(I.row.empty()){ I.row.assign(E,-1); I.zrow.assign(E,-1); } size_t k=I.ids.size(); I.ids.push_back(id); const Box&b=boxes[id]; for(int i=0;i<b.n;i++){ const C&c=pool[b.off+i]; if(c.lb){ int&w=I.row[c.g]; if(w<0){ w=I.need.size(); I.need.emplace_back(); } sb(I.need[w],k); } if(c.ub==0){ int&w=I.zrow[c.g]; if(w<0){ w=I.zero.size(); I.zero.push_back({(int)c.g,{}}); } sb(I.zero[w].second,k); } } }
int probe(int r,int y,bool small){ Idx&I=IX[r][y]; size_t n=I.ids.size(); if(!n) return -1; static vector<u64> cd; size_t W=(n+63)>>6; cd.assign(W,~0ull); if(n&63) cd[W-1]=(1ull<<(n&63))-1; u64*q=cd.data();
  auto sub=[&](const vector<u64>&v){ size_t m=v.size(); const u64*p=v.data(); for(size_t i=0;i<m;i++) q[i]&=~p[i]; };
  for(int g:ZL){ int w=I.row[g]; if(w>=0) sub(I.need[w]); } for(auto&z:I.zero) if(fr[z.first]) sub(z.second);
  int best=-1; u32 bn=1e9; for(size_t i=W;i-->0;) while(q[i]){ int b=63-__builtin_clzll(q[i]); q[i]&=~(1ull<<b); u32 id=I.ids[i*64+b]; if(boxes[id].n<bn&&ok(boxes[id])){ best=id; bn=boxes[id].n; if(!small) return best; } } return best; }
int find(int y){ lookups++; int b=probe(0,y,false); if(b<0) b=probe(1,y,false); if(b>=0) hits++; return b; }
double EPS=getenv("EPS")?atof(getenv("EPS")):1.25; int NW=0,NL=0,NCAP=8,NLIM=64; vector<vector<u32>> AllB[2];
int nearB(int r,int y){ auto&v=AllB[r][y]; int best=NCAP; int cnt=0; for(size_t k=v.size();k-->0&&cnt<NLIM;cnt++){ const Box&b=boxes[v[k]]; const C*c=&pool[b.off]; int m=0; for(int i=0;i<b.n&&m<best;i++) m+=(fr[c[i].g]<c[i].lb||fr[c[i].g]>c[i].ub); if(m<best) best=m; } return best; }
int GEN=1,PC=0,SUM=0; vector<float> wn,ln_; inline u32 pri(int y,bool win){ float r=(wn[y]+1)/(wn[y]+ln_[y]+2); return (u32)(PC*(win?1-r:r)*2); } int findRes(int y,int r,int lim){ return probe(r,y,true); }
vector<pair<int,int>> CM; vector<vector<pair<int,int>>> KD; vector<int> BY; // certificate: (group,child box) used by each box
vector<C> tmp; vector<int> pos; vector<int> stampg; int stampc=0; // scratch for merging
struct M{ // merger
  vector<C> v; vector<int> at; M():at(){} void init(){at.assign(E,-1);v.clear();} void clear(){for(auto&c:v)at[c.g]=-1;v.clear();}
  void add(u32 g,int lb,int ub){ if(ub>=cap_[g]) ub=UI; if(lb<=0&&ub==UI) return; int i=at[g]; if(i<0){at[g]=v.size();v.push_back({g,(u8)max(lb,0),(u8)ub});} else {v[i].lb=max<int>(v[i].lb,lb);v[i].ub=min<int>(v[i].ub,ub);} }
  void child(const Box&b,int g){ bool sg=false; for(int i=0;i<b.n;i++){C c=pool[b.off+i]; if((int)c.g==g){ add(g,c.lb?c.lb+1:0,c.ub==UI?UI:c.ub+1); } else add(c.g,c.lb,c.ub);} }
  int cost(const Box&b,int g){ int s=0; for(int i=0;i<b.n;i++){C c=pool[b.off+i]; int j=at[c.g]; if(j<0) s++; else if(c.lb>v[j].lb||c.ub<v[j].ub) s++; } return s; }
  int store(int y,int res){ Box b; b.off=pool.size(); b.n=v.size(); b.res=res; pool.insert(pool.end(),v.begin(),v.end()); boxes.push_back(b); { alignas(64) u64 q[64]={0}; for(auto&c:v){ if(c.lb) q[c.g>>6]|=1ull<<(c.g&63); if(c.ub==0) q[32+(c.g>>6)]|=1ull<<(c.g&63); } for(int i=0;i<8;i++) MSK.push_back(_mm512_load_si512((const void*)(q+8*i))); } KD.push_back(CM); CM.clear(); BY.push_back(y); (res?wn:ln_)[y]+=1; ixadd(res,y,boxes.size()-1); AllB[res][y].push_back(boxes.size()-1); int w=-1; size_t ws=0; for(auto&c:v) if(c.ub!=UI){ size_t z=Bk[res][y*E+c.g].size(); if(w<0||z<ws){w=c.g;ws=z;} } 
    stable_partition(pool.begin()+b.off,pool.end(),[](const C&c){return c.ub!=UI;}); if(w<0) L[res][y].push_back(boxes.size()-1); else Bk[res][y*E+w].push_back(boxes.size()-1); return boxes.size()-1; }
} mg;
vector<int> lemBox,deadB; 
int lemma(int y){ int l=sole[y]; if(l<0||!fr[l]) return -1; for(int g:inE[y]) if(g!=l&&fr[g]) return -1; if(lemBox[y]>=0) return lemBox[y]; mg.clear(); mg.add(l,1,UI); for(int g:inE[y]) if(g!=l) mg.add(g,0,0); return lemBox[y]=mg.store(y,1); }
inline void dec(int g){ HH^=Z[g][fr[g]]; if(fr[g]==cap_[g]){uat[g]=usedL.size();usedL.push_back(g);} fr[g]--; HH^=Z[g][fr[g]]; if(!fr[g]){ zst[g>>6]|=1ull<<(g&63); zadd(g);} } inline void inc(int g){ HH^=Z[g][fr[g]]; if(!fr[g]){ zst[g>>6]&=~(1ull<<(g&63)); zdel(g);} fr[g]++; HH^=Z[g][fr[g]]; if(fr[g]==cap_[g]){ int i=uat[g]; int h=usedL.back(); usedL[i]=h; uat[h]=i; usedL.pop_back(); } }
// ---- worlds: trusted conditional facts (hand lemma), see worlds.py
struct World{ vector<array<int,3>> c; vector<u8> bd,sp; vector<int> bl,spl; }; vector<World> WD; const int WC=-(1<<29);
inline int wof(int y){ for(size_t i=0;i<WD.size();i++){ auto&w=WD[i]; if(w.bd[y]) continue; bool o=true; for(auto&c:w.c) if(fr[c[0]]<c[1]||fr[c[0]]>c[2]){o=false;break;} if(o) return i; } return -1; }
inline void play(int g){ dec(g); } inline void undo(int g){ inc(g); }
int LA=0; int firstL(int y){ return probe(0,y,false); }
int solvedW(int y,int g,int cb); int stat0(int y); int lemma(int y);
int stat(int y){ int b=stat0(y); if(b>=0||!LA) return b; for(int g:outE[y]) if(fr[g]){ dec(g); int z=to[g]; int c=-1; bool any=false; for(int q:outE[z]) if(fr[q]){any=true;break;} c=any?firstL(z):stat0(z); inc(g); if(c>=0) return solvedW(y,g,c); } return -1; }
int stat0(int y){ // box id if statically known
  bool any=false; for(int g:outE[y]) if(fr[g]){any=true;break;} if(!any){ mg.clear(); for(int g:outE[y]) mg.add(g,0,0); int f=deadB[y]; if(f>=0&&ok(boxes[f])) return f; return deadB[y]=mg.store(y,0); }
  if(LEMMA){int l=lemma(y); if(l>=0) return l;} return find(y); }


struct Ch{int g; u64 k; u32 p,d; int box;}; vector<pair<int,int>> Late;
// ---- normalisation: delete words that always lose (target marked W, or last door of a loop), repeatedly; every step can list the counts it relied on
struct Norm{ vector<u8> al,mk; vector<int> oc,wit,Q,why,ord,dit; vector<vector<u8>> R; int nR=0,t=0; u64 key; int cur; bool lem; int w=-1; bool ex=false; vector<u8> rex; };
int curLemma=0,FKEY=getenv("FKEY")?atoi(getenv("FKEY")):0;
int norm(Norm&N,int cur,bool useW=true){ // 0 undecided, 1 W, 2 L
  N.al.assign(fr.begin(),fr.end()); N.mk.assign(S,0); N.oc.assign(S,0); N.wit.assign(S,-1); N.why.assign(E,-1); N.ord.assign(E,1<<30); N.dit.assign(S,-1); N.Q.clear(); N.nR=0; N.t=0; N.cur=cur; N.lem=false; auto&al=N.al; auto&mk=N.mk; auto&oc=N.oc; auto&Q=N.Q;
  for(int g=0;g<E;g++) if(al[g]) for(int s:src[g]) oc[s]++;
  int w=N.w=useW?wof(cur):-1; const World*W=w>=0?&WD[w]:0; N.rex.clear();
  if(W) for(int g=0;g<E;g++) if(al[g]){ bool a=true; for(int s:src[g]) if(!W->bd[s]){a=false;break;} if(a){ al[g]=0; N.why[g]=WC; N.ord[g]=N.t++; for(int s:src[g]) oc[s]--; } }
  size_t h=0; auto del=[&](int g,int code){ if(!al[g]) return; al[g]=0; N.why[g]=code; N.ord[g]=N.t++; for(int s:src[g]) if(--oc[s]==0&&!mk[s]){mk[s]=2;Q.push_back(s);} };
  if(W) for(int y:W->bl){ mk[y]=W->bd[y]; if(mk[y]<3) Q.push_back(y); }
  for(int y=0;y<S;y++) if(!oc[y]&&!mk[y]){mk[y]=2;Q.push_back(y);}
  auto run=[&](){ while(h<Q.size()){ int y=Q[h++]; if(mk[y]==2){ for(int g:inE[y]) if(al[g]&&!(W&&W->sp[g])) for(int s:src[g]) if(!mk[s]){mk[s]=1;N.wit[s]=g;Q.push_back(s);} } else for(int g:inE[y]) if(!(W&&W->sp[g])) del(g,y); } };
  run(); static vector<int> B; 
  while(true){ if(mk[cur]) return mk[cur]; if((int)N.R.size()<=N.nR) N.R.emplace_back(); auto&R=N.R[N.nR]; R.assign(S,0); B.clear(); B.push_back(cur); R[cur]=1; for(size_t i=0;i<B.size();i++){ if(W&&W->bd[B[i]]) continue; for(int g:outE[B[i]]) if(al[g]&&!R[to[g]]){R[to[g]]=1;B.push_back(to[g]);} }
    bool ex=false; if(W){ for(int y:W->bl) if(W->bd[y]==3&&R[y]) ex=true; for(int g:W->spl) if(al[g]) for(int x:src[g]) if(R[x]&&!W->bd[x]) ex=true; } N.ex=ex; N.rex.push_back(ex);
    int it=N.nR++; bool ch=false; if(!LEMMA) break;
    for(int y:B){ if(mk[y]&&y!=cur) continue; int lc=0,dc=0,dg=-1; if(ex){ for(int g:inE[y]) if(fr[g]){ if(src[g].size()==1&&src[g][0]==y) lc+=al[g]?al[g]:9; else { dc+=fr[g]; dg=g; } } if(lc!=1||dc>1) continue; if(dc==1&&!al[dg]) continue; } else for(int g:inE[y]) if(al[g]){ bool at=false,ot=false; for(int x:src[g]) if(R[x]){ if(x==y) at=true; else ot=true; } if(at&&!ot) lc+=al[g]; else if(ot){ dc+=al[g]; dg=g; if(dc>1) break; } }
      if(lc!=1||dc>1) continue; if(y==cur){ if(!dc){ N.lem=true; N.dit[y]=it; return 1; } continue; } if(dc==1){ N.dit[y]=it; del(dg,-(2+y)); ch=true; run(); if(mk[cur]) return mk[cur]; } }
    if(!ch) break; }
  u64 k=ZV[cur]; auto&R=N.R[N.nR-1]; for(int g=0;g<E;g++) if(al[g]){ bool r=false; for(int x:src[g]) if(R[x]){r=true;break;} if(r) k^=Z[g][al[g]]; else al[g]=0; }
  N.key=(N.ex&&FKEY)?HH^ZV[cur]:k; return 0; }
struct Clo{ vector<int> sm,sd,su,sy; int st=0; void init(){sm.assign(S,0);sd.assign(E,0);su.assign(64,0);sy.assign(S,0);} void reset(){ st++; }
  void mark(Norm&N,int y){ if(sm[y]==st) return; sm[y]=st; if(N.w>=0&&WD[N.w].bd[y]) return; if(N.mk[y]==2){ for(int g:outE[y]) if(!fr[g]) mg.add(g,0,0); else del(N,g); } else { mg.add(N.wit[y],1,UI); mark(N,to[N.wit[y]]); } }
  void del(Norm&N,int g){ if(sd[g]==st) return; sd[g]=st; int c=N.why[g]; if(c==WC) return; if(c>=0) mark(N,c); else door(N,-c-2,g); }
  void door(Norm&N,int y,int u){ if(sy[y]==st) return; sy[y]=st; int it=N.dit[y],o=u<0?1<<30:N.ord[u]; if(N.w>=0&&!N.rex[it]) unreach(N,it); for(int g:inE[y]){ if(!fr[g]){ mg.add(g,0,0); continue; } if(g==u){ mg.add(g,0,1); continue; }
      if(N.ord[g]<o){ del(N,g); continue; } bool at=false,ot=false,un=false; for(int x:src[g]) if(N.R[it][x]){ if(x==y) at=true; else ot=true; } else un=true; if(at&&!ot){ mg.add(g,1,1); if(un) unreach(N,it); } else if(!at&&!ot) unreach(N,it); else abort(); } }
  void unreach(Norm&N,int it){ if((int)su.size()<=it) su.resize(it+64,0); if(su[it]==st) return; su[it]=st; auto&R=N.R[it]; if(N.w>=0) for(int g:WD[N.w].spl) for(int x:src[g]) if(R[x]&&!WD[N.w].bd[x]){ if(!fr[g]) mg.add(g,0,0); else if(N.why[g]!=-1) del(N,g); else abort(); break; } for(int s=0;s<S;s++) if(R[s]&&!(N.w>=0&&WD[N.w].bd[s])) for(int g:outE[s]) if(!R[to[g]]){ if(!fr[g]) mg.add(g,0,0); else del(N,g); } }
} clo;
void wadd(int w){ if(w>=0) for(auto&c:WD[w].c) mg.add(c[0],c[1],c[2]); }
int staticBox(Norm&N0,int y,int r){ static Norm NS; Norm*P=&N0; if(N0.w>=0){ int r2=norm(NS,y,false); if(r2){ if(r2!=r) abort(); P=&NS; } } Norm&N=*P; mg.clear(); wadd(N.w); clo.reset(); if(N.lem) clo.door(N,y,-1); else clo.mark(N,y); return mg.store(y,r==1); }
int solvedW(int y,int g,int cb){ if(GEN){ int bn=boxes[cb].n; for(int q:outE[y]) if(fr[q]){ dec(q); int b=findRes(to[q],0,400); inc(q); if(b>=0&&boxes[b].n<bn){bn=boxes[b].n;g=q;cb=b;} } } mg.clear(); mg.child(boxes[cb],g); mg.add(g,1,UI); CM.assign(1,{g,cb}); return mg.store(y,1); }
int solvedL(int y,vector<Ch>&c){ static Norm N; norm(N,y,false); vector<pair<int,int>> ex; 
  for(int g:outE[y]) if(!fr[g]){ if(GEN){ int b=findRes(to[g],1,400); if(b>=0) ex.push_back({g,b}); } } 
  vector<u8> have(0); for(auto&x:c) if(GEN){ dec(x.g); int b=findRes(to[x.g],1,400); inc(x.g); if(b>=0&&boxes[b].n<boxes[x.box].n) x.box=b; }
  vector<int> dl; for(int g:outE[y]) if(fr[g]){ bool f=false; for(auto&x:c) if(x.g==g){f=true;break;} if(!f){ dec(g); int b=findRes(to[g],1,400); inc(g); if(b>=0) c.push_back({g,0,0,0,b}); else dl.push_back(g); } }
  mg.clear(); clo.reset(); Late.clear(); for(int g:outE[y]) if(!fr[g]){ int b=-1; for(auto&e:ex) if(e.first==g) b=e.second; if(b<0) mg.add(g,0,0); else { bool bad=false; for(int i=0;i<boxes[b].n;i++) if((int)pool[boxes[b].off+i].g==g) bad=true; if(bad) mg.add(g,0,0); else Late.push_back({g,b}); } }
  { bool o=true; for(int g:dl) if(N.why[g]==-1) o=false; if(!o){ norm(N,y); if(N.w<0) abort(); wadd(N.w); } } for(int g:dl){ if(N.why[g]==-1) abort(); clo.del(N,g); } CM.clear(); for(auto&x:c){ mg.child(boxes[x.box],x.g); CM.push_back({x.g,x.box}); }
  for(auto&e:Late){ int extra=mg.cost(boxes[e.second],e.first); if(extra<=1){ mg.child(boxes[e.second],e.first); CM.push_back(e); } else mg.add(e.first,0,0); } Late.clear(); return mg.store(y,0); }

u64 redo=0,mism=0; int CHK=0;
// ---- incremental normalisation: same closure as norm(), started from the parent's result; no explanations
typedef array<u64,4> B4; vector<int> loopS;   // syllables with at least one group playable at y and ending in y
struct Fast{ vector<u8> al,mk; vector<short> oc; vector<B4> M; B4 R; u64 acc,key; int cur,w=-1; };
struct J{ u8 t; u8 w; u32 i; u64 v; }; vector<J> Jr; bool JON=false; vector<int> FQ;
inline bool in(const B4&b,int x){return b[x>>6]>>(x&63)&1;}
inline void fdel(Fast&F,int g){ // group g has no word left
  for(int s:src[g]){ if(JON) Jr.push_back({1,0,(u32)s,0}); if(--F.oc[s]==0&&!F.mk[s]){ F.mk[s]=2; if(JON) Jr.push_back({2,0,(u32)s,0}); FQ.push_back(s); }
    int z=to[g]; bool o=false; for(int q:inE[z]) if(F.al[q]&&q!=g){ for(int x:src[q]) if(x==s){o=true;break;} if(o) break; } if(!o){ if(JON) Jr.push_back({3,(u8)(z>>6),(u32)s,F.M[s][z>>6]}); F.M[s][z>>6]&=~(1ull<<(z&63)); } } }
inline void fset0(Fast&F,int g){ if(!F.al[g]) return; F.acc^=Z[g][F.al[g]]; if(JON) Jr.push_back({0,0,(u32)g,F.al[g]}); F.al[g]=0; fdel(F,g); }
inline void frun(Fast&F){ for(size_t h=0;h<FQ.size();h++){ int y=FQ[h]; if(F.mk[y]==2){ for(int g:inE[y]) if(F.al[g]&&!(F.w>=0&&WD[F.w].sp[g])) for(int s:src[g]) if(!F.mk[s]){ F.mk[s]=1; if(JON) Jr.push_back({2,0,(u32)s,0}); FQ.push_back(s);} } else for(int g:inE[y]) if(!(F.w>=0&&WD[F.w].sp[g])) fset0(F,g); } FQ.clear(); }
int fplay(Fast&F,int g){ // plays g; 0 undecided, 1 W, 2 L (for the receiver at to[g])
  if(wof(to[g])!=F.w) return 3; const World*W=F.w>=0?&WD[F.w]:0; bool ex=false;
  F.acc^=Z[g][F.al[g]]; if(JON) Jr.push_back({0,0,(u32)g,F.al[g]}); F.al[g]--; if(F.al[g]) F.acc^=Z[g][F.al[g]]; FQ.clear(); if(!F.al[g]) fdel(F,g); int cur=F.cur=to[g]; frun(F); B4 R;
  while(true){ if(F.mk[cur]) return F.mk[cur]; R={0,0,0,0}; B4 todo={0,0,0,0}; todo[cur>>6]|=1ull<<(cur&63); R=todo;
    while(true){ int x=-1; for(int k=0;k<4;k++) if(todo[k]){ x=k*64+__builtin_ctzll(todo[k]); todo[k]&=todo[k]-1; break; } if(x<0) break; const B4&m=F.M[x]; for(int k=0;k<4;k++){ u64 n=m[k]&~R[k]; R[k]|=n; todo[k]|=n; } }
    ex=false; if(W){ for(int y:W->bl) if(W->bd[y]==3&&in(R,y)) ex=true; for(int q:W->spl) if(F.al[q]) for(int x:src[q]) if(in(R,x)&&!W->bd[x]) ex=true; }
    if(!LEMMA) break; bool ch=false;
    for(int y:loopS){ if(!in(R,y)||(F.mk[y]&&y!=cur)) continue; int lc=0,dc=0,dg=-1; if(ex){ for(int q:inE[y]) if(fr[q]){ if(src[q].size()==1&&src[q][0]==y) lc+=F.al[q]?F.al[q]:9; else { dc+=fr[q]; dg=q; } } if(lc!=1||dc>1) continue; if(dc==1&&!F.al[dg]) continue; } else for(int q:inE[y]) if(F.al[q]){ bool at=false,ot=false; for(int x:src[q]) if(in(R,x)){ if(x==y) at=true; else ot=true; } if(at&&!ot){ lc+=F.al[q]; if(lc>1) break; } else if(ot){ dc+=F.al[q]; dg=q; if(dc>1) break; } }
      if(lc!=1||dc>1) continue; if(y==cur){ if(!dc) return 1; continue; } if(dc==1){ fset0(F,dg); ch=true; frun(F); if(F.mk[cur]) return F.mk[cur]; } }
    if(!ch) break; }
  for(int k=0;k<4;k++){ u64 d=F.R[k]&~R[k]; while(d){ int s=k*64+__builtin_ctzll(d); d&=d-1; for(int q:outE[s]) if(F.al[q]){ bool r=false; for(int x:src[q]) if(in(R,x)){r=true;break;} if(!r){ F.acc^=Z[q][F.al[q]]; if(JON) Jr.push_back({0,0,(u32)q,F.al[q]}); F.al[q]=0; } } } }
  F.R=R; F.key=(ex&&FKEY)?HH^ZV[cur]:F.acc^ZV[cur]; return 0; }
void fundo(Fast&F){ for(size_t i=Jr.size();i-->0;){ auto&j=Jr[i]; if(j.t==0) F.al[j.i]=j.v; else if(j.t==1) F.oc[j.i]++; else if(j.t==2) F.mk[j.i]=0; else F.M[j.i][j.w]=j.v; } Jr.clear(); }
void fbuild(Fast&F,Norm&N,int cur){ F.al=N.al; F.mk=N.mk; F.oc.assign(S,0); F.M.assign(S,B4{0,0,0,0}); F.R={0,0,0,0}; auto&R=N.R[N.nR-1]; for(int s=0;s<S;s++) if(R[s]) F.R[s>>6]|=1ull<<(s&63); F.cur=cur; F.w=N.w; F.acc=0; for(int g=0;g<E;g++) if(F.al[g]) F.acc^=Z[g][F.al[g]]; for(int g=0;g<E;g++) if(F.al[g]) for(int s:src[g]){ if(F.w>=0&&WD[F.w].bd[s]) continue; F.oc[s]++; F.M[s][to[g]>>6]|=1ull<<(to[g]&63); } }
static Norm NX;
// child evaluation from the parent's Fast; fr must already have g played
int evalF(Fast&F,int g,u64&key,int&mob){ int y=to[g]; int b=stat(y); if(b>=0) return b; JON=true; Jr.clear(); u64 acc=F.acc; B4 R=F.R; int c0=F.cur; int r=fplay(F,g); if(!r){ key=F.key; mob=0; for(int q:outE[y]) mob+=F.al[q]>0; } fundo(F); F.acc=acc; F.R=R; F.cur=c0; JON=false;
  if(r||CHK){ int r2=norm(NX,y); if(r!=3&&(r2!=r||(!r&&NX.key!=key))) mism++; if(r2) return staticBox(NX,y,r2); if(r){ key=NX.key; mob=0; for(int q:outE[y]) mob+=NX.al[q]>0; } } return -1; }
int evalNode(int y,u64&key,Norm&N){ int b=stat(y); if(b>=0) return b; int r=norm(N,y); if(r) return staticBox(N,y,r); key=N.key; return -1; }
deque<Fast> FS; 
// ---- oracle: value of the same syllable on the board where hub syllables have no word left (or, if the hub looks won, no word goes into the hub)
vector<int> HUB; int KW=8,KL=8,OMODE=1; u64 OBUD=300,nodeStop=~0ull,orcN=0,orcU=0,orcF=0,onodes=0; bool inOr=false; unordered_map<u64,int8_t,H> OM;
void mid(int y,u32 tp,u32 td,V&res,u64 K,size_t dep);
int orcRun(int y,const vector<int>&blk,size_t dep,int&bx){ // blk groups are emptied for the duration; returns 1 W 0 L -1 ?
  static vector<pair<int,int>> sv; sv.clear(); for(int g:blk) if(fr[g]){ sv.push_back({g,fr[g]}); while(fr[g]) dec(g); }
  static Norm NO; u64 kk=0; int b=evalNode(y,kk,NO); if(b<0){ auto it=T.find(kk); if(!(it!=T.end()&&it->second.box==-7)){ V r{1,1,-1}; bool sf=stopf; u64 ns=nodeStop,n0=nodes; nodeStop=nodes+OBUD; stopf=false; inOr=true; auto sv2=sv; if(FS.size()<=dep) FS.emplace_back(); fbuild(FS[dep],NO,y); mid(y,INF,INF,r,kk,dep); sv=sv2; inOr=false; nodeStop=ns; stopf=sf; b=r.box; onodes+=nodes-n0; } }
  for(auto&p:sv) while(fr[p.first]<p.second) inc(p.first); bx=b; return b<0?-1:boxes[b].res; }
int orc(int y,u64 k,size_t dep,int&bx){ bx=-1; bool any=false; for(int h:HUB) for(int g:outE[h]) if(fr[g]) any=true; if(!any||inOr) return -1; auto it=OM.find(k); if(it!=OM.end()) return it->second; orcN++;
  static vector<int> A; A.clear(); for(int h:HUB) for(int g:outE[h]) A.push_back(g); bool flip=false; int b;
  if(OMODE>=2) for(int h:HUB){ for(int g:outE[h]) if(fr[g]&&!flip){ dec(g); int r=orcRun(to[g],A,dep,b); inc(g); if(r==0) flip=true; } }
  if(flip){ orcF++; A.clear(); for(int h:HUB) for(int g:inE[h]) A.push_back(g); }
  int r=orcRun(y,A,dep,b); if(r<0) orcU++; else if(ok(boxes[b])) bx=b; OM[k]=r; return r; }

void mid(int y,u32 tp,u32 td,V&res,u64 K,size_t dep){ nodes++; if(nodes>=nodeStop) stopf=true; if((nodes&63)==0&&(now()>tend||T.size()>MAXTT||pool.size()>350000000ull)) stopf=true;
  Fast&F=FS[dep]; vector<Ch> c; vector<int> mv; for(int g:outE[y]) if(F.al[g]) mv.push_back(g); if(FS.size()<=dep+1) FS.emplace_back();
  auto down=[&](int g){ Fast&G=FS[dep+1]; G=F; JON=false; int r=fplay(G,g); if(r){ if(norm(NX,to[g])) abort(); fbuild(G,NX,to[g]); } };
  for(int g:mv){ play(g); u64 k=0; int o=1; int b=evalF(F,g,k,o); Ch x{g,k,1,1,b}; if(b>=0){ if(boxes[b].res==0){ undo(g); res={0,INF,solvedW(y,g,b)}; T[K]=res; return; } x.p=0;x.d=INF; } else { x.d=max(1,o); if(PC){ x.p=1+pri(to[g],true); x.d+=pri(to[g],false);} if(NW) x.p+=NW*nearB(1,to[g])/2; if(NL) x.d+=NL*nearB(0,to[g])/2; if(!HUB.empty()&&!inOr){ int bx; int e=orc(to[g],k,dep+1,bx); if(bx>=0){ x.box=bx; if(boxes[bx].res==0){ undo(g); res={0,INF,solvedW(y,g,bx)}; T[K]=res; return; } x.p=0;x.d=INF; } else if(e==1) x.d*=KW; else if(e==0) x.p*=KL; } } undo(g); c.push_back(x); }
  while(true){ u32 b1=INF,b2=INF,mx=0; u64 sm=0; int bi=-1,k=0;
    for(size_t i=0;i<c.size();i++){ auto&x=c[i]; if(x.box<0){ auto it=T.find(x.k); if(it!=T.end()){x.p=it->second.p;x.d=it->second.d; if(x.p==0||x.d==0){
            play(x.g); u64 kk; int o; int b=evalF(F,x.g,kk,o); if(b<0){ redo++; V r; T.erase(x.k); down(x.g); mid(to[x.g],INF,INF,r,x.k,dep+1); b=r.box; } undo(x.g); if(b<0){ res={1,1,-1}; T[K]=res; return; } x.box=b; } } }
      if(x.box>=0&&boxes[x.box].res==1) continue; if(x.box>=0){ res={0,INF,solvedW(y,x.g,x.box)}; T[K]=res; return; }
      k++; mx=max(mx,x.p); sm+=x.p; if(x.d<b1||(x.d==b1&&x.p<c[bi].p)){b2=b1;b1=x.d;bi=i;} else b2=min(b2,x.d); }
    if(!k){ res={INF,0,solvedL(y,c)}; T[K]=res; return; }
    u32 P=min(b1,INF-1),D=SUM?(u32)min<u64>(INF-1,sm):min<u32>(INF-1,mx+k-1); if(P>=tp||D>=td||stopf){ res={P,D,-1}; T[K]=res; return; }
    u32 cp=td>=INF?INF:SUM?(u32)min<u64>(INF,(u64)td-D+c[bi].p):td-(k-1), cd=min<u32>(tp,b2>=INF?INF:(u32)min<double>(INF,b2*EPS+1)); Ch&x=c[bi]; play(x.g);
    int b=stat(to[x.g]); V r; if(b>=0) r={boxes[b].res?0:INF,boxes[b].res?INF:0,b}; else { down(x.g); mid(to[x.g],cp,cd,r,x.k,dep+1); } undo(x.g); x.p=r.p;x.d=r.d;x.box=r.box; if(stopf&&x.box<0){res={P,D,-1};T[K]=res;return;} } }
// ================= proof repair: the value on an easier board (hub word emptied, or every word into the hub emptied) tells which moves to try
struct REP{ vector<int> KL,KL3; vector<pair<int,int>> hub; /* group,type 0 out 1 in */ u64 B0=3000,BQ=100,BF=400; double te; bool stop=false; unordered_map<u64,int,H> fail; int ep=1; u64 ncall=0,nfail=0,nsur=0,nunk=0; vector<u64> lv; size_t md=0;
  int quick(int y,u64 bud,size_t dep){ static Norm N; u64 kk=0; int b=evalNode(y,kk,N); if(b>=0) return b; V r{1,1,-1}; u64 ns=nodeStop; nodeStop=nodes+bud; stopf=false; tend=te; if(FS.size()<=dep) FS.emplace_back(); fbuild(FS[dep],N,y); mid(y,INF,INF,r,kk,dep); nodeStop=ns; stopf=false; return r.box; }
  template<class T> int low(int k,T f){ // run f on the board of level k-1
    vector<pair<int,int>> sv; int g=hub[k-1].first; auto z=[&](int q){ if(fr[q]){ sv.push_back({q,fr[q]}); while(fr[q]) dec(q);} }; if(hub[k-1].second==3){ for(int q:KL3) z(q); } else if(hub[k-1].second==2){ for(int q:KL) z(q); } else if(hub[k-1].second==0) z(g); else for(int s:src[g]) for(int q:inE[s]) z(q); int r=f(); for(auto&p:sv) while(fr[p.first]<p.second) inc(p.first); return r; }
  int solve(int y,int k,int dep){ while(k>0&&hub[k-1].second<2&&!fr[hub[k-1].first]) k--; int b=stat(y); if(b>=0) return b; if(now()>te){stop=true;return -1;} ncall++; if((int)lv.size()<=k) lv.resize(k+1); lv[k]++; md=max<size_t>(md,dep);
    static Norm N; u64 kk=0; b=evalNode(y,kk,N); if(b>=0) return b; kk^=0x9E3779B97F4A7C15ull*(k+1); auto it=fail.find(kk); if(it!=fail.end()&&it->second>=ep) return -1;
    b=quick(y,k==0?B0*ep:BQ*ep,0); if(b>=0) return b; if(k==0||dep>400){ fail[kk]=ep; nunk++; return -1; }
    int bx=low(k,[&]{return solve(y,k-1,dep+1);}); if(stop) return -1; int e=bx<0?-1:boxes[bx].res; if(bx>=0&&ok(boxes[bx])) return bx;
    vector<int> mv; for(int g:outE[y]) if(fr[g]) mv.push_back(g);
    if(e==1||e<0){ vector<pair<int,int>> cd; for(int g:mv){ dec(g); int z=to[g]; int q=stat(z); if(q>=0){ inc(g); if(boxes[q].res==0) return solvedW(y,g,q); continue; } int c=low(k,[&]{return stat(z);}); if(c<0) c=low(k,[&]{return solve(z,k-1,dep+1);}); inc(g); if(stop) return -1; if(c>=0&&boxes[c].res==0) cd.push_back({boxes[c].n,g}); }
      sort(cd.begin(),cd.end()); for(auto&p:cd){ int g=p.second; dec(g); int q=solve(to[g],k,dep+1); inc(g); if(stop) return -1; if(q>=0&&boxes[q].res==0) return solvedW(y,g,q); if(q>=0) nsur++; } }
    else { vector<Ch> c; bool bad=false; for(int g:mv){ dec(g); int q=solve(to[g],k,dep+1); inc(g); if(stop) return -1; if(q<0){ bad=true; break; } if(boxes[q].res==0){ nsur++; return solvedW(y,g,q); } c.push_back({g,0,0,0,q}); } if(!bad) return solvedL(y,c); }
    b=quick(y,BF*ep,0); if(b>=0) return b; nfail++; fail[kk]=ep; return -1; }
  vector<int> path; map<int,u64> fs; u64 fp=0,nR=0; int VB=0; double LQ=300;
  int primary(int y,int bx,vector<int>&out){ // witness moves of the low-board win: child of the box, or closure witness
    for(auto&k:KD[bx]) if(fr[k.first]) out.push_back(k.first); static Norm N; norm(N,y); if(N.mk[y]==1&&!N.lem&&N.wit[y]>=0) out.push_back(N.wit[y]); return 0; }
  int solve2(int y,int dep){ int b=stat(y); if(b>=0) return b; if(now()>te){stop=true;return -1;} ncall++; md=max<size_t>(md,dep);
    static Norm N; u64 kk=0; b=evalNode(y,kk,N); if(b>=0) return b; kk^=0x9E3779B97F4A7C15ull*7; auto it=fail.find(kk); if(it!=fail.end()&&it->second>=ep) return -1;
    b=quick(y,BQ*ep,0); if(b>=0) return b; if(dep>300){ fail[kk]=ep; return -1; }
    { bool same=true; for(int g:KL3) if(g==KL3[0]&&fr[g]) same=false; if(same){ b=quick(y,B0*ep,0); if(b>=0) return b; nR++; if(VB){ fprintf(stderr,"R ep%d %.1f y%d :",ep,te-now(),y); for(int g:path) fprintf(stderr," %d",g); fprintf(stderr,"\n"); } fail[kk]=ep; return -1; } }
    static vector<vector<int>> PM; if((int)PM.size()<=dep+1) PM.resize(dep+50); auto&pm=PM[dep]; pm.clear();
    int bx=low(1,[&]{ int q=quick(y,B0*ep,0); if(q>=0&&boxes[q].res==1) primary(y,q,PM[dep]); return q; }); if(now()>te) stop=true; if(stop) return -1; int e=bx<0?-1:boxes[bx].res; if(bx<0){ nunk++; if(VB){ fprintf(stderr,"U ep%d %.1f y%d :",ep,te-now(),y); for(int g:path) fprintf(stderr," %d",g); fprintf(stderr,"\n"); } } if(bx>=0&&ok(boxes[bx])) return bx;
    vector<int> mv; for(int g:outE[y]) if(fr[g]) mv.push_back(g); set<int> tried;
    auto go=[&](int g){ tried.insert(g); dec(g); path.push_back(g); int q=solve2(to[g],dep+1); path.pop_back(); inc(g); return q; };
    for(int g:mv){ dec(g); int q=stat(to[g]); inc(g); if(q>=0&&boxes[q].res==0) return solvedW(y,g,q); }
    if(e<0){ fail[kk]=ep; nfail++; fs[y]++; return -1; }
    if(e!=0){ vector<int> p0=pm; for(int g:p0) if(!tried.count(g)){ int q=go(g); if(stop) return -1; if(q>=0&&boxes[q].res==0) return solvedW(y,g,q); if(q>=0) nsur++; }
      vector<pair<int,int>> cd; for(int g:mv) if(!tried.count(g)){ dec(g); int z=to[g]; int q=stat(z); if(q>=0){ inc(g); continue; } int c=low(1,[&]{return quick(z,LQ*ep,0);}); inc(g); if(now()>te) stop=true; if(stop) return -1; if(c>=0&&boxes[c].res==0) cd.push_back({boxes[c].n,g}); else if(c<0) cd.push_back({100000,g}); }
      sort(cd.begin(),cd.end()); int nt=0; for(auto&p:cd){ if(p.first>=100000&&ep<4) break; if(++nt>2+ep) break; int q=go(p.second); if(stop) return -1; if(q>=0&&boxes[q].res==0) return solvedW(y,p.second,q); if(q>=0) nsur++; } }
    if(e!=1){ vector<Ch> c; bool bad=false; vector<pair<int,int>> od; for(int g:mv){ dec(g); int q=stat(to[g]); u64 k2; if(q<0) q=evalNode(to[g],k2,N); inc(g); if(q>=0){ if(boxes[q].res==0) return solvedW(y,g,q); c.push_back({g,0,0,0,q}); } else od.push_back({0,g}); }
      for(auto&p:od){ int g=p.second; int q=go(g); if(stop) return -1; if(q<0){ bad=true; break; } if(boxes[q].res==0){ nsur++; return solvedW(y,g,q); } c.push_back({g,0,0,0,q}); } if(!bad) return solvedL(y,c); }
    b=quick(y,BF*ep,0); if(b>=0) return b; nfail++; fs[y]++; if(VB&&fp<(u64)VB){ fp++; fprintf(stderr,"F ep%d e%d y%d :",ep,e,y); for(int g:path) fprintf(stderr," %d",g); fprintf(stderr,"\n"); } fail[kk]=ep; return -1; }
  V qv; int quickV(int y,u64 bud){ static Norm N; u64 kk=0; int b=evalNode(y,kk,N); qv={1,1,b}; if(b>=0) return b; V r{1,1,-1}; u64 ns=nodeStop; nodeStop=nodes+bud; stopf=false; tend=te; if(FS.empty()) FS.emplace_back(); fbuild(FS[0],N,y); mid(y,INF,INF,r,kk,0); nodeStop=ns; stopf=false; qv=r; return r.box; }
  int DM=8; u64 nD=0; unordered_map<u64,pair<int,int>,H> f3; map<int,u64> fR; double Q3=60,R3=1500,L3=1000;
  int solve3(int y,int dep){ int b=stat(y); if(b>=0) return b; if(now()>te){stop=true;return -1;} ncall++; md=max<size_t>(md,dep); int rem=DM-dep;
    static Norm N; u64 kk=0; b=evalNode(y,kk,N); if(b>=0) return b; auto it=f3.find(kk); if(it!=f3.end()&&it->second.first>=ep&&it->second.second>=rem) return -1; auto bad=[&](){ if(stop) return -1; f3[kk]={ep,rem}; nfail++; return -1; };
    bool rp=!fr[KL3[0]]; b=quickV(y,(u64)((rp?R3:Q3)*ep)); if(b>=0) return b; if(rp){ nR++; fR[y]++; if(VB){ fprintf(stderr,"R ep%d %.1f y%d :",ep,te-now(),y); for(int g:path) fprintf(stderr," %d",g); fprintf(stderr,"\n"); } return bad(); }
    if(rem<=0){ nD++; fs[y]++; return bad(); }
    int bx=low(1,[&]{ return quickV(y,(u64)(L3*ep)); }); if(now()>te) stop=true; if(stop) return -1; if(bx<0){ nunk++; return bad(); } if(ok(boxes[bx])) return bx; int e=boxes[bx].res;
    struct Q{ int g; u32 s; }; vector<Q> c; vector<Ch> dn; 
    for(int g:outE[y]) if(fr[g]){ dec(g); int z=to[g]; int q=stat(z); if(q<0){ int lv=-1; if(e==1){ if(g==KL3[0]) lv=-1; else { int cb=low(1,[&]{ return quickV(z,(u64)(L3*ep/2)); }); lv=cb<0?-1:boxes[cb].res; } } if(e==0||lv==0||(lv<0&&ep>=8)||(lv==1&&ep>=8)){ q=quickV(z,(u64)(Q3*ep/3)); if(q<0) c.push_back({g,e==1?(lv==0?0:1<<20)+qv.d:INF-qv.p}); } } inc(g); if(now()>te) stop=true; if(stop) return -1; if(q>=0){ if(boxes[q].res==0) return solvedW(y,g,q); dn.push_back({g,0,0,0,q}); } }
    sort(c.begin(),c.end(),[](const Q&a,const Q&b){return a.s<b.s;}); int nt=0;
    for(auto&x:c){ int g=x.g; if(e==1&&++nt>3+ep) break; dec(g); path.push_back(g); int q=solve3(to[g],dep+1); path.pop_back(); inc(g); if(stop) return -1; if(q>=0&&boxes[q].res==0){ if(e==0) nsur++; return solvedW(y,g,q); } if(q<0&&e==0) return bad(); if(q>=0) dn.push_back({g,0,0,0,q}); }
    if(e==0||(int)dn.size()>0){ bool all=true; for(int g:outE[y]) if(fr[g]){ bool f=false; for(auto&d:dn) if(d.g==g) f=true; if(!f) all=false; } if(all) return solvedL(y,dn); }
    return bad(); }
  int run3(int y,double secs){ te=now()+secs; stop=false; if(f3.size()>5000000) f3.clear(); path.clear(); ep=ep30; DM=dm0; int b=-1; while(!stop){ fs.clear(); fR.clear(); nR=nD=nfail=0; double t0=now(); b=solve3(y,0); if(b>=0) return b; fprintf(stderr,"ep %d D %d %.1fs fail %llu Rfail %llu depth %llu nodes %llu boxes %zu:",ep,DM,now()-t0,(unsigned long long)nfail,(unsigned long long)nR,(unsigned long long)nD,(unsigned long long)nodes,boxes.size()); vector<pair<u64,int>> v; for(auto&p:fs) v.push_back({p.second,p.first}); sort(v.rbegin(),v.rend()); for(size_t i=0;i<v.size()&&i<12;i++) fprintf(stderr," %d:%llu",v[i].second,(unsigned long long)v[i].first); fprintf(stderr,"\n"); if(!stop){ DM+=DI; if(ep<EM) ep++; else if(DM>60) { DM=20; EM*=2; } ep30=ep; dm0=DM; } } return -1; }
  int ep30=1,dm0=8,DI=getenv("DI")?atoi(getenv("DI")):3,EM=getenv("EM")?atoi(getenv("EM")):5;
  int run2(int y,double secs,int ep0){ te=now()+secs; stop=false; fail.clear(); fs.clear(); fp=0; path.clear(); ep=ep0; int b=-1; while(!stop){ b=solve2(y,0); if(b>=0) return b; fprintf(stderr,"ep %d done %.1f fail %llu Rfail %llu nodes %llu boxes %zu:",ep,te-now(),(unsigned long long)nfail,(unsigned long long)nR,(unsigned long long)nodes,boxes.size()); vector<pair<u64,int>> v; for(auto&p:fs) v.push_back({p.second,p.first}); sort(v.rbegin(),v.rend()); for(size_t i=0;i<v.size()&&i<12;i++) fprintf(stderr," %d:%llu",v[i].second,(unsigned long long)v[i].first); fprintf(stderr,"\n"); fs.clear(); fp=0; ep*=2; if(ep>4096) break; } return -1; }
  int run(int y,double secs){ te=now()+secs; stop=false; fail.clear(); ep=1; int b=-1; while(!stop){ b=solve(y,hub.size(),0); if(b>=0) return b; ep*=2; if(ep>4096) break; } return -1; }
} rpr;
void dump2(vector<int> st,unordered_set<int> seen,FILE*f){ while(!st.empty()){ int b=st.back(); st.pop_back(); auto&B=boxes[b]; fprintf(f,"%d %d %d %d",b,BY[b],(int)B.res,(int)B.n); for(int i=0;i<B.n;i++){auto&c=pool[B.off+i]; fprintf(f," %u,%d,%d",c.g,(int)c.lb,c.ub==UI?-1:(int)c.ub);} fprintf(f," |"); for(auto&k:KD[b]){ fprintf(f," %d,%d",k.first,k.second); if(seen.insert(k.second).second) st.push_back(k.second);} fprintf(f,"\n"); } }
void dump(int root,FILE*f){ dump2({root},{root},f); }
int main(int a,char**v){ double secs=atof(v[1]); MAXTT=atof(v[2])*1e6; SCAN=atoi(v[3]); LEMMA=atoi(v[4]); GEN=a>5?atoi(v[5]):1; PC=a>6?atoi(v[6]):0; LA=a>7?atoi(v[7]):0; SUM=a>8?atoi(v[8]):0; NW=a>9?atoi(v[9]):0; NL=a>10?atoi(v[10]):0; if(a>11) NCAP=atoi(v[11]); if(a>12) NLIM=atoi(v[12]); if(scanf("%d %d",&S,&E)!=2) return 1; if(E>2048) return 3; src.resize(E);to.resize(E);outE.resize(S);inE.resize(S);cap_.resize(E);fr.resize(E);
  for(int g=0;g<E;g++){int k,c,f; scanf("%d",&k); src[g].resize(k); for(int&s:src[g]){scanf("%d",&s);outE[s].push_back(g);} scanf("%d %d %d",&to[g],&c,&f); cap_[g]=c;fr[g]=f;inE[to[g]].push_back(g); if(c>63)return 2;}
  mt19937_64 r(7); Z.resize(E); for(auto&z:Z)for(auto&x:z)x=r(); ZV.resize(S); for(auto&x:ZV)x=r(); zat.assign(E,-1); IX[0].resize(S);IX[1].resize(S); for(int g=0;g<E;g++){ HH^=Z[g][fr[g]]; if(!fr[g]){ zst[g>>6]|=1ull<<(g&63); zadd(g);} }
  sole.assign(S,-1); lemBox.assign(S,-1);deadB.assign(S,-1); for(int y=0;y<S;y++){ int l=-1,n=0; for(int g:inE[y]) for(int s:src[g]) if(s==y){l=g;n++;break;} if(n==1&&cap_[l]==1&&src[l].size()==1) sole[y]=l; }
  AllB[0].resize(S);AllB[1].resize(S);Bk[0].resize((size_t)S*E);Bk[1].resize((size_t)S*E);uat.assign(E,-1);for(int g=0;g<E;g++)if(fr[g]<cap_[g]){uat[g]=usedL.size();usedL.push_back(g);} wn.assign(S,0);ln_.assign(S,0);L[0].resize(S);L[1].resize(S); mg.init(); clo.init(); if(getenv("CHK")) CHK=1; for(int y=0;y<S;y++){ bool l=false; for(int g:inE[y]) for(int x:src[g]) if(x==y) l=true; if(l) loopS.push_back(y); } T.reserve(1<<20);
  int q; double t00=now(); while(scanf("%d",&q)==1){ if(q==-1){ int y; scanf("%d",&y); for(int r=0;r<2;r++) for(u32 id:AllB[r][y]){ const Box&b=boxes[id]; printf("B %d",r); for(int i=0;i<b.n;i++){const C&c=pool[b.off+i]; printf(" %u,%d,%d",c.g,(int)c.lb,c.ub==UI?-1:(int)c.ub);} puts(""); } puts("E"); fflush(stdout); continue; } if(q==-3){ char fn[512]; if(scanf("%511s",fn)!=1) return 1; FILE*f=fopen(fn,"w"); vector<int> st; unordered_set<int> seen; int m; if(scanf("%d",&m)!=1) return 1; while(m--){int x; if(scanf("%d",&x)!=1) return 1; if(seen.insert(x).second) st.push_back(x);} dump2(st,seen,f); fclose(f); puts("D"); fflush(stdout); continue; } if(q==-11){ int nw; if(scanf("%d",&nw)!=1) return 1; WD.clear(); T.clear(); while(nw--){ World w; w.bd.assign(S,0); w.sp.assign(E,0); int n,a,b,c; if(scanf("%d",&n)!=1) return 1; while(n--){ if(scanf("%d %d %d",&a,&b,&c)!=3) return 1; w.c.push_back({a,b,c}); } if(scanf("%d",&n)!=1) return 1; while(n--){ if(scanf("%d %d",&a,&b)!=2) return 1; w.bd[a]=b; w.bl.push_back(a);} if(scanf("%d",&n)!=1) return 1; while(n--){ if(scanf("%d",&a)!=1) return 1; w.sp[a]=1; w.spl.push_back(a);} WD.push_back(w);} continue; } if(q==-8){ int n,x; if(scanf("%d",&n)!=1) return 1; rpr.KL.clear(); while(n--){ if(scanf("%d",&x)!=1) return 1; rpr.KL.push_back(x);} continue; } if(q==-10){ int m; if(scanf("%d",&m)!=1) return 1; vector<int> st; vector<u8> keep(boxes.size(),0); while(m--){int x; if(scanf("%d",&x)!=1) return 1; if(!keep[x]){keep[x]=1;st.push_back(x);} } while(!st.empty()){ int b=st.back(); st.pop_back(); for(auto&k:KD[b]) if(!keep[k.second]){keep[k.second]=1;st.push_back(k.second);} } size_t n=0; for(int r=0;r<2;r++){ for(auto&v:L[r]) v.clear(); for(auto&v:Bk[r]) v.clear(); for(auto&v:AllB[r]) v.clear(); IX[r].assign(S,Idx()); } for(size_t b=0;b<boxes.size();b++) if(keep[b]){ n++; int y=BY[b],res=boxes[b].res; AllB[res][y].push_back(b); ixadd(res,y,b); int w=-1; size_t ws=0; for(int i=0;i<boxes[b].n;i++){ const C&c=pool[boxes[b].off+i]; if(c.ub!=UI){ size_t z=Bk[res][y*E+c.g].size(); if(w<0||z<ws){w=c.g;ws=z;} } } if(w<0) L[res][y].push_back(b); else Bk[res][y*E+w].push_back(b); } T.clear(); printf("K %zu\n",n); fflush(stdout); continue; } if(q==-9){ int n,x; if(scanf("%d",&n)!=1) return 1; rpr.KL3.clear(); while(n--){ if(scanf("%d",&x)!=1) return 1; rpr.KL3.push_back(x);} continue; } if(q==-7){ int y,np,nh; double sc,b0,bq,bf; if(scanf("%d %lf %lf %lf %lf %d",&y,&sc,&b0,&bq,&bf,&nh)!=6) return 1; rpr.hub.resize(nh); for(auto&p:rpr.hub) if(scanf("%d %d",&p.first,&p.second)!=2) return 1; if(scanf("%d",&np)!=1) return 1; vector<int> pr(np); for(int&x:pr){scanf("%d",&x);play(x);} rpr.B0=b0;rpr.BQ=bq;rpr.BF=bf; rpr.lv.assign(nh+1,0); rpr.nfail=rpr.nsur=rpr.nunk=0; rpr.md=0; double t0=now(); u64 n0=nodes; rpr.VB=getenv("VB")?atoi(getenv("VB")):0; int b=nh==1&&rpr.hub[0].second==3?(getenv("R3")?rpr.run3(y,sc):rpr.run2(y,sc,1)):rpr.run(y,sc); printf("%s rep nodes %llu boxes %zu ep %d fail %llu sur %llu unk0 %llu dep %zu lv",b<0?"?":boxes[b].res?"W":"L",(unsigned long long)(nodes-n0),boxes.size(),rpr.ep,(unsigned long long)rpr.nfail,(unsigned long long)rpr.nsur,(unsigned long long)rpr.nunk,rpr.md); for(u64 x:rpr.lv) printf(" %llu",(unsigned long long)x); printf(" %.1fs\n",now()-t0); fflush(stdout); for(int i=np-1;i>=0;i--) undo(pr[i]); continue; } if(q==-2){ if(scanf("%lf",&secs)!=1) return 1; continue; } if(q==-4){ int n,x; double bu; if(scanf("%d",&n)!=1) return 1; HUB.clear(); while(n--){ if(scanf("%d",&x)!=1) return 1; HUB.push_back(x);} if(scanf("%d %d %d %lf",&KW,&KL,&OMODE,&bu)!=4) return 1; OBUD=bu; OM.clear(); T.clear(); continue; } // query: root npre groups.. (played before)
    int np; scanf("%d",&np); vector<int> pr(np); for(int&x:pr){scanf("%d",&x);play(x);} double t0=now(); tend=t0+secs; stopf=false; u64 n0=nodes; Norm N0; u64 k0=0; int b=evalNode(q,k0,N0); V R{0,0,b}; if(b<0){ if(FS.empty()) FS.emplace_back(); fbuild(FS[0],N0,q); mid(q,INF,INF,R,k0,0); } 
    if(getenv("OST")) fprintf(stderr,"orc %llu unk %llu flip %llu onodes %llu\n",(unsigned long long)orcN,(unsigned long long)orcU,(unsigned long long)orcF,(unsigned long long)onodes); printf("%s mism %llu redo %llu nodes %llu tt %zu boxes %zu avg %.1f scan/lookup %.0f hit %.2f %.1fs p %u d %u rootbox %d",R.box<0?"?":boxes[R.box].res?"W":"L",(unsigned long long)mism,(unsigned long long)redo,(unsigned long long)(nodes-n0),T.size(),boxes.size(),pool.size()/(double)max<size_t>(1,boxes.size()),scans/(double)max<u64>(1,lookups),hits/(double)max<u64>(1,lookups),now()-t0,R.p,R.d,R.box<0?0:boxes[R.box].n);
    if(R.box>=0){ printf(" id %d :",R.box); for(int i=0;i<boxes[R.box].n;i++){C c=pool[boxes[R.box].off+i];printf(" %u,%d,%d",c.g,c.lb,c.ub);} } puts(""); fflush(stdout); if(getenv("DUMP")&&R.box>=0){ FILE*f=fopen(getenv("DUMP"),"a"); fprintf(f,"R %d\n",R.box); dump(R.box,f); fclose(f);} for(int i=np-1;i>=0;i--) undo(pr[i]); } }

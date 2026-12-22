// df-pn with GENERALISED PROOFS.  A solved node yields a box: intervals [lb,ub] on the free counts of a few word groups; every position with the same
// syllable whose counts lie in the box has the same result.  Raw rules + one lemma (sole loop, no door left -> receiver wins), which has its own box.
// input: S E ; per group: k src.. target count free ; then root ; args: secs maxnodes(M) scan useLemma
#include <bits/stdc++.h>
#include <time.h>
using namespace std; typedef uint8_t u8; typedef uint32_t u32; typedef uint64_t u64;
static double now(){timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
int S,E,ROOT; vector<vector<int>> src,outE,inE; vector<int> to; vector<u8> cap_,fr; vector<int> sole; // sole[y]=unique loop group playable only at y with cap 1, or -1
struct C{u32 g; u8 lb,ub;}; const u8 UI=255;
struct Box{u32 off; uint16_t n; u8 res;};        // res 0 = receiver loses, 1 = receiver wins
vector<C> pool; vector<Box> boxes; vector<vector<u32>> L[2]; // L[res][syllable] -> box ids
int SCAN=3000,LEMMA=1; double tend; bool stopf=false; u64 nodes=0,hits=0,scans=0,lookups=0; size_t MAXTT;
const u32 INF=1u<<30; struct V{u32 p,d;int box;}; 
struct H{size_t operator()(u64 k)const{return k;}}; unordered_map<u64,V,H> T; vector<array<u64,64>> Z; vector<u64> ZV; u64 HH=0;
inline bool ok(const Box&b){ const C*c=&pool[b.off]; for(int i=0;i<b.n;i++) if(fr[c[i].g]<c[i].lb||fr[c[i].g]>c[i].ub) return false; return true; }
int find(int y){ lookups++; int best=-1; for(int r=0;r<2;r++){ auto&v=L[r][y]; int n=min<int>(v.size(),SCAN); for(int i=0;i<n;i++){ // newest / most used first (stored from the back)
      int k=v.size()-1-i; scans++; if(ok(boxes[v[k]])){ int id=v[k]; hits++; if(i>8){ swap(v[k],v[v.size()-1-i/2]); } return id; } } } return best; }
int GEN=1,PC=0; vector<float> wn,ln_; inline u32 pri(int y,bool win){ float r=(wn[y]+1)/(wn[y]+ln_[y]+2); return (u32)(PC*(win?1-r:r)*2); } int findRes(int y,int r,int lim){ auto&v=L[r][y]; int best=-1; u32 bn=1e9; int n=min<int>(v.size(),lim); for(int i=0;i<n;i++){ u32 id=v[v.size()-1-i]; if(boxes[id].n<bn&&ok(boxes[id])){best=id;bn=boxes[id].n;} } return best; }
vector<C> tmp; vector<int> pos; vector<int> stampg; int stampc=0; // scratch for merging
struct M{ // merger
  vector<C> v; vector<int> at; M():at(){} void init(){at.assign(E,-1);v.clear();} void clear(){for(auto&c:v)at[c.g]=-1;v.clear();}
  void add(u32 g,int lb,int ub){ if(ub>=cap_[g]) ub=UI; if(lb<=0&&ub==UI) return; int i=at[g]; if(i<0){at[g]=v.size();v.push_back({g,(u8)max(lb,0),(u8)ub});} else {v[i].lb=max<int>(v[i].lb,lb);v[i].ub=min<int>(v[i].ub,ub);} }
  void child(const Box&b,int g){ bool sg=false; for(int i=0;i<b.n;i++){C c=pool[b.off+i]; if((int)c.g==g){ add(g,c.lb?c.lb+1:0,c.ub==UI?UI:c.ub+1); } else add(c.g,c.lb,c.ub);} }
  int cost(const Box&b,int g){ int s=0; for(int i=0;i<b.n;i++){C c=pool[b.off+i]; int j=at[c.g]; if(j<0) s++; else if(c.lb>v[j].lb||c.ub<v[j].ub) s++; } return s; }
  int store(int y,int res){ Box b; b.off=pool.size(); b.n=v.size(); b.res=res; pool.insert(pool.end(),v.begin(),v.end()); boxes.push_back(b); (res?wn:ln_)[y]+=1; L[res][y].push_back(boxes.size()-1); return boxes.size()-1; }
} mg;
vector<int> lemBox; 
int lemma(int y){ int l=sole[y]; if(l<0||!fr[l]) return -1; for(int g:inE[y]) if(g!=l&&fr[g]) return -1; if(lemBox[y]>=0) return lemBox[y]; mg.clear(); mg.add(l,1,UI); for(int g:inE[y]) if(g!=l) mg.add(g,0,0); return lemBox[y]=mg.store(y,1); }
inline void play(int g){ HH^=Z[g][fr[g]]; fr[g]--; HH^=Z[g][fr[g]]; } inline void undo(int g){ HH^=Z[g][fr[g]]; fr[g]++; HH^=Z[g][fr[g]]; }
int stat(int y){ // box id if statically known
  bool any=false; for(int g:outE[y]) if(fr[g]){any=true;break;} if(!any){ mg.clear(); for(int g:outE[y]) mg.add(g,0,0); int f=-1; for(u32 id:L[0][y]) if(ok(boxes[id])){f=id;break;} return f>=0?f:mg.store(y,0); }
  if(LEMMA){int l=lemma(y); if(l>=0) return l;} return find(y); }
struct Ch{int g; u64 k; u32 p,d; int box;}; vector<pair<int,int>> Late;
int solvedW(int y,int g,int cb){ if(GEN){ int bn=boxes[cb].n; for(int q:outE[y]) if(fr[q]){ HH^=0; fr[q]--; int b=findRes(to[q],0,400); fr[q]++; if(b>=0&&boxes[b].n<bn){bn=boxes[b].n;g=q;cb=b;} } } mg.clear(); mg.child(boxes[cb],g); mg.add(g,1,UI); return mg.store(y,1); }
int solvedL(int y,vector<Ch>&c){ vector<pair<int,int>> ex; if(GEN) for(int g:outE[y]) if(!fr[g]){ int b=findRes(to[g],1,400); if(b>=0) ex.push_back({g,b}); } if(GEN) for(auto&x:c){ fr[x.g]--; int b=findRes(to[x.g],1,400); fr[x.g]++; if(b>=0&&boxes[b].n<boxes[x.box].n) x.box=b; }
  mg.clear(); for(int g:outE[y]) if(!fr[g]){ int b=-1; for(auto&e:ex) if(e.first==g) b=e.second; if(b<0) mg.add(g,0,0); else { bool bad=false; for(int i=0;i<boxes[b].n;i++) if((int)pool[boxes[b].off+i].g==g) bad=true; if(bad) mg.add(g,0,0); else Late.push_back({g,b}); } }

  // greedy: children with few constraints first
  sort(c.begin(),c.end(),[&](const Ch&a,const Ch&b){return boxes[a.box].n>boxes[b.box].n;}); for(auto&x:c) mg.child(boxes[x.box],x.g);
  for(auto&e:Late){ int extra=mg.cost(boxes[e.second],e.first); if(extra<=1) mg.child(boxes[e.second],e.first); else mg.add(e.first,0,0); } Late.clear(); return mg.store(y,0); }
// p = proof number that receiver at y wins, d = that he loses
void mid(int y,u32 tp,u32 td,V&res){ nodes++; if((nodes&255)==0&&(now()>tend||T.size()>MAXTT||pool.size()>1200000000ull)) stopf=true;
  u64 K=HH^ZV[y]; vector<Ch> c; for(int g:outE[y]) if(fr[g]){ play(g); int b=stat(to[g]); Ch x{g,HH^ZV[to[g]],1,1,b}; if(b>=0){ if(boxes[b].res==0){ undo(g); res={0,INF,solvedW(y,g,b)}; T[K]=res; return; } x.p=0;x.d=INF; } else { int o=0; for(int q:outE[to[g]]) o+=fr[q]>0; x.d=max(1,o); if(PC){ x.p=1+pri(to[g],true); x.d+=pri(to[g],false);} } undo(g); c.push_back(x); }
  while(true){ u32 b1=INF,b2=INF,mx=0; int bi=-1,k=0; bool re=false;
    for(size_t i=0;i<c.size();i++){ auto&x=c[i]; if(x.box<0){ auto it=T.find(x.k); if(it!=T.end()){x.p=it->second.p;x.d=it->second.d;x.box=it->second.box;} }
      if(x.box>=0&&boxes[x.box].res==1) continue; if(x.box>=0){ res={0,INF,solvedW(y,x.g,x.box)}; T[K]=res; return; }
      k++; mx=max(mx,x.p); if(x.d<b1||(x.d==b1&&x.p<c[bi].p)){b2=b1;b1=x.d;bi=i;} else b2=min(b2,x.d); }
    if(!k){ res={INF,0,solvedL(y,c)}; T[K]=res; return; }
    u32 P=min(b1,INF-1),D=min<u32>(INF-1,mx+k-1); if(P>=tp||D>=td||stopf){ res={P,D,-1}; T[K]=res; return; }
    u32 cp=td>=INF?INF:td-(k-1), cd=min<u32>(tp,b2>=INF?INF:b2+b2/4+1); Ch&x=c[bi]; play(x.g); 
    int b=stat(to[x.g]); V r; if(b>=0) r={boxes[b].res?0:INF,boxes[b].res?INF:0,b}; else mid(to[x.g],cp,cd,r); undo(x.g); x.p=r.p;x.d=r.d;x.box=r.box; if(stopf&&x.box<0){res={P,D,-1};T[K]=res;return;} } }
int main(int a,char**v){ double secs=atof(v[1]); MAXTT=atof(v[2])*1e6; SCAN=atoi(v[3]); LEMMA=atoi(v[4]); GEN=a>5?atoi(v[5]):1; PC=a>6?atoi(v[6]):0; if(scanf("%d %d",&S,&E)!=2) return 1; src.resize(E);to.resize(E);outE.resize(S);inE.resize(S);cap_.resize(E);fr.resize(E);
  for(int g=0;g<E;g++){int k,c,f; scanf("%d",&k); src[g].resize(k); for(int&s:src[g]){scanf("%d",&s);outE[s].push_back(g);} scanf("%d %d %d",&to[g],&c,&f); cap_[g]=c;fr[g]=f;inE[to[g]].push_back(g); if(c>63)return 2;}
  mt19937_64 r(7); Z.resize(E); for(auto&z:Z)for(auto&x:z)x=r(); ZV.resize(S); for(auto&x:ZV)x=r(); for(int g=0;g<E;g++) HH^=Z[g][fr[g]];
  sole.assign(S,-1); lemBox.assign(S,-1); for(int y=0;y<S;y++){ int l=-1,n=0; for(int g:inE[y]) for(int s:src[g]) if(s==y){l=g;n++;break;} if(n==1&&cap_[l]==1&&src[l].size()==1) sole[y]=l; }
  wn.assign(S,0);ln_.assign(S,0);L[0].resize(S);L[1].resize(S); mg.init(); T.reserve(1<<20);
  int q; double t00=now(); while(scanf("%d",&q)==1){ // query: root npre groups.. (played before)
    int np; scanf("%d",&np); vector<int> pr(np); for(int&x:pr){scanf("%d",&x);play(x);} double t0=now(); tend=t0+secs; stopf=false; u64 n0=nodes; int b=stat(q); V R{0,0,b}; if(b<0) mid(q,INF,INF,R); 
    printf("%s nodes %llu tt %zu boxes %zu avg %.1f scan/lookup %.0f hit %.2f %.1fs p %u d %u rootbox %d",R.box<0?"?":boxes[R.box].res?"W":"L",(unsigned long long)(nodes-n0),T.size(),boxes.size(),pool.size()/(double)max<size_t>(1,boxes.size()),scans/(double)max<u64>(1,lookups),hits/(double)max<u64>(1,lookups),now()-t0,R.p,R.d,R.box<0?0:boxes[R.box].n);
    if(R.box>=0){ printf(" :"); for(int i=0;i<boxes[R.box].n;i++){C c=pool[boxes[R.box].off+i];printf(" %u,%d,%d",c.g,c.lb,c.ub);} } puts(""); fflush(stdout); for(int i=np-1;i>=0;i--) undo(pr[i]); } }

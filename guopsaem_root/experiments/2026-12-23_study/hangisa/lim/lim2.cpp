// lim : 내 단어만 제한한 판. 우리(P)는 f=1 인 묶음만, 상대는 모든 묶음을 쓴다. 쓴 단어는 둘 다 정확히 센다(잊지 않는다).
// 입력: 글자수 첫글자수 묶음수 / 글자마다 k h.. / 묶음마다 h to cnt f / 시작글자 차례(0=상대,1=우리) 방식 초 칸(2의 제곱) 정책파일(또는 -) 씨앗
// 방식 0: 주어진 f 로 한 번 풀기. 1: 지면 진 길 전체를 보고 단어를 하나 더하기. 2: 마지막에 막힌 자리의 단어만 더하기. 3: 아무 단어나 더하기(견줄 기준)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned u32; const u32 INF=1000000000;
int S,Hn,E; vector<vector<int>> H,out; vector<int> hh,to_,f; vector<short> c,c0; vector<u64> Zy; vector<array<u64,64>> Zg; u64 K=0; double TL; bool ST=false; u64 nd=0; clock_t T0; mt19937 RG;
double el(){ return double(clock()-T0)/CLOCKS_PER_SEC; }
struct En{u64 k; u32 p,d; short g; char res; char pad;}; vector<En> T; u64 MK;
En* look(u64 k){ u64 i=k&MK; for(int j=0;j<8;j++){ En&e=T[(i+j)&MK]; if(e.k==k) return &e; } return nullptr; }
void put(u64 k,u32 p,u32 d,int g,bool sure){ u64 i=k&MK; En*b=nullptr; for(int j=0;j<8;j++){ En&e=T[(i+j)&MK]; if(e.k==k||!e.k){ b=&e; break; } if(!b||(u64)min(e.p,e.d)+(e.res?INF:0)+max(e.p,e.d)/1000<(u64)min(b->p,b->d)+(b->res?INF:0)+max(b->p,b->d)/1000) b=&e; } *b={k,p,d,(short)g,(char)sure,0}; }
inline u64 key(int y,int t){ return (K^Zy[y*2+t])|1; }
void use(int g){ K^=Zg[g][c[g]]; c[g]--; K^=Zg[g][c[g]]; } void undo(int g){ K^=Zg[g][c[g]]; c[g]++; K^=Zg[g][c[g]]; }
inline bool can(int g,int who){ return c[g]>0&&(who==0||f[g]==1); }
vector<char> lab,cA,cB; vector<short> sup;
// 쉬운 판정. side=1 우리 승. 이름표는 안쪽부터 붙으므로 그대로 따라가면 반드시 끝난다. 이기는 쪽 받침 단어의 첫 글자와 지는 쪽이 쓸 첫 글자가 겹치면 붙이지 않는다
int closure(int y,int t,int side,int&mv){
  fill(lab.begin(),lab.end(),0); fill(cA.begin(),cA.end(),0); fill(cB.begin(),cB.end(),0); int A=side,B=1-side; bool ch=true;
  while(ch){ ch=false; for(int s=0;s<S;s++) if(!lab[s]){ bool all=true; for(int h:H[s]){ bool any=false; for(int g:out[h]) if(can(g,B)){ any=true; if(lab[to_[g]]!=1){ all=false; break; } } if(any&&cA[h]) all=false; if(!all) break; }
      if(all){ lab[s]=2; for(int h:H[s]) cB[h]=1; ch=true; if(s==y&&t==B) return 1; continue; }
      for(int h:H[s]) if(!cB[h]){ for(int g:out[h]) if(can(g,A)&&lab[to_[g]]==2){ lab[s]=1; sup[s]=g; cA[h]=1; ch=true; break; } if(lab[s]) break; }
      if(lab[s]==1&&s==y&&t==A){ mv=sup[s]; return 1; } } }
  return 0; }
int ev(int y,int t,int&mv){ mv=-1; if(closure(y,t,1,mv)) return 1; if(closure(y,t,0,mv)) return 0; return -1; }
vector<int> hist; int MODE=0; struct M{int g; u64 k; u32 p,d;};
void mid(int y,int t,u32 tp,u32 td,u32&P,u32&D){ u64 k0=key(y,t); nd++; if((nd&63)==0&&el()>TL) ST=true;
  vector<M> m; for(int h:H[y]) for(int g:out[h]) if(can(g,t)){ use(g); u64 k=key(to_[g],1-t); En*e=look(k); u32 p=1,d=1; if(e){p=e->p;d=e->d;} else { int mv; int r=ev(to_[g],1-t,mv); if(r==1){p=0;d=INF;} else if(r==0){p=INF;d=0;} else { int n=0; for(int h2:H[to_[g]]) for(int g2:out[h2]) n+=can(g2,1-t); if(1-t==0) p=max(1,n/4); else d=max(1,n/4); } if(r<0&&(MODE==4||MODE==5)&&!hist[g]&&(t==1||MODE==5)){ if(t==1) p+=3; else d+=3; } put(k,p,d,mv,r>=0); } undo(g); m.push_back({g,k,p,d}); }
  while(true){ u64 sp=0,sd=0; u32 mp=INF,md=INF,m2=INF; int b=-1;
    for(size_t i=0;i<m.size();i++){ auto&x=m[i]; if(t==1){ sd=min<u64>(INF,sd+x.d); if(x.p<mp||(x.p==mp&&b>=0&&x.d<m[b].d)){ m2=mp; mp=x.p; b=i; } else m2=min(m2,x.p); } else { sp=min<u64>(INF,sp+x.p); if(x.d<md||(x.d==md&&b>=0&&x.p<m[b].p)){ m2=md; md=x.d; b=i; } else m2=min(m2,x.d); } }
    if(t==1){ P=mp; D=m.empty()?0:(mp==0?INF:(u32)sd); if(m.empty()) P=INF; } else { D=md; P=m.empty()?0:(md==0?INF:(u32)sp); if(m.empty()) D=INF; }
    if(P==0||D==0||P>=tp||D>=td||ST){ if(!ST||P==0||D==0) put(k0,P,D,b>=0?m[b].g:-1,P==0||D==0); if(b>=0&&((t==1&&P==0)||(t==0&&D==0))) hist[m[b].g]++; return; }
    M&x=m[b]; u32 np,ndv; if(t==1){ np=min<u64>(tp,(u64)m2+1+m2/4); ndv=min<u64>(INF,(u64)td-D+x.d); } else { ndv=min<u64>(td,(u64)m2+1+m2/4); np=min<u64>(INF,(u64)tp-P+x.p); }
    use(x.g); mid(to_[x.g],1-t,np,ndv,x.p,x.d); undo(x.g); } }
int solve(int y,int t){ u32 P=1,D=1; int mv; int r=ev(y,t,mv); if(r>=0) return r; mid(y,t,INF,INF,P,D); return P==0?1:D==0?0:-1; }
int moveOf(int y,int t){ // 이긴 쪽의 수. 표에서 밀려났으면 그 자리만 다시 푼다
  int mv; int r=ev(y,t,mv); if(r==t) return mv; En*e=look(key(y,t)); u32 want0=0; if(e&&(t==1?e->p:e->d)==want0&&e->g>=0) return e->g;
  for(int h:H[y]) for(int q:out[h]) if(can(q,t)){ use(q); En*z=look(key(to_[q],1-t)); int m2; bool ok=z&&(t==1?z->p:z->d)==0; if(!ok) ok=ev(to_[q],1-t,m2)==t; undo(q); if(ok) return q; }
  if(solve(y,t)!=t) return -1; e=look(key(y,t)); return e?e->g:-1; }
// 증명을 끝까지 펼쳐 잰다
typedef vector<u64> BS; int BW; struct Nd{ int y,t; BS need,used; int dep; }; unordered_map<u64,int> id; vector<Nd> N; u64 cap=400000; FILE*PF=nullptr; bool big=false;
int walk(int y,int t){ u64 k=key(y,t); auto it=id.find(k); if(it!=id.end()) return it->second; if(N.size()>=cap||el()>TL+20){ big=true; return -1; } int me=N.size(); id[k]=me; N.push_back({y,t,BS(BW,0),BS(BW,0),0}); BS u(BW,0); for(int g=0;g<E;g++) if(c[g]<c0[g]) u[g>>6]|=1ull<<(g&63); N[me].used=u; BS nn(BW,0); int dp=0;
  if(t==1){ int g=moveOf(y,1); if(g<0){ big=true; return me; } if(PF){ fprintf(PF,"%d",y); for(int q=0;q<E;q++) if(c[q]<c0[q]) fprintf(PF," %d:%d",q,c0[q]-c[q]); fprintf(PF," > %d\n",g); } use(g); int r=walk(to_[g],0); undo(g); if(r>=0){ nn=N[r].need; dp=N[r].dep; } nn[g>>6]|=1ull<<(g&63); dp++; }
  else for(int h:H[y]) for(int g:out[h]) if(c[g]>0){ use(g); int r=walk(to_[g],1); undo(g); if(r>=0){ for(int i=0;i<BW;i++) nn[i]|=N[r].need[i]; dp=max(dp,N[r].dep); } if(big) return me; }
  N[me].need=nn; N[me].dep=dp; return me; }
int pc(const BS&a){ int n=0; for(u64 x:a) n+=__builtin_popcountll(x); return n; }
void measure(int y,int t){ id.clear(); N.clear(); big=false; int r=walk(y,t); if(big){ printf("잼 너무큼 %zu\n",N.size()); return; } map<pair<int,int>,BS> R; for(auto&n:N){ auto&b=R[{n.y,n.t}]; if(b.empty()) b.assign(BW,0); for(int i=0;i<BW;i++) b[i]|=n.used[i]; }
  int mx=0; double av=0; set<vector<u64>> L; for(auto&n:N){ auto&b=R[{n.y,n.t}]; BS q(BW+1); for(int i=0;i<BW;i++) q[i]=n.need[i]&b[i]; q[BW]=n.y*2+n.t; int k=0; for(int i=0;i<BW;i++) k+=__builtin_popcountll(q[i]); mx=max(mx,k); av+=k; L.insert(q); }
  printf("잼 자리 %zu 전략단어 %d 한판최대 %d 기억최대 %d 기억평균 %.2f 묶은자리 %zu |",N.size(),pc(N[r].need),N[r].dep,mx,av/N.size(),L.size()); for(int g=0;g<E;g++) if(N[r].need[g>>6]>>(g&63)&1) printf(" %d",g); puts(""); }
// 진 길 전체를 훑는다. 상대는 이기는 수 하나, 우리는 가진 단어 모두. 뿌리 무게 1 을 우리 갈래에 고르게 나눈다
struct Lk{ double m; int y; }; vector<double> sc,sc2,sc3; unordered_map<u64,double> Mm; vector<pair<double,int>> lastc; int lastDep; u64 rn;
void add(vector<pair<double,int>>&cd){ for(auto&q:cd) (q.first>=3?sc:q.first>=2?sc2:sc3)[q.second]+=q.first>=3?1:q.first>=2?q.first-2:1; }
int best(){ for(auto*v:{&sc,&sc2,&sc3}){ double b=0; int w=-1; for(int g=0;g<E;g++) if(f[g]!=1&&(*v)[g]>b){ b=(*v)[g]; w=g; } if(w>=0) return w; } return -1; }
unordered_set<u64> sn; int full(int y,int t){ if(!sn.insert(key(y,t)).second||sn.size()>200000) return -1; if(t==0){ int g=moveOf(y,0); if(g<0) return -1; use(g); int r=full(to_[g],1); undo(g); return r; } for(int h:H[y]) for(int g:out[h]) if(c[g]>0&&f[g]!=1) return g; for(int h:H[y]) for(int g:out[h]) if(can(g,1)){ use(g); int r=full(to_[g],0); undo(g); if(r>=0) return r; } return -1; }
void blame(int y0,int t0,int mode,int trials){ fill(sc.begin(),sc.end(),0); fill(sc2.begin(),sc2.end(),0); fill(sc3.begin(),sc3.end(),0); lastDep=-1; lastc.clear(); rn=0;
  for(int it=0;it<trials;it++){ int y=y0,t=t0; vector<int> st; int dep=0; while(true){ if(t==0){ int g=moveOf(y,0); if(g<0) break; st.push_back(g); use(g); y=to_[g]; t=1; continue; }
      rn++; bool any=false; vector<pair<double,int>> cand; for(int h:H[y]) for(int g:out[h]) if(c[g]>0&&f[g]!=1){ use(g); int m2; int r=ev(to_[g],0,m2); int mob=0; if(r<0) for(int h2:H[to_[g]]) for(int g2:out[h2]) mob+=c[g2]>0; undo(g); cand.push_back({r==1?3.0:r==0?1.0:2.0+0.9/(1+mob),g}); }
      if(mode==1) add(cand);
      vector<int> m; for(int h:H[y]) for(int g:out[h]) if(can(g,1)) m.push_back(g); bool stop=m.empty(); 
      if(stop||st.size()>400){ if(mode==2) add(cand); break; }
      int g=m[RG()%m.size()]; st.push_back(g); use(g); y=to_[g]; t=0; dep++; }
    while(!st.empty()){ undo(st.back()); st.pop_back(); } } }
int main(){ ios::sync_with_stdio(false); cin>>S>>Hn>>E; H.resize(S); out.resize(Hn); for(auto&v:H){ int k; cin>>k; v.resize(k); for(int&x:v) cin>>x; } hh.resize(E);to_.resize(E);f.resize(E);c.resize(E); mt19937_64 G(7); Zy.resize(2*S); for(auto&z:Zy) z=G()&~1ull; Zg.resize(E); for(auto&a:Zg) for(auto&z:a) z=G()&~1ull;
  for(int g=0;g<E;g++){ cin>>hh[g]>>to_[g]>>c[g]>>f[g]; if(c[g]>63) return 4; out[hh[g]].push_back(g); } c0=c; int y,t,mode,lg,sd; string pf; cin>>y>>t>>mode>>TL>>lg>>pf>>sd; RG.seed(sd); BW=(E+63)/64; sc.assign(E,0); sc2=sc3=sc; hist.assign(E,0); MODE=mode; if(mode==4||mode==5) mode=0;
  for(int g=0;g<E;g++) K^=Zg[g][c[g]]; T.assign(1ull<<lg,En{0,1,1,-1,0,0}); MK=(1ull<<lg)-1; lab.resize(S);sup.resize(S);cA.resize(Hn);cB.resize(Hn); T0=clock(); int it=0; u64 keep=0; int r; double tb=0;
  while(true){ r=solve(y,t); if(r!=0||mode==0) break; if(el()>TL) { r=-1; break; } it++; double a=el(); int w=-1;
    if(mode==3){ vector<int> q; for(int g=0;g<E;g++) if(c[g]>0&&f[g]!=1) q.push_back(g); if(!q.empty()) w=q[RG()%q.size()]; }
    else { blame(y,t,mode==6?1:mode,40); w=best(); if(w<0&&mode==2){ blame(y,t,1,40); w=best(); } if(w<0){ sn.clear(); w=full(y,t); } }
    tb+=el()-a; if(w<0){ r=0; printf("더할단어없음\n"); break; } f[w]=1; if(mode==6){ int nu=0; for(int g=0;g<E;g++) nu+=f[g]==1&&c0[g]>0; for(int j=1;j<max(2,nu/4);j++){ int q=best(); if(q<0) break; f[q]=1; } } keep=0; for(auto&e:T) if(e.k){ if(e.p==0) keep++; else e=En{0,1,1,-1,0,0}; } }
  int nu=0; for(int g=0;g<E;g++) nu+=f[g]==1&&c0[g]>0; printf("%s 자리 %llu 초 %.3f 더한횟수 %d 준단어 %d 고르는초 %.3f 지킨승리 %llu\n",r==1?"우리승":r==0?"상대승":"모름",nd,el(),it,nu,tb,keep);
  if(r==1){ TL=el()+15; ST=false; if(pf!="-") PF=fopen(pf.c_str(),"w"); measure(y,t); if(PF) fclose(PF); } }

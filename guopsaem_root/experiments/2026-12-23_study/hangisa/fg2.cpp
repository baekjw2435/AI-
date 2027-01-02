// fg : 길 잊기 계산기. 우리(P)가 이기는지 증명한다. 묶음마다 꼬리표 f: 1 = 우리도 쓸 수 있음(개수를 정확히 셈), 0 = 상대만 쓰고 개수를 셈, 2 = 상대만 쓰고 잊음(닳지 않음)
// 입력: 글자수 첫글자수 묶음수 / 글자마다 k h.. / 묶음마다 h to cnt f / 시작글자 차례(0=상대 차례) 초 칸(2의 몇 제곱) 미리쓴묶음수 g..
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned u32; const u32 INF=1000000000;
int S,Hn,E; vector<vector<int>> H,out; vector<int> hh,to_,f; vector<short> c; vector<u64> Zy; vector<array<u64,64>> Zg; u64 K=0; double TL; bool ST=false; u64 nd=0; clock_t T0;
struct En{u64 k; u32 p,d; short g; char res; char pad;}; vector<En> T; u64 MK;
En* look(u64 k){ u64 i=k&MK; for(int j=0;j<8;j++){ En&e=T[(i+j)&MK]; if(e.k==k) return &e; } return nullptr; }
void put(u64 k,u32 p,u32 d,int g,bool sure){ u64 i=k&MK; En*b=nullptr; for(int j=0;j<8;j++){ En&e=T[(i+j)&MK]; if(e.k==k||!e.k){ b=&e; break; } if(!b||(u64)min(e.p,e.d)+(e.res?INF:0)+max(e.p,e.d)/1000<(u64)min(b->p,b->d)+(b->res?INF:0)+max(b->p,b->d)/1000) b=&e; } *b={k,p,d,(short)g,(char)sure,0}; }
inline u64 key(int y,int t){ return (K^Zy[y*2+t])|1; }
void use(int g){ if(f[g]==2) return; K^=Zg[g][c[g]]; c[g]--; K^=Zg[g][c[g]]; } void undo(int g){ if(f[g]==2) return; K^=Zg[g][c[g]]; c[g]++; K^=Zg[g][c[g]]; }
// 닫힘. side=1: 우리 승 이름표(우리 차례 W, 상대 차례 L), side=0: 상대 승 이름표. 글자마다 이름표는 하나, 받침 단어의 첫 글자와 상대쪽이 쓸 첫 글자가 겹치면 붙이지 않는다
vector<char> lab,cA,cB; vector<short> sup; 
bool can(int g,int who){ return c[g]>0&&(who==0||f[g]==1); } // who 0 상대 1 우리
int closure(int y,int t,int side,int&mv){ // side 쪽이 이기면 1
  fill(lab.begin(),lab.end(),0); fill(cA.begin(),cA.end(),0); fill(cB.begin(),cB.end(),0); int A=side,B=1-side; bool ch=true;
  while(ch){ ch=false; for(int s=0;s<S;s++) if(!lab[s]){ bool all=true; for(int h:H[s]){ bool any=false; for(int g:out[h]) if(can(g,B)){ any=true; if(lab[to_[g]]!=1){ all=false; break; } } if(any&&cA[h]) all=false; if(!all) break; }
      if(all){ lab[s]=2; for(int h:H[s]) cB[h]=1; ch=true; if(s==y&&t==B) return 1; continue; }
      for(int h:H[s]) if(!cB[h]){ for(int g:out[h]) if(can(g,A)&&lab[to_[g]]==2){ lab[s]=1; sup[s]=g; cA[h]=1; ch=true; break; } if(lab[s]) break; }
      if(lab[s]==1&&s==y&&t==A){ mv=sup[s]; return 1; } } }
  return 0; }
int ev(int y,int t,int&mv){ mv=-1; if(closure(y,t,1,mv)) return 1; if(closure(y,t,0,mv)) return 0; return -1; } // 1 우리 승, 0 상대 승
struct M{int g; u64 k; u32 p,d;};
void mid(int y,int t,u32 tp,u32 td,u32&P,u32&D){ u64 k0=key(y,t); nd++; if((nd&255)==0&&double(clock()-T0)/CLOCKS_PER_SEC>TL) ST=true;
  vector<M> m; for(int h:H[y]) for(int g:out[h]) if(can(g,t)){ use(g); u64 k=key(to_[g],1-t); En*e=look(k); u32 p=1,d=1; if(e){p=e->p;d=e->d;} else { int mv; int r=ev(to_[g],1-t,mv); if(r==1){p=0;d=INF;} else if(r==0){p=INF;d=0;} else { int n=0; for(int h2:H[to_[g]]) for(int g2:out[h2]) n+=can(g2,1-t); if(1-t==0) p=max(1,n/4); else d=max(1,n/4); } put(k,p,d,mv,r>=0); } undo(g); m.push_back({g,k,p,d}); }
  while(true){ u64 sp=0,sd=0; u32 mp=INF,md=INF,m2=INF; int b=-1; 
    for(size_t i=0;i<m.size();i++){ auto&x=m[i]; if(t==1){ sd=min<u64>(INF,sd+x.d); if(x.p<mp||(x.p==mp&&b>=0&&x.d<m[b].d)){ m2=mp; mp=x.p; b=i; } else m2=min(m2,x.p); } else { sp=min<u64>(INF,sp+x.p); if(x.d<md||(x.d==md&&b>=0&&x.p<m[b].p)){ m2=md; md=x.d; b=i; } else m2=min(m2,x.d); } }
    if(t==1){ P=mp; D=m.empty()?0:(mp==0?INF:(u32)sd); if(m.empty()) P=INF; } else { D=md; P=m.empty()?0:(md==0?INF:(u32)sp); if(m.empty()) D=INF; }
    if(P==0||D==0||P>=tp||D>=td||ST){ if(!ST||P==0||D==0) put(k0,P,D,b>=0?m[b].g:-1,P==0||D==0); return; }
    M&x=m[b]; u32 np,ndv; if(t==1){ np=min<u64>(tp,(u64)m2+1+m2/4); ndv=min<u64>(INF,(u64)td-D+x.d); } else { ndv=min<u64>(td,(u64)m2+1+m2/4); np=min<u64>(INF,(u64)tp-P+x.p); }
    use(x.g); mid(to_[x.g],1-t,np,ndv,x.p,x.d); undo(x.g); } }
set<int> US; unordered_set<u64> seen; u64 pn_=0,lost=0; set<int> OS;
void walk(int y,int t){ u64 k=key(y,t); if(!seen.insert(k).second) return; pn_++; int mv; int r=ev(y,t,mv); if(r==1){ for(int s=0;s<S;s++) if(lab[s]==1) US.insert(sup[s]); return; }
  if(t==1){ En*e=look(k); int g=-1; if(e&&e->p==0) g=e->g; if(g<0){ for(int h:H[y]) for(int q:out[h]) if(can(q,1)&&g<0){ use(q); En*z=look(key(to_[q],0)); if(z&&z->p==0) g=q; undo(q); } } if(g<0){ lost++; return; } US.insert(g); use(g); walk(to_[g],0); undo(g); }
  else for(int h:H[y]) for(int g:out[h]) if(can(g,0)){ use(g); walk(to_[g],1); undo(g); } }
// 상대가 이긴 까닭: 상대의 이기는 수순을 마구 둔 우리 수와 붙여 보고, 잊은 단어를 진짜 개수보다 많이 쓴 것을 센다
void over(int y0,int t0,int N){ mt19937 R(5); map<int,int> O; int lines=0,bad=0,clean=0; while(N--){ int y=y0,t=t0; vector<int> st; vector<int> cnt(E,0); bool first=false; while(true){ int mv; int r=ev(y,t,mv); int g=-1; if(t==0){ if(r==0) g=mv; else { En*e=look(key(y,t)); if(e&&e->d==0) g=e->g; if(g<0) for(int h:H[y]) for(int q:out[h]) if(g<0&&can(q,0)){ use(q); En*z=look(key(to_[q],1)); int m2; if((z&&z->d==0)||(!z&&ev(to_[q],1,m2)==0)) g=q; undo(q); } } if(g<0){ bad++; break; } if(f[g]==2&&++cnt[g]>c[g]&&!first){ O[g]++; first=true; break; } }
    else { vector<int> m; for(int h:H[y]) for(int q:out[h]) if(can(q,1)) m.push_back(q); if(m.empty()) break; vector<int> m3; for(int q:m){ use(q); int m2; if(ev(to_[q],0,m2)<0) m3.push_back(q); undo(q); } if(!m3.empty()&&R()%16) m=m3; g=m[R()%m.size()]; } st.push_back(g); use(g); y=to_[g]; t=1-t; }
    lines++; clean+=!first; while(!st.empty()){ undo(st.back()); st.pop_back(); } }
  printf("과용 %d %d %d",lines,bad,clean); for(auto&p:O) printf(" %d,%d",p.first,p.second); puts(""); }
int main(){ ios::sync_with_stdio(false); cin>>S>>Hn>>E; H.resize(S); out.resize(Hn); for(auto&v:H){ int k; cin>>k; v.resize(k); for(int&x:v) cin>>x; } hh.resize(E);to_.resize(E);f.resize(E);c.resize(E); mt19937_64 G(7); Zy.resize(2*S); for(auto&z:Zy) z=G()&~1ull; Zg.resize(E); for(auto&a:Zg) for(auto&z:a) z=G()&~1ull;
  for(int g=0;g<E;g++){ cin>>hh[g]>>to_[g]>>c[g]>>f[g]; out[hh[g]].push_back(g); } int y,t,lg,u; cin>>y>>t>>TL>>lg>>u; while(u--){ int g; cin>>g; if(f[g]!=2&&c[g]>0) c[g]--; } for(int g=0;g<E;g++) K^=Zg[g][c[g]]; T.assign(1ull<<lg,En{0,1,1,-1,0,0}); MK=(1ull<<lg)-1; lab.resize(S);sup.resize(S);cA.resize(Hn);cB.resize(Hn); T0=clock();
  u32 P=1,D=1; int mv; int r=ev(y,t,mv); if(r==1)P=0,D=INF; else if(r==0)P=INF,D=0; else mid(y,t,INF,INF,P,D); double tt=double(clock()-T0)/CLOCKS_PER_SEC; printf("%s %llu %.2f\n",P==0?"우리승":D==0?"상대승":"모름",nd,tt); if(P==0){ walk(y,t); printf("증명 %llu 잃음 %llu 우리단어 %zu",pn_,lost,US.size()); for(int g:US) printf(" %d",g); puts(""); } else if(D==0) over(y,t,3000); }

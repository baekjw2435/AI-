// dlt.cpp : 두 세계 이름표(Δ 규칙) 고정점. 사용: dlt 깊이 막은단어,.. [씨앗 글자=W,..] ; 설명은 dlt.py와 LABELS.md
#include <bits/stdc++.h>
using namespace std; typedef vector<int> VI; typedef vector<signed char> VC;
int S,N; vector<string> sy,wd; VI to; vector<VI> ac,ex,in; vector<char> pure_; map<string,int> si,wi;
void basic(const VC&bl,VC&lam){ // 열쇠, 다짐, 끝 고리
  bool ch=true; while(ch){ ch=false; for(int s=0;s<S;s++) if(!lam[s]){ int r=0,n=0; bool all=true; for(int w:ex[s]) if(!bl[w]){ int e=lam[to[w]]; if(e==2){ r=1; break; } if(e!=1){ n++; if(!pure_[w]) all=false; } } if(!r){ if(!n) r=2; else if(all) r=n&1?1:2; } if(r){ lam[s]=r; ch=true; } } } }
long nd=0,nc=0; map<pair<VC,VC>,VC> memo[8];
bool delta(int s,const VC&bl,const VC&seed,const VC&lam,int depth,VI*path); 
vector<array<int,2>> LOGv; bool top=false;
VC closure(const VC&bl,const VC&seed,int depth){ auto key=make_pair(bl,seed); { auto it=memo[depth+1].find(key); if(it!=memo[depth+1].end()) return it->second; } nc++; VC lam=seed; basic(bl,lam); bool me=top; top=false;
  bool ch=true; while(ch){ ch=false; for(int s=0;s<S;s++) if(!lam[s]){ int n=0; for(int w:ex[s]) if(pure_[w]&&!bl[w]) n++; if(n%2==0) continue; if(delta(s,bl,seed,lam,depth,nullptr)){ lam[s]=1; basic(bl,lam); if(me) LOGv.push_back({s,n}); ch=true; } } }
  memo[depth+1][key]=lam; return lam; }
bool delta(int s,const VC&bl,const VC&seed,const VC&lam,int depth,VI*path){ nd++; int ne=0; for(int w:in[s]) if(!bl[w]&&!pure_[w]){ bool u=false; for(int x:ac[w]) if(!lam[x]) u=true; ne+=u; } if(ne<=1) return true; if(depth<0) return false; // 문이 하나뿐이면 들어오면서 문을 써 버리므로 되돌아오지 못한다
  VC l0=lam; l0[s]=1; basic(bl,l0); VC b1=bl; for(int w:ex[s]) if(pure_[w]) b1[w]=1; VC l1=closure(b1,seed,depth-1); if(l1[s]==1) return true;
  auto okX=[&](int z){ return l0[z]!=2&&l1[z]!=1; }; auto okY=[&](int z){ return l0[z]!=1&&l1[z]!=2; };
  vector<array<int,2>> from(2*S,{-2,-1}); VI q; for(int w:ex[s]) if(!bl[w]&&!pure_[w]){ int z=to[w]; if(z!=s&&okX(z)&&from[2*z][0]==-2){ from[2*z]={-1,w}; q.push_back(2*z); } }
  for(size_t i=0;i<q.size();i++){ int z=q[i]/2,t=q[i]&1; for(int w:ex[z]) if(!b1[w]){ int e=to[w]; if(e==s){ if(t==1){ if(path){ path->push_back(w); for(int k=q[i];k>=0;k=from[k][0]) path->push_back(from[k][1]); reverse(path->begin(),path->end()); } return false; } continue; } int k=2*e+(t^1); if(from[k][0]!=-2) continue; if(t==0?okY(e):okX(e)){ from[k]={q[i],w}; q.push_back(k); } } }
  return true; }
int main(int a,char**v){ ifstream f("lp/dlt.in"); f>>S>>N; sy.resize(S); for(auto&s:sy) f>>s; for(int i=0;i<S;i++) si[sy[i]]=i; wd.resize(N);to.resize(N);ac.resize(N);ex.resize(S);in.resize(S);pure_.assign(N,0); for(int i=0;i<N;i++){ int k; f>>wd[i]>>to[i]>>k; ac[i].resize(k); for(int&x:ac[i]){ f>>x; ex[x].push_back(i);} in[to[i]].push_back(i); wi[wd[i]]=i; pure_[i]=k==1&&ac[i][0]==to[i]; }
  int depth=atoi(v[1]); VC bl(N,0),seed(S,0); auto sp=[&](string s){ for(char&c:s) if(c==',') c=' '; istringstream is(s); vector<string> r; string w; while(is>>w) r.push_back(w); return r; }; for(auto&w:sp(v[2])){ if(!wi.count(w)){ fprintf(stderr,"없는 단어 %s\n",w.c_str()); continue; } bl[wi[w]]=1; } if(a>3) for(auto&x:sp(v[3])){ string z=x.substr(0,x.size()-2); seed[si.at(z)]=x.back()=='W'?1:2; }
  top=true; clock_t t0=clock(); VC lam=closure(bl,seed,depth); int c[3]={0,0,0}; for(int s=0;s<S;s++) c[lam[s]]++; printf("깊이 %d 이름표 W %d L %d 안 붙음 %d | Δ로 붙은 것:",depth,c[1],c[2],c[0]); for(auto&x:LOGv) printf(" %s",sy[x[0]].c_str()); printf(" | %.1f초 (시험 %ld 고정점 %ld)\n",(clock()-t0)/1e6,nd,nc); if(a>4) for(auto&z:sp(v[4])){ int s=si.at(z); printf("  %s=%c",z.c_str(),"-WL"[lam[s]]); if(!lam[s]){ int n=0; for(int w:ex[s]) if(pure_[w]&&!bl[w]) n++; if(n&1){ VI p; delta(s,bl,seed,lam,depth,&p); printf("  반례 길:"); for(int w:p) printf(" %s",wd[w].c_str()); } } puts(""); }
  if(a>5){ printf("안 붙은 글자: "); for(int s=0;s<S;s++) if(!lam[s]) printf("%s",sy[s].c_str()); puts(""); } }

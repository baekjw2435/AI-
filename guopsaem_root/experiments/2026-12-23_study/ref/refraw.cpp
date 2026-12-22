// Referee solver, written from the raw rules.  usage: ./ref dict secs_per_query < queries
// query line:  START_SYLLABLE keepset(first words kept, comma sep, or *)  used words...   ("*" = nothing is restricted)
// Game deletion principle (hand proof in report): in a fixed position a word may be deleted for the whole subtree if every play of it from a position
// reachable (in the already reduced game) loses.  Reduction steps used: (1) word into a syllable that has a word into a syllable without words;
// (2) z entered at most once more (one door word): odd number of loops playable only at z => door word loses; even number => loops deleted;
// (3) same at the current syllable with no door: odd => win.  (4) unreachable words deleted.
#include <bits/stdc++.h>
#include <chrono>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8;
static double now(){ return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
vector<int> dec8(const string&s){ vector<int> r; for(size_t i=0;i<s.size();){ unsigned c=(u8)s[i]; int n=c<0x80?1:c<0xE0?2:c<0xF0?3:4; int v=n==1?c:n==2?c&31:n==3?c&15:c&7; for(int k=1;k<n;k++) v=v<<6|((u8)s[i+k]&63); r.push_back(v); i+=n; } return r; }
// jamo indices: initial ㄴ=2 ㄹ=5 ㅇ=11; vowels ㅏ0 ㅐ1 ㅑ2 ㅒ3 ㅓ4 ㅔ5 ㅕ6 ㅖ7 ㅗ8 ㅘ9 ㅙ10 ㅚ11 ㅛ12 ㅜ13 ㅝ14 ㅞ15 ㅟ16 ㅠ17 ㅡ18 ㅢ19 ㅣ20
int du(int s){ int n=s-0xAC00; if(n<0||n>=11172) return s; int i=n/588,v=(n/28)%21,t=n%28; auto mk=[&](int j){return 0xAC00+(j*21+v)*28+t;};
  if(i==5){ switch(v){case 2:case 6:case 7:case 12:case 17:case 20:return mk(11); case 0:case 1:case 8:case 11:case 13:case 18:return mk(2);} }
  if(i==2){ switch(v){case 6:case 12:case 17:case 20:return mk(11);} } return s; }
int S=0,E=0; vector<int> code; unordered_map<int,int> sid; struct G{ vector<int> src; int to; vector<string> ws; }; vector<G> gr; vector<vector<int>> outE,inE; unordered_map<string,int> gof;
vector<array<u64,64>> zob; vector<u64> zs;
typedef vector<pair<short,short>> Lst; // live groups with counts
struct Red{ int val; u64 key; Lst l; }; // val 1 W, 0 L, -1 open
vector<int> cur; vector<int> oc; vector<char> mk; vector<char> inR; int NODOOR=0; u64 nodes=0;
void reduce(int y,const Lst&in,Red&r){ // in: remaining words (game), y to move
  static vector<int> Q,R; for(auto&p:in) cur[p.first]=p.second; fill(oc.begin(),oc.end(),0); fill(mk.begin(),mk.end(),0); Q.clear();
  for(auto&p:in) for(int s:gr[p.first].src) oc[s]++;
  auto del=[&](int g){ cur[g]=0; for(int s:gr[g].src) if(--oc[s]==0&&!mk[s]){ mk[s]=2; Q.push_back(s);} };
  size_t h=0; auto run=[&](){ while(h<Q.size()){ int s=Q[h++]; if(mk[s]==2){ for(int g:inE[s]) if(cur[g]) for(int q:gr[g].src) if(!mk[q]){ mk[q]=1; Q.push_back(q);} } else for(int g:inE[s]) if(cur[g]) del(g); } };
  r.val=-1; static int RAW=getenv("RAW")?1:0; if(RAW){ if(!oc[y]) mk[y]=2; else NODOOR=1; } else { for(int s=0;s<S;s++) if(!oc[s]){ mk[s]=2; Q.push_back(s);} run(); }
  while(!mk[y]){ fill(inR.begin(),inR.end(),0); R.clear(); R.push_back(y); inR[y]=1; for(size_t i=0;i<R.size();i++) for(int g:outE[R[i]]) if(cur[g]&&!inR[gr[g].to]){ inR[gr[g].to]=1; R.push_back(gr[g].to); }
    if(NODOOR) break; bool ch=false;
    for(int z:R){ if(mk[z]) continue; int loops=0,doors=0,dg=-1; static vector<int> lg; lg.clear(); for(int g:inE[z]) if(cur[g]){ bool self=false,other=false; for(int s:gr[g].src) if(inR[s]) (s==z?self:other)=true; if(other){ doors+=cur[g]; dg=g; if(doors>1) break; } else if(self){ loops+=cur[g]; lg.push_back(g);} }
      if(!loops||doors>1||(z==y&&doors)) continue; if(loops&1){ if(z==y){ mk[y]=1; break; } if(doors){ del(dg); run(); ch=true; if(mk[y]) break; } } else { for(int g:lg) del(g); run(); ch=true; if(mk[y]) break; } }
    if(!ch) break; }
  if(mk[y]){ r.val=mk[y]==1; r.l.clear(); }
  else { r.l.clear(); u64 k=zs[y]; for(auto&p:in){ int g=p.first; if(!cur[g]) continue; bool a=false; for(int s:gr[g].src) if(inR[s]){a=true;break;} if(a){ r.l.push_back({(short)g,(short)cur[g]}); k^=zob[g][cur[g]]; } } r.key=k; }
  for(auto&p:in) cur[p.first]=0; }
struct TE{ u64 k; unsigned p,d; }; vector<TE> TT; u64 TM; const unsigned INF=1u<<29;
bool tget(u64 k,unsigned&p,unsigned&d){ for(int i=0;i<4;i++){ TE&t=TT[(k+i)&TM]; if(t.k==k){p=t.p;d=t.d;return true;} } return false; }
void tput(u64 k,unsigned p,unsigned d){ int b=0; u64 bs=~0ull; for(int i=0;i<4;i++){ TE&t=TT[(k+i)&TM]; if(t.k==k||t.k==0){b=i;break;} u64 sc=(t.p==0||t.d==0)?(1ull<<40):(u64)t.p+t.d; if(sc<bs){bs=sc;b=i;} } TT[(k+b)&TM]={k,p,d}; }
double tend; bool stop_=false;
struct Kid{ int g; Red r; unsigned p,d; };
// p = effort to prove W for the receiver, d = effort to prove L
void mid(int y,const Red&me,unsigned tp,unsigned td,unsigned&op,unsigned&od){ nodes++; if((nodes&31)==0&&now()>tend) stop_=true;
  vector<Kid> c; for(auto&q:me.l) cur[q.first]=0; 
  for(size_t i=0;i<me.l.size();i++){ int g=me.l[i].first; bool a=false; for(int s:gr[g].src) if(s==y) a=true; if(!a) continue; Lst n=me.l; if(--n[i].second==0) n.erase(n.begin()+i); Kid k; k.g=g; reduce(gr[g].to,n,k.r); if(k.r.val==0){ op=0;od=INF; tput(me.key,0,INF); return; } if(k.r.val==1) continue; k.p=1; k.d=1; c.push_back(move(k)); }
  while(true){ // OR node: p=min over children of child.d ; d=sum(max variant) of child.p
    unsigned b1=INF,b2=INF; u64 sm=0,mx=0; int bi=-1,n=0; for(size_t i=0;i<c.size();i++){ auto&k=c[i]; tget(k.r.key,k.p,k.d); if(k.d==0){ op=0;od=INF; tput(me.key,0,INF); return; } if(k.p==0) continue; n++; mx=max<u64>(mx,k.p); sm+=k.p; if(k.d<b1){b2=b1;b1=k.d;bi=i;} else b2=min(b2,k.d); }
    if(bi<0){ op=INF;od=0; tput(me.key,INF,0); return; }
    unsigned P=b1,D=(unsigned)min<u64>(INF-1,mx+n-1); if(P>=tp||D>=td||stop_){ op=P;od=D; tput(me.key,P,D); return; }
    unsigned cd=min<unsigned>(tp,min<unsigned>(INF,b2>=INF?INF:b2+b2/4+1)), cp=td>=INF?INF:td-(n-1); auto&k=c[bi]; unsigned a,b; mid(gr[k.g].to,k.r,cp,cd,a,b); k.p=a;k.d=b; (void)sm; } }
int solve(int y,const Lst&l,double secs){ Red r; reduce(y,l,r); if(r.val>=0) return r.val; tend=now()+secs; stop_=false; unsigned p,d; if(tget(r.key,p,d)&&(p==0||d==0)) return p==0; mid(y,r,INF,INF,p,d); return p==0?1:d==0?0:-1; }
#ifndef NOMAIN
int main(int a,char**v){ ifstream f(v[1]); double secs=atof(v[2]); if(getenv("NODOOR")) NODOOR=1; int bits=a>3?atoi(v[3]):24; vector<string> W; string w; while(f>>w) W.push_back(w); { set<string> u(W.begin(),W.end()); if(u.size()!=W.size()) return 3; }
  vector<vector<int>> ch; for(auto&x:W) ch.push_back(dec8(x)); auto add=[&](int c){ if(!sid.count(c)){ sid[c]=S++; code.push_back(c);} return sid[c]; }; add(dec8("면")[0]); for(auto&c:ch) add(c.back());
  map<pair<int,int>,int> gm; for(size_t i=0;i<W.size();i++){ int f0=ch[i][0],t=sid[ch[i].back()]; auto k=make_pair(f0,t); if(!gm.count(k)){ G g; g.to=t; for(int s=0;s<S;s++) if(code[s]==f0||du(code[s])==f0) g.src.push_back(s); gm[k]=gr.size(); gr.push_back(g);} gr[gm[k]].ws.push_back(W[i]); gof[W[i]]=gm[k]; }
  E=gr.size(); outE.resize(S);inE.resize(S); for(int g=0;g<E;g++){ for(int s:gr[g].src) outE[s].push_back(g); if(!gr[g].src.empty()) inE[gr[g].to].push_back(g); } cur.assign(E,0);oc.assign(S,0);mk.assign(S,0);inR.assign(S,0);
  mt19937_64 rng(20261222); zob.resize(E); for(auto&z:zob) for(auto&x:z) x=rng(); zs.resize(S); for(auto&x:zs) x=rng(); TT.assign(1ull<<bits,TE{0,0,0}); TM=(1ull<<bits)-1;
  fprintf(stderr,"words %zu syllables %d groups %d\n",W.size(),S,E); string line; while(getline(cin,line)){ istringstream is(line); string st,keep; is>>st>>keep; set<string> K; { string t; istringstream ks(keep); while(getline(ks,t,',')) K.insert(t); } int m=dec8("면")[0]; vector<int> c(E,0); for(int g=0;g<E;g++) c[g]=gr[g].ws.size(); bool bad=false;
    for(auto&k:K) if(k!="*"&&!gof.count(k)) bad=true; if(!K.count("*")) for(size_t i=0;i<W.size();i++) if(ch[i][0]==m&&!K.count(W[i])) c[gof[W[i]]]--; set<string> U; while(is>>w){ if(!gof.count(w)||!U.insert(w).second||(!K.count("*")&&dec8(w)[0]==m&&!K.count(w))) {bad=true;break;} c[gof[w]]--; } int sc=dec8(st)[0]; if(!sid.count(sc)) bad=true; if(bad){ puts("BAD"); fflush(stdout); continue; }
    Lst l; for(int g=0;g<E;g++) if(c[g]&&!gr[g].src.empty()) l.push_back({(short)g,(short)c[g]}); double t0=now(); u64 n0=nodes; int r=solve(sid[sc],l,secs); printf("%c %llu %.3f\n",r<0?'?':"LW"[r],nodes-n0,now()-t0); fflush(stdout); } }
#endif

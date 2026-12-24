// Independent checker library written from SPEC.md only.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <set>
#include <unordered_map>
#include <algorithm>
#include <functional>
#include <istream>
#include <stdexcept>
namespace ax {
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef int64_t i64;
struct Refuse : std::runtime_error { Refuse(const std::string&s):std::runtime_error(s){} };

// ---------- board (abstract game): groups with source set, one end, a size ----------
struct Board {
  int S=0, G=0;
  std::vector<int> end, size;              // per group
  std::vector<std::vector<int>> src, out;  // group->sources, syllable->groups
  void init(int s){ S=s; out.assign(s,{}); }
  int add(std::vector<int> sources,int e,int sz){
    end.push_back(e); size.push_back(sz); src.push_back(sources);
    for(int x:sources) out[x].push_back(G);
    return G++;
  }
};
enum { F_CLOSURE=1, F_ODD_Y=2, F_ODD_DOOR=4, F_EVEN_Y=8, F_EVEN_DOOR=16, F_TERM=32, F_ALL=63,
       // deliberately WRONG variants, used only by the fuzzer as negative controls
       X_SHARED_LOOP=64, X_TWO_DOORS=128, X_INEXACT=256, X_WEAK_V=512, X_EVEN_ANYDOOR=1024, X_TERM_EXIT=2048, X_TERM_INEXACT=4096 };
enum Verdict { OPEN=0, WIN=1, LOSE=2 };

struct Reducer {
  int hole=-1; // syllable of unknown value: never settled; while it can be reached a loop rule is used only at a sealed syllable
  bool seal=false; std::vector<u8> ghost; // ghost[g]: some copy of g is absent only in the reduced board and may be playable again once the hole has been passed
  // After z has been left (z entered by the last copy of door d, or d<0) nobody can ever receive z again, in the whole dictionary, and its loops are playable at z only.
  bool sealed(int z,int d,const u8*hi)const{ if(!seal) return false;
    for(int g:in[z]){ if(ghost[g]) return false; bool atz=false,elsewhere=false; for(int s:B.src[g]) (s==z?atz:elsewhere)=true;
      if(atz){ if(elsewhere) return false; continue; }   // pure loop is fine, a loop shared with another syllable is not
      if(g==d?hi[g]!=1:hi[g]!=0) return false; }
    return true; }
  const Board&B; std::vector<u8> dead, inR, act, isT, isV; std::vector<int> cnt, R, A, q, ls, dm, dg; std::vector<u8> ex, np;
  std::vector<std::vector<int>> in; // end -> groups
  i64 fired[7]={0,0,0,0,0,0,0};
  Reducer(const Board&b):B(b),dead(b.G),inR(b.S),act(b.G),isT(b.S),isV(b.S),cnt(b.S),ls(b.S),dm(b.S),dg(b.S),ex(b.S),np(b.S),in(b.S){
    for(int g=0;g<b.G;g++) in[b.end[g]].push_back(g); }
  void reach(int y,const u8*hi){
    for(int g:A) act[g]=0; for(int s:R) inR[s]=0; A.clear(); R.clear();
    R.push_back(y); inR[y]=1;
    for(size_t i=0;i<R.size();i++) for(int g:B.out[R[i]]) if(!act[g]&&!dead[g]&&hi[g]){
      act[g]=1; A.push_back(g); int e=B.end[g]; if(!inR[e]){inR[e]=1;R.push_back(e);} }
  }
  // Transforms the game rooted at y; dead[g]=1 for groups that may be ignored. WIN/LOSE = value for every state in the interval box.
  Verdict run(int y,const u8*lo,const u8*hi,int F){
    std::fill(dead.begin(),dead.end(),0);
    for(;;){
      reach(y,hi);
      for(int s:R){cnt[s]=0;isT[s]=isV[s]=0;}
      for(int g:A) for(int s:B.src[g]) if(inR[s]) cnt[s]++;
      if(hole>=0&&inR[hole]) cnt[hole]+=1<<20;
      if(!cnt[y]) return LOSE;
      if(F&F_CLOSURE){
        q.clear(); bool rem=false;
        for(int s:R) if(!cnt[s]){isT[s]=1;q.push_back(s);}
        for(size_t i=0;i<q.size();i++){
          int t=q[i];
          for(int g:in[t]) if(act[g]&&!dead[g]&&(lo[g]>=1||(F&X_WEAK_V))) for(int v:B.src[g]) if(v!=hole&&inR[v]&&!isV[v]&&!isT[v]){
            isV[v]=1;
            for(int h:in[v]) if(act[h]&&!dead[h]){ dead[h]=1; rem=true; fired[0]++;
              for(int s:B.src[h]) if(inR[s]&&--cnt[s]==0&&!isV[s]&&!isT[s]){isT[s]=1;q.push_back(s);} }
          }
        }
        if(isV[y]) return WIN;
        if(isT[y]) return LOSE;
        if(rem) reach(y,hi);
      }
      if(!(F&~F_CLOSURE)) return OPEN;
      for(int s:R){ls[s]=0;dm[s]=0;dg[s]=-1;ex[s]=1;np[s]=0;}
      for(int g:A){ int e=B.end[g]; bool self=false,other=false;
        for(int s:B.src[g]) if(inR[s]) (s==e?self:other)=true;
        if(self&&(!other||(F&X_SHARED_LOOP))){ ls[e]+=hi[g]; if(lo[g]!=hi[g]&&!(F&X_INEXACT)) ex[e]=0; }
        else { dm[e]+=hi[g]; dg[e]=g; for(int s:B.src[g]) if(inR[s]) np[s]=1; } }
      bool chg=false; int oddz=-1;
      // rule 5: every possible word leaving z is a pure loop at z and their number n is exact (any number of doors)
      if(F&F_TERM) for(int z:R){ if(z==hole||!ls[z]||(!ex[z]&&!(F&X_TERM_INEXACT))||(np[z]&&!(F&X_TERM_EXIT))) continue;
        if(ls[z]&1){ if(z==y){fired[5]++;return WIN;}
          for(int g:in[z]) if(act[g]&&!dead[g]){ bool other=false; for(int s:B.src[g]) if(inR[s]&&s!=z) other=true; if(other){dead[g]=1;chg=true;} } if(chg) fired[5]++; }
        else { fired[6]++; chg=true; for(int g:B.out[z]) if(act[g]&&B.end[g]==z) dead[g]=1; }
        if(chg) break; }
      if(chg) continue;
      const bool viaHole=hole>=0&&inR[hole]; if(viaHole&&!seal) return OPEN;
      for(int z:R){ if(!ex[z]) continue; if(viaHole&&(z==hole||!sealed(z,z!=y&&dm[z]==1?dg[z]:-1,hi))) continue;
        bool one = z!=y && (dm[z]==1 || ((F&X_TWO_DOORS)&&dm[z]==2)), zero = z==y && dm[z]==0;
        if(ls[z]&1){
          if(zero&&(F&F_ODD_Y)){fired[1]++;return WIN;}
          if(one&&(F&F_ODD_DOOR)&&oddz<0) oddz=z;
        } else if(ls[z]&&((zero&&(F&F_EVEN_Y))||(one&&(F&F_EVEN_DOOR))||(F&X_EVEN_ANYDOOR))){
          fired[zero?3:4]++; chg=true;
          for(int g:B.out[z]) if(act[g]&&B.end[g]==z){ bool other=false; for(int s:B.src[g]) if(inR[s]&&s!=z) other=true;
            if(!other||(F&X_SHARED_LOOP)) dead[g]=1; }
        }
      }
      if(oddz>=0){ fired[2]++; chg=true; for(int g:in[oddz]) if(act[g]){ bool other=false; for(int s:B.src[g]) if(inR[s]&&s!=oddz) other=true; if(other&&!((F&X_SHARED_LOOP)&&std::count(B.src[g].begin(),B.src[g].end(),oddz))) dead[g]=1; } }
      if(!chg) return OPEN;
    }
  }
};

// ---------- hangul ----------
inline std::vector<int> decode(const std::string&s){ // strict UTF-8 precomposed hangul syllables only
  std::vector<int> r; size_t i=0;
  while(i<s.size()){ if(i+3>s.size()) throw Refuse("bad utf8"); unsigned a=(u8)s[i],b=(u8)s[i+1],c=(u8)s[i+2];
    if((a>>4)!=14||(b>>6)!=2||(c>>6)!=2) throw Refuse("non-hangul char in '"+s+"'");
    int u=((a&15)<<12)|((b&63)<<6)|(c&63); if(u<0xAC00||u>0xD7A3) throw Refuse("non-hangul char in '"+s+"'");
    r.push_back(u); i+=3; }
  return r; }
inline int conv(int c){ // one step, coda ignored
  int k=c-0xAC00, on=k/588, vo=(k%588)/28, co=k%28;
  // vowel index: 0 a,1 ae,2 ya,3 yae,4 eo,5 e,6 yeo,7 ye,8 o,9 wa,10 wae,11 oe,12 yo,13 u,14 wo,15 we,16 wi,17 yu,18 eu,19 ui,20 i
  if(on==5){ switch(vo){case 2:case 6:case 12:case 17:case 20:case 7: on=11;break; case 0:case 1:case 8:case 13:case 18:case 11: on=2;break;} }
  else if(on==2){ switch(vo){case 6:case 12:case 17:case 20: on=11;} }
  return 0xAC00+on*588+vo*28+co; }

inline std::vector<std::string> lines(std::istream&f){ std::vector<std::string> v; std::string s; while(std::getline(f,s)){ if(!s.empty()&&s.back()=='\r') s.pop_back(); v.push_back(s);} return v; }
inline std::vector<std::string> words(const std::string&s){ std::vector<std::string> v; size_t i=0; while(i<s.size()){ while(i<s.size()&&(s[i]==' '||s[i]=='\t'||s[i]=='\n'||s[i]=='\r'))i++; size_t j=i; while(j<s.size()&&!(s[j]==' '||s[j]=='\t'||s[j]=='\n'||s[j]=='\r'))j++; if(j>i) v.push_back(s.substr(i,j-i)); i=j;} return v; }

struct Cond { u16 g; u8 lo,hi; };
struct Kid { u32 box; u16 g; };
static const u32 NOBOX=0xffffffffu;
struct Box { u32 c0; u32 k0; u16 cn, kn; u8 y,res; };

struct Checker {
  Board B; std::vector<int> syl; std::unordered_map<int,int> sidx; std::set<std::string> dict; std::unordered_map<std::string,int> wgrp;
  std::vector<Box> box; std::vector<Cond> cs; std::vector<Kid> ks; std::vector<u8> ok; std::vector<i64> ids;
  i64 nMismatch=0, danglingKids=0, hiAboveSize=0;
  std::vector<u8> lo,hi; Reducer*rd=nullptr;
  ~Checker(){delete rd;}
  Checker(){} Checker(const Checker&)=delete;

  void loadBoard(std::istream&fd,std::istream&fs,std::istream&fg){
    for(auto&w:lines(fd)){ if(w.empty()) continue; if(words(w).size()!=1||words(w)[0]!=w) throw Refuse("dict line with blanks"); decode(w); if(!dict.insert(w).second) throw Refuse("duplicate dict word "+w); }
    std::string all; for(auto&l:lines(fs)) all+=l+" ";
    for(auto&t:words(all)){ auto d=decode(t); if(d.size()!=1) throw Refuse("syl entry not one syllable"); if(!sidx.emplace(d[0],(int)syl.size()).second) throw Refuse("duplicate syllable"); syl.push_back(d[0]); }
    if(syl.size()>255) { if(syl.size()>256) throw Refuse("too many syllables"); }
    B.init(syl.size());
    std::unordered_map<int,std::vector<int>> who; // first syllable of word -> listed syllables that can play it
    for(int i=0;i<(int)syl.size();i++){ int a=syl[i],b=conv(a); who[a].push_back(i); if(b!=a) who[b].push_back(i); }
    auto srcOf=[&](const std::string&w){ int f=decode(w)[0]; auto it=who.find(f); return it==who.end()?std::vector<int>():it->second; };
    auto gl=lines(fg); while(!gl.empty()&&gl.back().empty()) gl.pop_back();
    if(gl.size()>65535) throw Refuse("too many groups");
    for(size_t i=0;i<gl.size();i++){ auto ws=words(gl[i]); if(ws.empty()) throw Refuse("empty group line "+std::to_string(i)); if(ws.size()>255) throw Refuse("group too large");
      int endS=0; std::vector<int> s0;
      for(size_t j=0;j<ws.size();j++){ if(!dict.count(ws[j])) throw Refuse("group word not in dict: "+ws[j]); if(!wgrp.emplace(ws[j],(int)i).second) throw Refuse("word in two places: "+ws[j]);
        auto s=srcOf(ws[j]); int e=decode(ws[j]).back();
        if(j==0){s0=s;endS=e;} else if(s!=s0||e!=endS) throw Refuse("group mixes non-interchangeable words: "+ws[0]+" "+ws[j]); }
      auto it=sidx.find(endS); if(!s0.empty()&&it==sidx.end()) throw Refuse("end syllable of playable word not in syl list: "+ws[0]);
      if(s0.empty()) B.add({},0,ws.size()); else B.add(s0,it->second,ws.size()); }
    for(auto&w:dict) if(!wgrp.count(w)&&!srcOf(w).empty()) throw Refuse("playable word missing from groups: "+w);
    lo.assign(B.G,0); hi.assign(B.G,0); for(int g=0;g<B.G;g++) hi[g]=B.size[g];
    delete rd; rd=new Reducer(B); if(const char*h=getenv("HOLE")){ auto d=decode(h); if(d.size()!=1||!sidx.count(d[0])) throw Refuse("HOLE"); rd->hole=sidx[d[0]]; }
  }
  // reader: any function returning chunks through FILE*-like fread
  void loadCert(const std::function<size_t(char*,size_t)>&rd_){
    std::vector<char> buf(1<<20); size_t p=0,n=0; bool eof=false;
    auto get=[&]()->int{ if(p==n){ if(eof) return -1; n=rd_(buf.data(),buf.size()); p=0; if(!n){eof=true;return -1;} } return (u8)buf[p++]; };
    std::unordered_map<i64,u32> byId; std::vector<i64> kidId; std::vector<int> seen(B.G,-1);
    std::string L; bool nl=true; i64 ln=0;
    for(;;){ L.clear(); int c; while((c=get())>=0&&c!='\n') L.push_back((char)c); if(c<0){ if(L.empty()) break; nl=false; }
      ln++; auto bad=[&](const char*m){ throw Refuse("cert line "+std::to_string(ln)+": "+m); };
      const char*q=L.c_str(); auto sk=[&]{while(*q==' ')q++;};
      auto num=[&]()->i64{ bool neg=false; if(*q=='-'){neg=true;q++;} if(*q<'0'||*q>'9') bad("number expected"); i64 v=0; int d=0; while(*q>='0'&&*q<='9'){v=v*10+(*q++-'0'); if(++d>17) bad("number too long");} return neg?-v:v; };
      auto endtok=[&]{ if(*q!=' '&&*q!=0) bad("junk after number"); };
      sk(); if(!*q) bad("empty line");
      i64 id=num(); endtok(); sk(); i64 y=num(); endtok(); sk(); i64 r=num(); endtok(); sk(); i64 cn=num(); endtok(); sk();
      if(y<0||y>=B.S) bad("y out of range"); if(r!=0&&r!=1) bad("res not 0/1");
      if(rd&&(int)y==rd->hole) bad("box at the unknown syllable");
      Box b; b.y=y; b.res=r; b.c0=cs.size(); b.k0=ks.size();
      while(*q&&*q!='|'){ i64 g=num(); if(*q++!=',') bad("comma"); i64 l=num(); if(*q++!=',') bad("comma"); i64 h=num(); endtok(); sk();
        if(g<0||g>=B.G) bad("group out of range"); if(seen[g]==(int)box.size()) bad("group repeated in box"); seen[g]=box.size();
        int sz=B.size[g]; if(h<-1) bad("hi< -1"); if(h==-1) h=sz; if(h>sz){ bad("hi above group size"); } if(l<0||l>h) bad("empty or negative interval");
        cs.push_back({(u16)g,(u8)l,(u8)h}); }
      if(*q!='|') bad("no | separator"); q++; sk();
      size_t nc=cs.size()-b.c0; if((i64)nc!=cn) nMismatch++;
      while(*q){ i64 g=num(); if(*q++!=',') bad("comma"); i64 k=num(); endtok(); sk(); if(g<0||g>=B.G) bad("kid group out of range"); ks.push_back({0,(u16)g}); kidId.push_back(k); }
      size_t nk=ks.size()-b.k0; if(nc>65535||nk>65535) bad("too long"); b.cn=nc;b.kn=nk;
      if(!byId.emplace(id,(u32)box.size()).second) bad("duplicate id"); box.push_back(b); ids.push_back(id);
      if(!nl) break; }
    if(!nl) throw Refuse("cert does not end in newline (truncated?)");
    for(size_t i=0;i<ks.size();i++){ auto it=byId.find(kidId[i]); if(it==byId.end()){ks[i].box=NOBOX;danglingKids++;} else ks[i].box=it->second; }
    ok.assign(box.size(),1);
  }
  // ----- single box -----
  struct View { int y,res; const Cond*c; int cn; const Kid*k; int kn; };
  View view(u32 i)const{ const Box&b=box[i]; return {b.y,b.res,cs.data()+b.c0,b.cn,ks.data()+b.k0,b.kn}; }
  void put(const View&v){ for(int i=0;i<v.cn;i++){lo[v.c[i].g]=v.c[i].lo;hi[v.c[i].g]=v.c[i].hi;} }
  void unput(const View&v){ for(int i=0;i<v.cn;i++){lo[v.c[i].g]=0;hi[v.c[i].g]=B.size[v.c[i].g];} }
  // does playing one word of g from the currently loaded interval box always land inside kid k, whose claim is `want`?
  bool lands(int g,u32 k,int want)const{
    if(k==NOBOX||!ok[k]) return false; const Box&b=box[k]; if(b.res!=want||b.y!=B.end[g]) return false;
    const Cond*c=cs.data()+b.c0;
    for(int i=0;i<b.cn;i++,c++){ int l=lo[c->g],h=hi[c->g]; if(c->g==g){ if(l<1)l=1; l--;h--; } if(l<c->lo||h>c->hi) return false; }
    return true; }
  u32 cover(const View&v,int g,int want)const{ for(int i=0;i<v.kn;i++) if(v.k[i].g==g&&lands(g,v.k[i].box,want)) return v.k[i].box; return NOBOX; }
  // 0 = not justified; 1 move; 2 closure; 3 closure+loop rules. `used` = kids the justification relies on.
  int judge(const View&v,std::vector<u32>*used=nullptr){
    put(v); int r=judge2(v,used); unput(v); return r; }
  int judge2(const View&v,std::vector<u32>*used){
    if(v.res==1){
      for(int i=0;i<v.kn;i++){ int g=v.k[i].g; if(lo[g]>=1&&std::count(B.src[g].begin(),B.src[g].end(),v.y)&&lands(g,v.k[i].box,0)){ if(used)used->push_back(v.k[i].box); return 1; } }
      if(rd->run(v.y,lo.data(),hi.data(),F_CLOSURE)==WIN) return 2;
      if(rd->run(v.y,lo.data(),hi.data(),F_ALL)==WIN) return 3;
      return 0; }
    for(int lev=1;lev<=3;lev++){
      Verdict d=OPEN; if(lev>1){ d=rd->run(v.y,lo.data(),hi.data(),lev==2?F_CLOSURE:F_ALL); if(d==WIN) return 0; if(d==LOSE) return lev; }
      std::vector<u32> u; bool all=true;
      for(int g:B.out[v.y]) if(hi[g]>=1&&!(lev>1&&rd->dead[g])){ u32 k=cover(v,g,1); if(k==NOBOX){all=false;break;} u.push_back(k); }
      if(all){ if(used) used->insert(used->end(),u.begin(),u.end()); return lev; } }
    return 0; }
  // greatest set of boxes in which every box is justified using boxes of the set only
  int passes=0;
  void solve(std::vector<u8>*how=nullptr){
    if(how) how->assign(box.size(),0);
    std::vector<u32> work; passes=1;
    for(u32 i=0;i<box.size();i++){ int h=judge(view(i)); if(how)(*how)[i]=h; if(!h){ok[i]=0;work.push_back(i);} }
    if(work.empty()) return;
    std::vector<u32> st(box.size()+1,0),par(ks.size()); // reverse index kid -> boxes that name it
    for(auto&k:ks) if(k.box!=NOBOX) st[k.box+1]++;
    for(size_t i=0;i<box.size();i++) st[i+1]+=st[i];
    { auto pos=st; for(u32 i=0;i<box.size();i++) for(u32 j=0;j<box[i].kn;j++){ u32 k=ks[box[i].k0+j].box; if(k!=NOBOX) par[pos[k]++]=i; } }
    while(!work.empty()){ u32 x=work.back(); work.pop_back(); for(u32 j=st[x];j<st[x+1];j++){ u32 i=par[j]; if(!ok[i]) continue; passes++; int h=judge(view(i)); if(how)(*how)[i]=h; if(!h){ok[i]=0;work.push_back(i);} } } }
  struct Query { int y=-1,res=0; std::vector<int> left; };
  // BLOCK = the words that are really gone. Every other word of the query line is a ghost.
  void setSeal(const std::string&line,const std::string&block){ std::string b=block; for(char&c:b) if(c==',') c=' '; std::set<std::string> bl; for(auto&w:words(b)) bl.insert(w); if(bl.empty()) throw Refuse("empty BLOCK");
    rd->ghost.assign(B.G,0); auto t=words(line); std::set<std::string> used(t.begin()+2,t.end()); for(auto&w:bl) if(!used.count(w)) throw Refuse("BLOCK word is not in the query: "+w);
    for(auto&w:used) if(!bl.count(w)){ auto it=wgrp.find(w); if(it==wgrp.end()) throw Refuse("query word"); rd->ghost[it->second]=1; }
    rd->seal=true; }
  Query loadQuery(const std::string&line){ auto t=words(line); if(t.size()<2) throw Refuse("query too short"); Query q; auto d=decode(t[0]); if(d.size()!=1) throw Refuse("query syllable"); auto it=sidx.find(d[0]); if(it==sidx.end()) throw Refuse("query syllable not in syl list"); q.y=it->second;
    if(t[1]!="W"&&t[1]!="L") throw Refuse("query result"); q.res=t[1]=="W"; q.left=B.size; std::set<std::string> u;
    for(size_t i=2;i<t.size();i++){ if(!dict.count(t[i])) throw Refuse("query word not in dict: "+t[i]); if(!u.insert(t[i]).second) throw Refuse("query word repeated: "+t[i]); auto w=wgrp.find(t[i]); if(w!=wgrp.end()) q.left[w->second]--; }
    return q; }
  bool contains(u32 i,const Query&q)const{ const Box&b=box[i]; if(b.y!=q.y||b.res!=q.res) return false; const Cond*c=cs.data()+b.c0; for(int j=0;j<b.cn;j++,c++) if(q.left[c->g]<c->lo||q.left[c->g]>c->hi) return false; return true; }
};
}

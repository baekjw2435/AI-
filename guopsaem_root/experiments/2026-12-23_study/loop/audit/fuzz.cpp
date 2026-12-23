// end-to-end fuzzer: runs the VERBATIM checker source (included below, i/o redirected to memory, trace hooks only) on random tiny games
// and compares every accepted box and every proved query with an exact brute-force solver written from the spec.
#include <bits/stdc++.h>
struct Trace{ bool even,eveny,odd3,loop,door,doory,doorself,kids; int nl; }; static Trace TR; static void TRreset(){ TR=Trace{}; }
struct AccR{ int id; std::string how; Trace t; }; static std::vector<AccR> ACCS; static void ACC(int id,const char*h){ ACCS.push_back({id,h,TR}); }
static std::map<std::string,std::string> MEMF; struct FakeIf:std::istringstream{ FakeIf(const char*p):std::istringstream(MEMF.at(p)){} };
struct Rej{}; static std::string OUTS; static std::istringstream QIN;
static int xprintf(const char*f,...){ char b[4096]; va_list a; va_start(a,f); int n=vsnprintf(b,sizeof b,f,a); va_end(a); OUTS+=b; return n; }
static int xputs(const char*s){ OUTS+=s; OUTS+='\n'; return 0; }
static const char* xgetenv(const char*n){ return strcmp(n,"SMALL")==0?"1":nullptr; }
#define ifstream FakeIf
#define main vchk_main
#define exit(x) throw Rej()
#define printf xprintf
#define puts xputs
#define getenv xgetenv
#define cin QIN
#include CHK
#undef ifstream
#undef main
#undef exit
#undef printf
#undef puts
#undef getenv
#undef cin
// ---------- independent part
typedef unsigned long long u64; static mt19937_64 rng; static int rnd(int n){ return rng()%n; } static bool pr(double p){ return (rng()>>11)*(1.0/9007199254740992.0)<p; }
static string enc(int c){ string s; s+=char(0xE0|c>>12); s+=char(0x80|(c>>6&63)); s+=char(0x80|(c&63)); return s; }
static vector<int> dec3(const string&s){ vector<int> r; for(size_t i=0;i+2<s.size();i+=3) r.push_back((s[i]&15)<<12|(s[i+1]&63)<<6|(s[i+2]&63)); return r; }
static map<int,int> CT; static void initct(){ auto add=[&](string a,string b){ auto x=dec3(a),y=dec3(b); assert(x.size()==y.size()); for(size_t i=0;i<x.size();i++) CT[x[i]]=y[i]; }; add("랴려료류리례","야여요유이예"); add("라래로루르뢰","나내노누느뇌"); add("녀뇨뉴니","여요유이"); assert(CT.size()==16); }
static int conv1(int c){ int t=(c-0xAC00)%28; auto it=CT.find(c-t); return it==CT.end()?c:it->second+t; }
struct G{ vector<int> src; int to,cap; vector<string> words; };
struct Bx{ int y,res; vector<int> lo,hi; vector<array<int,3>> cond; bool truth; };
int main(int ac,char**av){
  initct(); for(int c=0xAC00;c<=0xD7A3;c++) if(conv1(c)!=cv(c)){ printf("CONV MISMATCH %x\n",c); return 1; }
  u64 seed=atoll(av[1]); double T=atof(av[2]); int stopat=ac>3?atoi(av[3]):1; int maxst=ac>4?atoi(av[4]):1500; rng.seed(seed); auto t0=chrono::steady_clock::now(); auto el=[&]{ return chrono::duration<double>(chrono::steady_clock::now()-t0).count(); };
  vector<vector<string>> pool={{"나","라"},{"여","려","녀"},{"이","리","니"},{"낙","락"},{"예","례"},{"내","래"},{"유","류","뉴"},{"가"},{"다"},{"마"},{"바"},{"각"}};
  long games=0,boxes=0,acc=0,falseAcc=0,rejects=0,qn=0,qp=0,qfalse=0,allp=0,tested=0,falseGiven=0; map<string,long> path; int shown=0;
  auto fin=[&]{ printf("seed %llu time %.0f games %ld rejects %ld(expected empties) box-evaluations %ld (false ones offered %ld) ACCEPTED %ld FALSE-ACCEPTED %ld | runs ending ALL PROVED %ld | queries %ld proved %ld FALSELY-PROVED %ld\n",seed,el(),games,rejects,boxes,falseGiven,acc,falseAcc,allp,qn,qp,qfalse); for(auto&p:path) printf("   %-34s %ld\n",p.first.c_str(),p.second); };
  while(el()<T&&falseAcc+qfalse<stopat){ games++;
    // ---- game
    vector<int> syl; { int k=1+rnd(3); if(pr(.15)) k=0; vector<int> o(pool.size()); iota(o.begin(),o.end(),0); shuffle(o.begin(),o.end(),rng); for(int i:o){ if((int)syl.size()>=5) break; if(pool[i].size()>1){ if(!k) continue; k--; for(auto&s:pool[i]) if(pr(.85)) syl.push_back(dec3(s)[0]); } else if(pr(.75)) syl.push_back(dec3(pool[i][0])[0]); } if(syl.size()>6) syl.resize(6); if(syl.empty()) continue; shuffle(syl.begin(),syl.end(),rng); }
    int N=syl.size(); vector<int> firsts=syl; for(int s:syl) firsts.push_back(conv1(s)); sort(firsts.begin(),firsts.end()); firsts.erase(unique(firsts.begin(),firsts.end()),firsts.end());
    int ng=2+rnd(8); double pl=pr(.5)?.45:.15; map<pair<vector<int>,int>,vector<string>> cls; set<string> used; vector<string> dict; int mid=0xB000; long st=1; int nmid=rnd(3); double p1=pr(.5)?.7:.4;
    for(int i=0;i<ng;i++){ int f=firsts[rnd(firsts.size())]; int l=syl[rnd(N)]; if(pr(pl)) l=pr(.7)&&count(syl.begin(),syl.end(),f)?f:l; int c=pr(p1)?1:pr(.6)?2:3; for(int j=0;j<c;j++){ string w=enc(f); int m=nmid==0?1:rnd(3); if(f==l&&!pr(.98)) m=0; for(int q=0;q<max(m,1);q++) w+=enc(mid++); w+=enc(l); if(!used.insert(w).second) continue; dict.push_back(w); vector<int> src; for(int s=0;s<N;s++) if(syl[s]==f||conv1(syl[s])==f) src.push_back(s); int t=find(syl.begin(),syl.end(),l)-syl.begin(); cls[{src,t}].push_back(w); } }
    if(pr(.2)) dict.push_back(enc(0xD558)+enc(0xD558)); // unplayable word, left out of the groups
    if(pr(.1)&&!used.count(enc(syl[0]))){ int s0=syl[0]; string w=enc(s0); dict.push_back(w); vector<int> src; for(int s=0;s<N;s++) if(syl[s]==s0||conv1(syl[s])==s0) src.push_back(s); cls[{src,0}].push_back(w); } // one-syllable word
    vector<G> gr; for(auto&c:cls){ auto ws=c.second; shuffle(ws.begin(),ws.end(),rng); while(!ws.empty()){ int k=pr(.75)?ws.size():1+rnd(ws.size()); G g; g.src=c.first.first; g.to=c.first.second; g.cap=k; g.words.assign(ws.end()-k,ws.end()); ws.resize(ws.size()-k); gr.push_back(g); } }
    shuffle(gr.begin(),gr.end(),rng); shuffle(dict.begin(),dict.end(),rng); int E=gr.size(); vector<long> mul(E); for(int g=0;g<E;g++){ mul[g]=st; st*=gr[g].cap+1; if(st>maxst) break; } if(st>maxst) continue;
    // ---- exact solver: win[state] = bitmask of syllables where the receiver wins (state index order is compatible with removal of words)
    vector<unsigned char> win(st,0); vector<int> d(E,0); for(long i=0;i<st;i++){ long r=i; for(int g=0;g<E;g++){ d[g]=r%(gr[g].cap+1); r/=gr[g].cap+1; } for(int g=0;g<E;g++) if(d[g]&&!(win[i-mul[g]]>>gr[g].to&1)) for(int s:gr[g].src) win[i]|=1<<s; }
    auto idx=[&](const vector<int>&c){ long i=0; for(int g=0;g<E;g++) i+=c[g]*mul[g]; return i; };
    auto truth=[&](int y,int res,const vector<int>&lo,const vector<int>&hi){ vector<int> c=lo; while(true){ if((win[idx(c)]>>y&1)!=res) return false; int g=0; while(g<E&&c[g]==hi[g]){ c[g]=lo[g]; g++; } if(g==E) return true; c[g]++; } };
    // ---- boxes
    vector<Bx> bs; auto rstate=[&]{ vector<int> c(E); int m=rnd(3); for(int g=0;g<E;g++) c[g]=m==0?gr[g].cap:m==1?rnd(gr[g].cap+1):pr(.7)?gr[g].cap:rnd(gr[g].cap+1); return c; };
    auto mk=[&](int y,int res,vector<int> lo,vector<int> hi){ Bx b; b.y=y; b.res=res; b.lo=lo; b.hi=hi; b.truth=truth(y,res,lo,hi);
      for(int g=0;g<E;g++){ int C=gr[g].cap; if(lo[g]==0&&hi[g]==C&&pr(.6)) continue; int H=hi[g]==C&&pr(.5)?-1:hi[g]; int L=lo[g]==0&&pr(.1)?-1-rnd(3):lo[g]; if(H==C&&pr(.1)) H=C+rnd(3); if(pr(.1)){ if(pr(.5)){ b.cond.push_back({g,L,-1}); b.cond.push_back({g,rnd(lo[g]+1),H}); } else { b.cond.push_back({g,rnd(lo[g]+1),H}); b.cond.push_back({g,L,hi[g]+rnd(C-hi[g]+1)}); } } else b.cond.push_back({g,L,H}); }
      shuffle(b.cond.begin(),b.cond.end(),rng); bs.push_back(b); };
    int nleaf=10+rnd(25); for(int i=0;i<nleaf;i++){ int y=rnd(N); vector<int> c=rstate(),lo=c,hi=c; int mode=rnd(4); double w=mode==0?0:mode==1?.25:mode==2?.6:1; for(int g=0;g<E;g++) if(pr(w)){ int a=rnd(gr[g].cap+1),b=rnd(gr[g].cap+1); lo[g]=min(a,b); hi[g]=max(a,b); } int t=win[idx(c)]>>y&1; mk(y,pr(.75)?t:rnd(2),lo,hi); }
    int ntight=rnd(12); for(int i=0;i<ntight;i++){ int y=rnd(N); vector<int> c=rstate(),lo=c,hi=c; int t=win[idx(c)]>>y&1; vector<int> o; for(int g=0;g<E;g++) for(int k=0;k<gr[g].cap;k++){ o.push_back(2*g); o.push_back(2*g+1); } shuffle(o.begin(),o.end(),rng); int extra=rnd(2); for(int q:o){ int g=q/2; auto l2=lo,h2=hi; if(q&1) h2[g]=min(h2[g]+1,gr[g].cap); else l2[g]=max(l2[g]-1,0); if(l2==lo&&h2==hi) continue; if(truth(y,t,l2,h2)) lo=l2,hi=h2; else if(extra&&pr(.1)){ extra=0; lo=l2; hi=h2; break; } } mk(y,t,lo,hi); }
    { map<pair<int,long>,int> seen; int lim=bs.size()+5+rnd(40); double wd=pr(.3)?0:pr(.5)?.15:.4; function<void(int,vector<int>,int)> rec=[&](int y,vector<int> c,int dep){ if((int)bs.size()>=lim||!seen.insert({{y,idx(c)},1}).second) return; int t=win[idx(c)]>>y&1; vector<int> lo=c,hi=c; for(int g=0;g<E;g++) if(pr(wd)){ lo[g]=rnd(c[g]+1); hi[g]=c[g]+rnd(gr[g].cap-c[g]+1); } mk(y,pr(.97)?t:1-t,lo,hi); if(dep==0) return; vector<int> gs; for(int g=0;g<E;g++) if(c[g]&&count(gr[g].src.begin(),gr[g].src.end(),y)) gs.push_back(g); shuffle(gs.begin(),gs.end(),rng); for(int g:gs){ int kt=win[idx(c)-mul[g]]>>gr[g].to&1; if(t&&kt) continue; auto c2=c; c2[g]--; rec(gr[g].to,c2,dep-1); if(t) break; } }; int nr=1+rnd(4); for(int i=0;i<nr;i++) rec(rnd(N),rstate(),pr(.5)?12:2); }
    if((int)bs.size()>90) bs.resize(90); int nb=bs.size(); vector<int> ids(nb); { set<int> s; for(int i=0;i<nb;i++){ int v; do v=pr(.9)?rnd(500):rnd(2000000000); while(!s.insert(v).second); ids[i]=v; } } bool putEmpty=pr(.003);
    vector<char> live(nb,1); string fd,fg,fs; for(auto&w:dict) fd+=w+"\n"; for(auto&g:gr){ for(auto&w:g.words) fg+=w+" "; fg+="\n"; } for(int s:syl) fs+=enc(s)+"\n"; MEMF["d"]=fd; MEMF["g"]=fg; MEMF["s"]=fs;
    double pk=pr(.7)?1:.7;
    for(int round=0;round<6;round++){
      string cert; map<int,int> i2; for(int i=0;i<nb;i++) if(live[i]) i2[ids[i]]=i; if(i2.empty()) break;
      map<int,vector<int>> kids; vector<int> lv; for(int i=0;i<nb;i++) if(live[i]) lv.push_back(i);
      for(int i:lv){ auto&b=bs[i]; cert+=to_string(ids[i])+" "+to_string(b.y)+" "+to_string(b.res)+" "+to_string(b.cond.size()); for(auto&c:b.cond) cert+=" "+to_string(c[0])+","+to_string(c[1])+","+to_string(c[2]); cert+=" |"; vector<pair<int,int>> ks; for(int g=0;g<E;g++) if(count(gr[g].src.begin(),gr[g].src.end(),b.y)) for(int j:lv) if(bs[j].y==gr[g].to&&bs[j].res!=b.res&&pr(pk)) ks.push_back({g,j}); if(pr(.3)) for(int q=0;q<3;q++) ks.push_back({rnd(E),lv[rnd(lv.size())]}); if(!ks.empty()&&pr(.1)) ks.push_back(ks[rnd(ks.size())]); shuffle(ks.begin(),ks.end(),rng); for(auto&k:ks){ cert+=" "+to_string(k.first)+","+to_string(ids[k.second]); kids[i].push_back(k.second); } cert+="\n"; }
      if(putEmpty) cert+="2000000001 0 1 1 0,2,1 |\n";
      MEMF["c"]=cert; string q; vector<tuple<string,int,int,long>> qs; int nq=round?6:3; for(int i=0;i<nq;i++){ int y; vector<int> c(E); int r; if(pr(.7)){ auto&b=bs[lv[rnd(lv.size())]]; y=b.y; r=b.res; for(int g=0;g<E;g++) c[g]=b.lo[g]+rnd(b.hi[g]-b.lo[g]+1); if(pr(.3)){ int g=rnd(E); c[g]=rnd(gr[g].cap+1); } } else { y=rnd(N); r=rnd(2); c=rstate(); } vector<string> us; for(int g=0;g<E;g++){ auto w=gr[g].words; shuffle(w.begin(),w.end(),rng); for(int k=0;k<gr[g].cap-c[g];k++) us.push_back(w[k]); } shuffle(us.begin(),us.end(),rng); string l=enc(syl[y])+(r?" W":" L"); for(auto&w:us) l+=" "+w; q+=l+"\n"; qs.push_back({l,y,r,idx(c)}); }
      QIN.clear(); QIN.str(q); OUTS.clear(); ACCS.clear(); const char*a[]={"vchk2","d","g","s","c",nullptr}; bool rej=false; try{ vchk_main(5,(char**)a); }catch(Rej&){ rej=true; }
      if(rej){ rejects++; if(!putEmpty){ printf("UNEXPECTED %s\n",OUTS.c_str()); return 1; } break; } if(putEmpty){ printf("EMPTY BOX NOT REJECTED\n"); return 1; }
      // parse FAIL lines, propagate dependencies myself
      vector<char> bad(nb,0); { istringstream is(OUTS); string l; while(getline(is,l)) if(l.rfind("FAIL box ",0)==0) bad[i2.at(atoi(l.c_str()+9))]=1; } long nf=count(bad.begin(),bad.end(),1); if((long)ACCS.size()+nf!=(long)lv.size()){ printf("ACC/FAIL COUNT MISMATCH\n"); return 1; } bool anybad=nf>0; vector<char> bad0=bad;
      for(bool ch=true;ch;){ ch=false; for(int i:lv) if(!bad[i]) for(int k:kids[i]) if(bad[k]){ bad[i]=1; ch=true; break; } }
      boxes+=lv.size(); for(int i:lv) falseGiven+=!bs[i].truth; bool allproved=OUTS.find("ALL PROVED")!=string::npos; if(allproved){ allp++; if(anybad){ printf("ALL PROVED WITH FAILED BOX\n"); return 1; } }
      auto dump=[&](string why){ if(shown++<3) printf("=== %s\n--- dict\n%s--- grp\n%s--- syl\n%s--- cert\n%s--- q\n%s--- output\n%s",why.c_str(),fd.c_str(),fg.c_str(),fs.c_str(),cert.c_str(),q.c_str(),OUTS.c_str()); };
      for(auto&A:ACCS){ int i=i2.at(A.id); if(bad[i]) continue; acc++; string h=A.how; path[h]++; path["res "+string(bs[i].res?"W ":"L ")+h]++; Trace&t=A.t; bool leaf=kids[i].empty(); if(h!="move"){ if(t.even) path["flag even used"]++; if(t.eveny) path["flag even at y"]++; if(t.odd3) path["flag odd>1 used"]++; if(t.loop) path["flag loop(z=y) used"]++; if(t.door) path["flag door used"]++; if(t.doory) path["flag door playable from y"]++; if(t.doorself) path["flag door also playable from z(conv)"]++; if(t.kids) path["flag kids+closure mix"]++; if(t.kids&&(t.even||t.door)) path["flag kids+door/even mix"]++; if(t.even&&t.door) path["flag even and door"]++; }
        if(!bs[i].truth){ falseAcc++; path["FALSE via "+h]++; dump("FALSE BOX ACCEPTED id "+to_string(A.id)+" path "+h); } }
      for(auto&[l,y,r,ix]:qs){ qn++; bool np=OUTS.find("QUERY NOT PROVED: "+l.substr(0,200)+"\n")!=string::npos; if(np) continue; qp++; if((win[ix]>>y&1)!=r){ qfalse++; dump("FALSE QUERY PROVED "+l); } }
      bool any=false; for(int i:lv) if(bad0[i]){ live[i]=0; any=true; } if(!any) break; }
  } fin(); return falseAcc+qfalse>0; }

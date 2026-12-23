// Skeptic's own certificate checker. Written from the rules + own proof; no code from cert.py.
// usage: vchk dict grp syl cert < queries ; query line: SYL W|L used words...   (the box is searched here, ids are not trusted)
// Mode flags: NODOOR=1 -> door/loop rule off. FORBID="끔 뿔" -> closure may not mark these syllables as lost/won by loops... (see code)
// PROOF OBLIGATION per box (y,res,[lo,hi]): for every count vector in the interval the receiver of y gets res. Induction on number of words left.
#include <bits/stdc++.h>
using namespace std;
[[noreturn]] void die(const string&s){ printf("REJECT %s\n",s.c_str()); exit(1); }
typedef vector<int> VI;
VI u8d(const string&s){ VI r; for(size_t i=0;i<s.size();){ unsigned char c=s[i]; int n=c<0x80?1:(c>>5)==6?2:(c>>4)==14?3:4; int v=c&(n==1?0x7f:n==2?0x1f:n==3?0x0f:7); while(--n) v=v*64+(s[++i]&63); i++; r.push_back(v);} return r; }
int cv(int s){ if(s<0xAC00||s>0xD7A3) die("non-hangul"); int o=s-0xAC00,t=o%28,m=o/28%21,l=o/588; auto in=[&](initializer_list<int> a){return find(a.begin(),a.end(),m)!=a.end();};
 // medial order: a ae ya yae eo e yeo ye o wa wae oe yo u wo we wi yu eu ui i
 int nl=l; if(l==5){ if(in({2,6,7,12,17,20})) nl=11; else if(in({0,1,8,11,13,18})) nl=2; } else if(l==2&&in({6,12,17,20})) nl=11; return 0xAC00+nl*588+m*28+t; }
struct Box{ int y,res; vector<array<int,3>> c; vector<pair<int,int>> k; };
int main(int ac,char**av){
  auto rd=[&](const char*p){ ifstream f(p); if(!f) die(string("open ")+p); vector<string> r; string w; while(f>>w) r.push_back(w); return r; };
  vector<string> D=rd(av[1]); { set<string> s(D.begin(),D.end()); if(s.size()!=D.size()||(D.size()!=2276&&!getenv("SMALL"))) die("dict size/dup"); }
  vector<string> SS=rd(av[3]); int N=SS.size(); map<int,int> sx; vector<int> code; for(auto&s:SS){ VI v=u8d(s); if(v.size()!=1||sx.count(v[0])) die("syl"); int id=sx.size(); sx[v[0]]=id; code.push_back(v[0]); }
  auto sources=[&](int first){ VI r; for(int i=0;i<N;i++) if(code[i]==first||cv(code[i])==first) r.push_back(i); return r; };
  vector<VI> src; VI to,cap; map<string,int> gi; { ifstream f(av[2]); string l; while(getline(f,l)){ istringstream is(l); string w; int g=src.size(),n=0; while(is>>w){ VI v=u8d(w); if(gi.count(w)) die("dup word in groups"); gi[w]=g; if(!sx.count(v.back())) die("target not listed"); VI s=sources(v[0]); int t=sx[v.back()]; if(!n){ src.push_back(s); to.push_back(t);} else if(src[g]!=s||to[g]!=t) die("group mixes words "+l); n++; } if(!n) die("empty group"); cap.push_back(n); } }
  { set<string> ds(D.begin(),D.end()); for(auto&p:gi) if(!ds.count(p.first)) die("not a dict word"); for(auto&w:D){ VI v=u8d(w); bool play=!sources(v[0]).empty(); if(play!=(bool)gi.count(w)) die("word coverage "+w); if(!sx.count(v.back())&&play) die("closure under play"); } }
  int E=src.size(); vector<VI> out(N),in(N); for(int g=0;g<E;g++){ in[to[g]].push_back(g); for(int s:src[g]) out[s].push_back(g); }
  auto canplay=[&](int g,int s){ return find(src[g].begin(),src[g].end(),s)!=src[g].end(); };
  unordered_map<int,Box> B; { ifstream f(av[4]); if(!f) die("cert"); string l; while(getline(f,l)){ if(l.empty()||l[0]=='R') continue; size_t p=l.find('|'); string a=l.substr(0,p),b=p==string::npos?"":l.substr(p+1); istringstream is(a); int id,n; Box x; is>>id>>x.y>>x.res>>n; string t; while(is>>t){ int g,lo,hi; if(sscanf(t.c_str(),"%d,%d,%d",&g,&lo,&hi)!=3||g<0||g>=E) die("box fmt"); x.c.push_back({g,lo,hi}); } istringstream ks(b); while(ks>>t){ int g,c; if(sscanf(t.c_str(),"%d,%d",&g,&c)!=2) die("kid fmt"); x.k.push_back({g,c}); } if(x.y<0||x.y>=N||(x.res!=0&&x.res!=1)||B.count(id)) die("box hdr"); B[id]=x; } }
  bool NODOOR=getenv("NODOOR"); set<int> forb; if(getenv("FORBID")){ istringstream is(getenv("FORBID")); string w; while(is>>w) forb.insert(sx.at(u8d(w)[0])); }
  map<string,long> st; long nf=0; vector<int> failed; long forbUsed=0;
  auto bounds=[&](const Box&x,VI&lo,VI&hi){ lo.assign(E,0); hi=cap; for(auto&c:x.c){ lo[c[0]]=max(lo[c[0]],c[1]); if(c[2]>=0) hi[c[0]]=min(hi[c[0]],c[2]); } for(int g=0;g<E;g++) if(lo[g]>hi[g]) die("empty box"); };
  // worlds: conditional terminal tables, second implementation (file WORLDS: name;zero words;one words;at-least-one words;syl value ...;special words)
  struct WD{ string n; map<int,pair<int,int>> c; map<int,int> bd; set<int> sp; }; vector<WD> wd; if(getenv("WORLDS")){ ifstream f(getenv("WORLDS")); string l; while(getline(f,l)){ vector<string> p; string t; istringstream is(l); while(getline(is,t,';')) p.push_back(t); p.resize(6); WD w; w.n=p[0]; auto each=[&](const string&x,auto fn){ istringstream q(x); string a; while(q>>a) fn(a); };
    each(p[1],[&](string a){ int g=gi.at(a); if(cap[g]!=1) die("world word not single"); w.c[g]={0,0}; }); each(p[2],[&](string a){ int g=gi.at(a); if(cap[g]!=1) die("world word not single"); w.c[g]={1,1}; }); each(p[3],[&](string a){ int g=gi.at(a); w.c[g]={1,cap[g]}; });
    { istringstream q(p[4]); string a; int v; while(q>>a>>v) w.bd[sx.at(u8d(a)[0])]=v; } each(p[5],[&](string a){ int g=gi.at(a); if(cap[g]!=1) die("special not single"); w.sp.insert(g); }); wd.push_back(w); } }
  VI lo,hi,cl,ch; ofstream wout; if(getenv("WOUT")) wout.open(getenv("WOUT"));
  for(auto&bp:B){ const Box&x=bp.second; bounds(x,lo,hi);
    unordered_multimap<int,int> kid(x.k.begin(),x.k.end());
    // after one word of g is used from ANY state in the box with cnt[g]>=1, is the child in box b with the opposite result?
    auto goes=[&](int g){ auto r=kid.equal_range(g); for(auto it=r.first;it!=r.second;++it){ auto q=B.find(it->second); if(q==B.end()) die("missing child"); const Box&b=q->second; if(b.y!=to[g]||b.res!=1-x.res) continue; bool ok=true; for(auto&c:b.c){ int l=lo[c[0]],h=hi[c[0]]; if(c[0]==g){ l=max(l,1)-1; h=h-1; } int bl=max(0,c[1]),bh=c[2]<0?cap[c[0]]:c[2]; if(l<bl||h>bh){ ok=false; break; } } if(ok) return true; } return false; };
    if(x.res==1){ bool ok=false; for(auto&k:x.k) if(canplay(k.first,x.y)&&lo[k.first]>=1&&goes(k.first)){ ok=true; break; } if(ok){ st["move"]++; continue; } }
    // reduced game: alive groups. state per syllable: T (no alive exit => receiver lost), V (sure exit into a T syllable => receiver wins)
    vector<char> alive(E); for(int g=0;g<E;g++) alive[g]=hi[g]>0; vector<char> S(N,0); string how="closure";
    auto settle=[&](){ for(bool c=true;c;){ c=false; for(int s=0;s<N;s++) if(!S[s]&&!forb.count(s)){ bool any=false,win=false; for(int g:out[s]) if(alive[g]){ any=true; if(lo[g]>=1&&S[to[g]]=='T') win=true; } if(!any){ S[s]='T'; c=true; } else if(win){ S[s]='V'; c=true; for(int g:in[s]) alive[g]=0; } } } };
    bool ok=false;
    auto lossdone=[&](){ for(int g:out[x.y]) if(alive[g]&&!goes(g)) return false; return true; };
    if(x.res==0){ bool q=true; for(int g:out[x.y]) if(hi[g]&&!goes(g)){ q=false; break; } if(q){ st["move"]++; continue; } }
    settle();
    while(true){ if(S[x.y]){ ok=(S[x.y]=='V')==(x.res==1); break; } if(x.res==0&&lossdone()){ ok=true; break; }
      if(NODOOR) break; // reachable set in the reduced game
      vector<char> R(N,0); VI q{x.y}; R[x.y]=1; for(size_t i=0;i<q.size();i++) for(int g:out[q[i]]) if(alive[g]&&!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); }
      bool ch=false; for(int z:q){ if(S[z]||forb.count(z)) continue; int nl=0,lg=-1,doors=0,dg=-1; for(int g:in[z]) if(alive[g]){ bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; if(oth){ doors+=hi[g]; dg=g; } else if(self){ nl+=hi[g]; lg=g; } }
        if(nl!=1||lo[lg]!=1) continue; if(z==x.y){ if(!doors){ S[z]='V'; how="loop"; ch=true; break; } } else if(doors==1){ alive[dg]=0; how="door"; settle(); ch=true; break; } }
      if(!ch) break; }
    if(!ok) for(auto&w:wd){ if(w.bd.count(x.y)) continue; bool in_=true; for(auto&c:w.c) if(lo[c.first]<c.second.first||hi[c.first]>c.second.second) in_=false; if(!in_) continue;
      vector<char> T(N,0); vector<char> al(E,0); for(int g=0;g<E;g++) if(hi[g]>0) for(int s:src[g]) if(!w.bd.count(s)) al[g]=1; // words playable only at terminals do not exist
      for(auto&b:w.bd) T[b.first]=b.second==1?'V':b.second==2?'T':'O'; auto killin=[&](int s){ for(int g:in[s]) if(!w.sp.count(g)) al[g]=0; }; for(int s2=0;s2<N;s2++) if(T[s2]=='V') killin(s2);
      auto run=[&](){ for(bool c=true;c;){ c=false; for(int s=0;s<N;s++) if(!T[s]){ int a=0; bool wn=false; for(int g:out[s]) if(al[g]){ a++; if(lo[g]>0&&T[to[g]]=='T'&&!w.sp.count(g)) wn=true; } if(wn){ T[s]='V'; killin(s); c=true; } else if(!a){ T[s]='T'; c=true; } } } }; run();
      for(;;){ if(T[x.y]){ ok=(T[x.y]=='V')==(x.res==1); break; } if(x.res==0){ bool all=true; for(int g:out[x.y]) if(al[g]&&!goes(g)) all=false; if(all){ ok=true; break; } }
        vector<char> R(N,0); VI q{x.y}; R[x.y]=1; bool exitr=false; for(size_t i=0;i<q.size();i++){ int s=q[i]; if(T[s]=='O') exitr=true; if(w.bd.count(s)) continue; for(int g:out[s]) if(al[g]){ if(w.sp.count(g)) exitr=true; if(!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); } } }
        bool chg=false; for(int z:q){ if(T[z]) continue; int loops=0,lg=-1,others=0,dg=-1; for(int g:in[z]){ if(exitr){ if(!hi[g]) continue; if(src[g].size()==1&&src[g][0]==z){ loops+=al[g]?hi[g]:2; lg=g; } else { others+=hi[g]; dg=g; } } else { if(!al[g]) continue; bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; if(oth){ others+=hi[g]; dg=g; } else if(self){ loops+=hi[g]; lg=g; } } }
          if(loops!=1||lo[lg]!=1) continue; if(z==x.y){ if(!others){ T[z]='V'; chg=true; break; } } else if(others==1&&al[dg]&&!w.sp.count(dg)){ al[dg]=0; run(); chg=true; break; } }
        if(!chg) break; }
      if(ok){ how="world "+w.n; if(wout) wout<<bp.first<<"\n"; break; } }
    if(!ok){ failed.push_back(bp.first); if(failed.size()<=3||getenv("SMALL")) printf("FAIL box %d syl %s res %d\n",bp.first,SS[x.y].c_str(),x.res); } else st[how]++; }
  long bad=failed.size(); printf("boxes %zu ok %ld fail %ld :",B.size(),(long)B.size()-bad,bad); for(auto&p:st) printf(" %s %ld",p.first.c_str(),p.second); puts("");
  if(!forb.empty()){ // propagate: which boxes are still good when failed ones are removed (least fixpoint by dependency)
  }
  set<int> badset(failed.begin(),failed.end()); { // boxes depending on bad boxes are unproved too
    map<int,VI> par; for(auto&p:B) for(auto&k:p.second.k) par[k.second].push_back(p.first); VI q=failed; for(size_t i=0;i<q.size();i++) for(int p:par[q[i]]) if(badset.insert(p).second) q.push_back(p); }
  if(getenv("SCAN")){ int K=atoi(getenv("SCAN")); string line; while(getline(cin,line)){ istringstream is(line); string s,r,w; if(!(is>>s>>r)) continue; int y=sx.at(u8d(s)[0]); VI c=cap; set<int> fw; while(is>>w) c[gi.at(w)]--;
      struct M{ int res; vector<pair<int,int>> need; vector<short> mx; }; vector<M> ms; map<vector<int>,vector<int>> idx; // need: group->min copies used ; mx: max copies that may be used
      for(auto&p:B){ const Box&x=p.second; if(x.y!=y||badset.count(p.first)) continue; M m; m.res=x.res; m.mx.assign(E,99); bool ok=true; int tot=0; map<int,int> nd; for(auto&k:x.c){ int h=k[2]<0?cap[k[0]]:k[2]; if(c[k[0]]>h) { int q=c[k[0]]-h; nd[k[0]]=max(nd[k[0]],q); } int a=c[k[0]]-max(0,k[1]); if(a<0){ ok=false; break; } m.mx[k[0]]=min<int>(m.mx[k[0]],a); } if(!ok) continue; vector<int> key; for(auto&q:nd){ tot+=q.second; for(int j=0;j<q.second;j++) key.push_back(q.first);} if(tot>K) continue; idx[key].push_back(ms.size()); ms.push_back(m); }
      auto val=[&](VI D){ sort(D.begin(),D.end()); int n=D.size(); int out=-1; for(int mask=0;mask<(1<<n);mask++){ VI k; for(int i=0;i<n;i++) if(mask>>i&1) k.push_back(D[i]); auto it=idx.find(k); if(it==idx.end()) continue; for(int b:it->second){ bool ok=true; for(int g:D){ int u=count(D.begin(),D.end(),g); if(ms[b].mx[g]<u){ ok=false; break; } } if(ok){ if(out>=0&&out!=ms[b].res) die("CONTRADICTING BOXES"); out=ms[b].res; if(!getenv("ALLBOX")) return out; } } } return out; };
      int myun=u8d("\xEB\xA9\xB4")[0]; VI gs; vector<string> nmw(E); for(auto&p:gi) if(nmw[p.second].empty()) nmw[p.second]=p.first; for(int g=0;g<E;g++) if(u8d(nmw[g])[0]!=myun) gs.push_back(g);
      long tot[3]={0,0,0}; VI single(E,0); int b0=val({}); printf("base %s :",b0<0?"?":b0?"W":"L"); for(int g:gs){ int v=val({g}); tot[v+1]++; single[g]=v; if(v) printf(" %s=%s",nmw[g].c_str(),v<0?"?":"W"); } printf(" | singles L %ld W %ld ? %ld",tot[1],tot[2],tot[0]);
      if(K>=2){ long t2[3]={0,0,0}; string mw; for(size_t i=0;i<gs.size();i++) for(size_t j=i;j<gs.size();j++){ int a=gs[i],b=gs[j]; if(a==b&&cap[a]<2) continue; int v=val({a,b}); t2[v+1]++; if(v!=0&&single[a]==0&&single[b]==0) mw+=" "+nmw[a]+"+"+nmw[b]+(v<0?"?":""); } printf(" | pairs L %ld W %ld ? %ld | new:%s",t2[1],t2[2],t2[0],mw.substr(0,1500).c_str()); } puts(""); fflush(stdout); } return 0; }
  string line; long nq=0,okq=0; map<string,long> qs; while(getline(cin,line)){ istringstream is(line); string s,r,w; if(!(is>>s>>r)) continue; int y=sx.at(u8d(s)[0]),res=r=="W"; VI c=cap; set<string> us; while(is>>w){ if(!gi.count(w)||!us.insert(w).second) die("query word "+w); if(--c[gi[w]]<0) die("neg"); } nq++; bool f=false; for(auto&p:B){ const Box&x=p.second; if(x.y!=y||x.res!=res||badset.count(p.first)) continue; bool in=true; for(auto&k:x.c) if(c[k[0]]<k[1]||(k[2]>=0&&c[k[0]]>k[2])){ in=false; break; } if(in){ f=true; break; } } okq+=f; if(f) qs[r]++; else printf("QUERY NOT PROVED: %s\n",line.substr(0,200).c_str()); }
  printf("queries %ld proved %ld (W %ld L %ld) %s\n",nq,okq,qs["W"],qs["L"],bad==0&&okq==nq&&nq?"ALL PROVED":"NOT ALL"); return bad||okq<nq; }

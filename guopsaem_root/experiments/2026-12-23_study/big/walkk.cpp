// r8_aud: plays B from a certificate (own code; ref.cpp only as oracle for strategy-stealing "door/loop" positions).
// modes: games N seed policy | tree | sample N seed
#define NOMAIN
#include "ref.cpp"
typedef vector<int> VI;
struct Bx{ int y,res; vector<array<int,3>> c; vector<pair<int,int>> k; };
int N_; vector<string> SY; vector<int> scode; vector<vector<string>> gw; vector<VI> gsrc; VI gto,gcap; vector<VI> gout,gin; vector<Bx> bx; unordered_map<int,int> bid; vector<int> depth_;
vector<VI> idx[2];
struct Pos{ int y; VI c; };
void refinit(const char*dict){ ifstream f(dict); vector<string> W; string w; while(f>>w) W.push_back(w); int bits=22;
  vector<vector<int>> ch; for(auto&x:W) ch.push_back(dec8(x)); auto add=[&](int c){ if(!sid.count(c)){ sid[c]=S++; code.push_back(c);} return sid[c]; }; add(dec8("면")[0]); for(auto&c:ch) add(c.back());
  map<pair<int,int>,int> gm; for(size_t i=0;i<W.size();i++){ int f0=ch[i][0],t=sid[ch[i].back()]; auto k=make_pair(f0,t); if(!gm.count(k)){ G g; g.to=t; for(int s=0;s<S;s++) if(code[s]==f0||du(code[s])==f0) g.src.push_back(s); gm[k]=gr.size(); gr.push_back(g);} gr[gm[k]].ws.push_back(W[i]); gof[W[i]]=gm[k]; }
  E=gr.size(); outE.resize(S);inE.resize(S); for(int g=0;g<E;g++){ for(int s:gr[g].src) outE[s].push_back(g); if(!gr[g].src.empty()) inE[gr[g].to].push_back(g); } cur.assign(E,0);oc.assign(S,0);mk.assign(S,0);inR.assign(S,0);
  mt19937_64 rng(20261222); zob.resize(E); for(auto&z:zob) for(auto&x:z) x=rng(); zs.resize(S); for(auto&x:zs) x=rng(); TT.assign(1ull<<bits,TE{0,0,0}); TM=(1ull<<bits)-1; }
int oracle(const Pos&p,double secs){ VI c(E,0); for(size_t g=0;g<gw.size();g++) if(p.c[g]) c[gof[gw[g][0]]]+=p.c[g]; Lst l; for(int g=0;g<E;g++) if(c[g]&&!gr[g].src.empty()) l.push_back({(short)g,(short)c[g]}); return solve(sid[scode[p.y]],l,secs); }
bool inbox(const Bx&b,const Pos&p){ if(b.y!=p.y) return false; for(auto&k:b.c) if(p.c[k[0]]<k[1]||(k[2]>=0&&p.c[k[0]]>k[2])) return false; return true; }
// closure at the exact position: 'V' word choice
int pointV(const Pos&p,int&best){ int M=gw.size(); vector<char> al(M); for(int g=0;g<M;g++) al[g]=p.c[g]>0; vector<char> s(N_,0); vector<int> via(N_,-1); for(bool ch=true;ch;){ ch=false; for(int i=0;i<N_;i++) if(!s[i]){ bool any=false; int win=-1; for(int g:gout[i]) if(al[g]){ any=true; if(s[gto[g]]==1) win=g; } if(!any){ s[i]=1; ch=true; } else if(win>=0){ s[i]=2; via[i]=win; ch=true; for(int g:gin[i]) al[g]=0; } } } best=via[p.y]; return s[p.y]; }
int main(int a,char**v){ // walk dict grp syl cert mode ...
  refinit(v[1]); { ifstream f(v[3]); string w; while(f>>w){ SY.push_back(w); scode.push_back(dec8(w)[0]); } N_=SY.size(); } map<int,int> sx; for(int i=0;i<N_;i++) sx[scode[i]]=i;
  { ifstream f(v[2]); string l; while(getline(f,l)){ istringstream is(l); string w; gw.push_back({}); while(is>>w) gw.back().push_back(w); int f0=dec8(gw.back()[0])[0]; VI s; for(int i=0;i<N_;i++) if(scode[i]==f0||du(scode[i])==f0) s.push_back(i); gsrc.push_back(s); gto.push_back(sx.at(dec8(gw.back()[0]).back())); gcap.push_back(gw.back().size()); } }
  int M=gw.size(); gout.resize(N_); gin.resize(N_); for(int g=0;g<M;g++){ gin[gto[g]].push_back(g); for(int s:gsrc[g]) gout[s].push_back(g); }
  { FILE*f=fopen(v[4],"r"); char*ln=0; size_t cp=0; while(getline(&ln,&cp,f)>0){ if(ln[0]=='R'||ln[0]=='\n') continue; char*q=ln; auto num=[&](){ return (int)strtol(q,&q,10); }; int id=num(); Bx b; b.y=num(); b.res=num(); int n=num(); b.c.reserve(n); while(true){ while(*q==' ') q++; if(*q=='|'||*q=='\n'||!*q) break; int g=num(); q++; int lo=num(); q++; int hi=num(); b.c.push_back({g,lo,hi}); } if(*q=='|'){ q++; while(true){ while(*q==' ') q++; if(*q=='\n'||!*q) break; int g=num(); q++; int c=num(); b.k.push_back({g,c}); } } bid[id]=bx.size(); bx.push_back(move(b)); } fclose(f); }
  for(auto&b:bx) for(auto&k:b.k) k.second=bid.at(k.second); for(int r=0;r<2;r++) idx[r].resize(N_); for(size_t i=0;i<bx.size();i++) idx[bx[i].res][bx[i].y].push_back(i);
  auto find_=[&](const Pos&p,int res)->int{ int kl=-1; for(int i:idx[res][p.y]) if(inbox(bx[i],p)){ if(!bx[i].k.empty()) return i; if(kl<0) kl=i; } return kl; };
  fprintf(stderr,"boxes %zu\n",bx.size()); string mode=v[5]; vector<string> pre; { istringstream is(getenv("PRE")?getenv("PRE"):"꾼둑 꾼둑꾼둑"); string w; while(is>>w) pre.push_back(w); }
  map<string,int> wg; for(int g=0;g<M;g++) for(auto&w:gw[g]) wg[w]=g; int my=sx.at(dec8("면")[0]);
  long cl[8]={0}; // 0 link 1 lookup 2 closure 3 oracle 4 oracle? 5 oracleL(refutation) 6 no-word(B loses)
  double olim=getenv("OLIM")?atof(getenv("OLIM")):0.3, otot=getenv("OTOT")?atof(getenv("OTOT")):0.6; long unres=0,doorat[3]={0,0,0};
  mt19937 rng(a>7?atoi(v[7]):1);
  // depth of proof below box (longest A-forced chain by links), memo iterative
  depth_.assign(bx.size(),-1); { vector<pair<int,size_t>> st; for(size_t r=0;r<bx.size();r++) if(depth_[r]<0){ st.push_back({(int)r,0}); depth_[r]=-2; while(!st.empty()){ auto&t=st.back(); if(t.second<bx[t.first].k.size()){ int c=bx[t.first].k[t.second++].second; if(depth_[c]==-1){ depth_[c]=-2; st.push_back({c,0}); } } else { int d=0; bool w=bx[t.first].res; bool any=false; for(auto&k:bx[t.first].k){ int e=max(0,depth_[k.second])+1; d=any?(w?min(d,e):max(d,e)):e; any=true; } depth_[t.first]=d; st.pop_back(); } } } }
  // B move: returns group or -1 ; sets box after move
  auto bmove=[&](const Pos&p,int hint,int&nb,int&cls)->int{ nb=-1; int b=-1; cls=1; if(hint>=0&&inbox(bx[hint],p)){ b=hint; cls=0; } auto tr=[&](int b)->int{ for(auto&k:bx[b].k) if(p.c[k.first]>0&&find(gsrc[k.first].begin(),gsrc[k.first].end(),p.y)!=gsrc[k.first].end()){ Pos q=p; q.c[k.first]--; q.y=gto[k.first]; if(inbox(bx[k.second],q)&&bx[k.second].res==0){ nb=k.second; return k.first; } } return -1; };
    if(b>=0){ int g=tr(b); if(g>=0) return g; } b=find_(p,1); if(b>=0){ int g=tr(b); if(g>=0){ cls=1; return g; } }
    int g; int s=pointV(p,g); if(s==2&&g>=0){ cls=2; return g; }
    // child in an L box?
    for(int g:gout[p.y]) if(p.c[g]>0){ Pos q=p; q.c[g]--; q.y=gto[g]; int c=find_(q,0); if(c>=0){ nb=c; cls=1; return g; } }
    bool any=false; vector<int> ord,und; for(int g:gout[p.y]) if(p.c[g]>0){ any=true; if(gto[g]==p.y) ord.insert(ord.begin(),g); else ord.push_back(g); } double T1=now(); for(double lim:{0.01,0.1,olim}){ und.clear(); for(int g:ord){ Pos q=p; q.c[g]--; q.y=gto[g]; int r=now()-T1>otot?-1:oracle(q,lim); if(r==0){ cls=3; return g; } if(r<0) und.push_back(g); } if(und.empty()) break; } if(!any){ cls=6; return -1; } if(!und.empty()){ cls=4; return -1; } cls=5; return ord[0]; };
  auto start=[&](){ Pos p; p.y=my; p.c=gcap; for(auto&w:pre) p.c[wg.at(w)]--; return p; };
  if(mode=="tree"){ Pos p=start(); int r=find_(p,0); printf("root box %d conds %zu kids %zu depth %d\n",r,r<0?0:bx[r].c.size(),r<0?0:bx[r].k.size(),r<0?0:depth_[r]); if(r>=0) for(auto&c:bx[r].c) printf("  cond %s cap %d need [%d,%d]\n",gw[c[0]][0].c_str(),gcap[c[0]],c[1],c[2]);
    for(int g:gout[my]) if(p.c[g]>0){ Pos q=p; q.c[g]--; q.y=gto[g]; int h=-1; if(r>=0) for(auto&k:bx[r].k) if(k.first==g) h=k.second; int nb,cls; int b=bmove(q,h,nb,cls); string alt; for(int i:idx[1][q.y]) if(inbox(bx[i],q)) for(auto&k:bx[i].k) alt+=" "+gw[k.first][0]; printf("A %s -> B %s (class %d, depth %d) conds in W-box %zu; replies in containing boxes:%s\n",gw[g][0].c_str(),b<0?"-":gw[b][0].c_str(),cls,nb<0?-1:depth_[nb],h<0?0:bx[h].c.size(),alt.c_str()); }
    return 0; }
  if(mode=="games"){ int N=atoi(v[6]); string pol=v[8]; double tl=atof(v[9]); double T0=now(); map<int,long> len; long win=0,lose=0,g_=0; FILE*o=fopen(v[10],"w"); long turns=0;
    for(;g_<N&&now()-T0<tl;g_++){ Pos p=start(); vector<vector<char>> used(M); for(int g=0;g<M;g++) used[g].assign(gcap[g],0); for(auto&w:pre){ int g=wg[w]; for(int i=0;i<gcap[g];i++) if(gw[g][i]==w) used[g][i]=1; } int cur_=find_(p,0); vector<string> hist; string cs; int worst=0;
      auto pick=[&](int g){ VI f; for(int i=0;i<gcap[g];i++) if(!used[g][i]) f.push_back(i); int i=f[rng()%f.size()]; used[g][i]=1; hist.push_back(gw[g][i]); p.c[g]--; p.y=gto[g]; };
      string pp=pol=="mix"?vector<string>{"rand","deep","few","far"}[g_%4]:pol; bool awin=false,unr=false;
      while(true){ // A
        VI mv; for(int g:gout[p.y]) if(p.c[g]>0) for(int i=0;i<p.c[g];i++) mv.push_back(g); if(mv.empty()){ break; }
        int ch=mv[rng()%mv.size()]; int link=-1; auto lk=[&](int g){ if(cur_>=0) for(auto&k:bx[cur_].k) if(k.first==g) return k.second; return -1; };
        if(hist.empty()&&g_<17*200){ /* cycle the first word */ sort(mv.begin(),mv.end()); ch=mv[(g_/4)%mv.size()]; if(getenv("FIRST")) ch=wg.at(getenv("FIRST")); }
        else if(pp!="rand"&&!(rng()%12==0)){ double bs=-1e18; shuffle(mv.begin(),mv.end(),rng); for(int g:mv){ Pos q=p; q.c[g]--; q.y=gto[g]; double sc=0; int bb; int s=pointV(q,bb); int l=lk(g); if(pp=="deep"){ sc=l>=0?depth_[l]:0; if(s==2) sc-=1000; if(s==1) sc+=1e6; sc+=(rng()%100)/90.0; } else if(pp=="few"){ int n=0; for(int h:gout[q.y]) if(q.c[h]>0) n+=1; sc=-n+(rng()%100)/50.0; if(s==2) sc-=1000; if(s==1) sc+=1e6; } else { int n=0; if(l<0) n-=50; else n=min<int>(300,bx[l].c.size()); sc=n+(rng()%30); if(s==2) sc-=1000; if(s==1) sc+=1e6; } if(sc>bs){ bs=sc; ch=g; } } }
        if(getenv("KK")&&hist.size()>0){ int kk=-1,kn=-1; for(int g:mv){ if(SY[gto[g]]=="꽝") kk=g; if(SY[gto[g]]=="꾼") kn=g; } if(kk>=0&&rng()%4) ch=kk; else if(kn>=0&&rng()%2) ch=kn; }
        link=lk(ch); pick(ch); // B
        int nb,cls; int g=bmove(p,link,nb,cls); cl[cls]++; turns++; cs+=char('0'+cls); worst=max(worst,cls); if(g<0){ if(cls==4){ unr=true; break; } awin=true; break; } if(cls==3||cls==2) nb=-1; pick(g); cur_=nb>=0&&inbox(bx[nb],p)?nb:-1; }
      if(unr) unres++; else if(awin) lose++; else { win++; len[hist.size()]++; } fprintf(o,"%s %s %s",unr?"U":awin?"A":"B",pp.c_str(),cs.c_str()); for(auto&w:hist) fprintf(o," %s",w.c_str()); fputc('\n',o); fflush(o); if(awin||worst>=5) printf("NOTE game %ld worst class %d %s\n",g_,worst,cs.c_str()); }
    fclose(o); printf("games %ld unresolved %ld B wins %ld A wins %ld ; B turns %ld link %ld lookup %ld closure %ld oracle %ld oracle? %ld oracleL %ld noword %ld time %.0f\n",g_,unres,win,lose,turns,cl[0],cl[1],cl[2],cl[3],cl[4],cl[5],cl[6],now()-T0); long s=0,n=0; for(auto&l:len){ s+=l.first*l.second; n+=l.second; } printf("mean length %.1f min %d max %d\n",double(s)/n,len.begin()->first,len.rbegin()->first); return lose>0; }
  if(mode=="sample"){ int N=atoi(v[6]); double lim=atof(v[8]),tl=atof(v[9]),T0=now(); map<string,long> ct; long bad=0; for(int i=0;i<N&&now()-T0<tl;i++){ const Bx&b=bx[rng()%bx.size()]; Pos p; p.y=b.y; p.c=gcap; static const double ps[]={0,0.002,0.01,0.05,0.2,0.5}; double pr=ps[rng()%6]; auto U=[&](){ return (rng()%1000000)/1e6; }; vector<int> lo(M,0),hi=gcap; vector<char> cn(M,0); for(auto&c:b.c){ lo[c[0]]=max(0,c[1]); if(c[2]>=0) hi[c[0]]=min(hi[c[0]],c[2]); cn[c[0]]=1; } for(int g=0;g<M;g++){ p.c[g]=(U()<pr||(cn[g]&&U()<.5))?lo[g]+(int)(rng()%(hi[g]-lo[g]+1)):hi[g]; }
      int r=oracle(p,lim); char buf[64]; snprintf(buf,64,"burn%.3f box%c ref%c",pr,"LW"[b.res],r<0?'?':"LW"[r]); ct[buf]++; if(r>=0&&r!=b.res){ bad++; printf("MISMATCH box %ld syl %s res %d ref %d\n",(long)(&b-&bx[0]),SY[b.y].c_str(),b.res,r); } }
    long d=0,q=0; for(auto&c:ct){ if(c.first.back()=='?') q+=c.second; else d+=c.second; printf("%s %ld\n",c.first.c_str(),c.second);} printf("decided %ld unknown %ld mismatches %ld time %.0f\n",d,q,bad,now()-T0); return bad>0; }
  if(mode=="playout"){ // random legal playouts from the root; opponent follows certificate; side random moves; compare every visited position whose value the certificate gives with ref
    double lim=atof(v[8]),tl=atof(v[9]),T0=now(); int N=atoi(v[6]); long n=0,bad=0,unk=0,dec=0,nogive=0; map<string,long> ct; while(dec<N&&now()-T0<tl){ Pos p=start(); int side=0; int R=rng()%3; // 0: A random, B by cert ; 1: both random ; 2: B random, A random but only non-closure
        int dep=0; while(true){ VI mv; for(int g:gout[p.y]) if(p.c[g]>0) mv.push_back(g); if(mv.empty()) break; int g=-1; if(R==0&&side==1){ int nb,cls; g=bmove(p,-1,nb,cls); } if(R==2){ VI m2; for(int h:mv){ Pos q=p; q.c[h]--; q.y=gto[h]; int bb; if(pointV(q,bb)!=2) m2.push_back(h); } if(!m2.empty()) g=m2[rng()%m2.size()]; } if(g<0) g=mv[rng()%mv.size()]; p.c[g]--; p.y=gto[g]; side^=1; dep++; int bb; if(pointV(p,bb)!=0&&rng()%20) { if(rng()%2) break; continue; }
            int l=find_(p,0),w=find_(p,1); if(l>=0&&w>=0){ printf("CONTRADICTING BOXES syl %s\n",SY[p.y].c_str()); bad++; } if(l<0&&w<0){ nogive++; if(rng()%3==0) break; continue; } int r=oracle(p,lim); int me=w>=0; if(r<0) unk++; else { dec++; ct[string("cert")+"LW"[me]+" ref"+"LW"[r]]++; if(r!=me){ bad++; printf("MISMATCH syl %s cert %d ref %d depth %d\n",SY[p.y].c_str(),me,r,dep); } } n++; } }
    for(auto&c:ct) printf("%s %ld\n",c.first.c_str(),c.second); printf("playout positions decided %ld unknown %ld no-box %ld mismatches %ld time %.0f\n",dec,unk,nogive,bad,now()-T0); return bad>0; }
}

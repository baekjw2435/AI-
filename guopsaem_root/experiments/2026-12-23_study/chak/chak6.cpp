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
  unordered_map<int,Box> B; B.reserve(1500000); { ifstream f(av[4]); if(!f) die("cert"); string l; while(getline(f,l)){ if(l.empty()||l[0]=='R') continue; size_t p=l.find('|'); string a=l.substr(0,p),b=p==string::npos?"":l.substr(p+1); istringstream is(a); int id,n; Box x; is>>id>>x.y>>x.res>>n; string t; while(is>>t){ int g,lo,hi; if(sscanf(t.c_str(),"%d,%d,%d",&g,&lo,&hi)!=3||g<0||g>=E) die("box fmt"); x.c.push_back({g,lo,hi}); } istringstream ks(b); while(ks>>t){ int g,c; if(sscanf(t.c_str(),"%d,%d",&g,&c)!=2) die("kid fmt"); x.k.push_back({g,c}); } if(x.y<0||x.y>=N||(x.res!=0&&x.res!=1)||B.count(id)) die("box hdr"); B[id]=x; } }

  auto G=[&](const char*w){ auto it=gi.find(w); if(it==gi.end()) die(string("no word ")+w); return it->second; }; auto Sy=[&](const char*w){ return sx.at(u8d(w)[0]); };
  int CH=G("면착"),D2[4]={G("착샷"),G("샷웰"),G("웰링턴"),G("턴불청")},CM=G("청기면"),NS=G("넬슨"),SM=G("슨몽"),DS=G("둑슨"),MK=G("몽꾼"),PP=G("뽈뽈"),HH=G("홰홰"),IJ=G("잇짚"),MY=Sy("면"); VI D2v(D2,D2+4),D1={G("착즙"),G("즙청")}; set<int> fbJ={Sy("착"),Sy("즙")},d2(D2,D2+4),fbA={Sy("착"),Sy("샷"),Sy("웰"),Sy("턴")};
  // 되돌리기 길의 갈래를 사전으로 확인
  auto names=[&](const char*y){ set<string> r; int s=Sy(y); for(auto&p:gi) if(canplay(p.second,s)) r.insert(p.first); return r; };
  if(cap[G("착즙")]!=1||cap[G("즙청")]!=1||names("즙")!=set<string>{"즙청"}||names("샷")!=set<string>{"샷웰"}||names("턴")!=set<string>{"턴넬","턴릿","턴불청"}||names("넬")!=set<string>{"넬슨"}||names("슨")!=set<string>{"슨몽"}||names("짚")!=set<string>{"짚뽈","짚홰"}||names("꾼")!=set<string>{"꾼둑","꾼둑꾼둑"}) die("되돌리기 길이 다르다");
  if(cap[CH]!=1||cap[D2[0]]!=1||cap[D2[1]]!=1||cap[D2[2]]!=1||cap[D2[3]]!=1||!canplay(D2[0],Sy("착"))||!canplay(D2[2],Sy("웰"))||!canplay(CM,Sy("청"))||!canplay(IJ,Sy("릿"))||cap[CM]!=21) die("묶음"); for(int g:D2) if(src[g].size()!=1) die("D2 두음");
  { map<string,VI> ent; for(int g:in[Sy("뽈")]) if(g!=PP&&g!=G("짚뽈")) die("뽈 입구"); for(int g:in[Sy("홰")]) if(g!=HH&&g!=G("짚홰")) die("홰 입구"); }
  int FIRST=0; for(int g:out[MY]) FIRST+=cap[g]; // 면에서 낼 단어 수
  VI lo,hi; auto bounds=[&](const Box&x){ lo.assign(E,0); hi=cap; for(auto&c:x.c){ lo[c[0]]=max(lo[c[0]],c[1]); if(c[2]>=0) hi[c[0]]=min(hi[c[0]],c[2]); } };
  // 원래 규칙 그대로의 닫힘(면착=0, D2 쓰임, 청면 하나 덜): 면이 T인가
  auto settleT=[&](vector<char>&alive,vector<char>&S,const VI&lo,bool role){ for(bool c=true;c;){ c=false; for(int s=0;s<N;s++) if(!S[s]){ bool any=false,win=false; for(int g:out[s]) if(alive[g]){ any=true; if(lo[g]>=1&&S[to[g]]=='T'&&!(role&&d2.count(g))) win=true; } if(!any){ if(role&&fbA.count(s)) continue; S[s]='T'; c=true; } else if(win){ S[s]='V'; c=true; for(int g:in[s]) alive[g]=0; } } } };
  auto doors=[&](vector<char>&alive,vector<char>&S,const VI&lo,const VI&hi,int y,bool role)->int{ // 1: 새로 줄었다, 2: y가 V, 0: 없음
      vector<char> R(N,0); VI q{y}; R[y]=1; for(size_t i=0;i<q.size();i++) for(int g:out[q[i]]) if((alive[g]||(role&&g==CH))&&!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); }
      for(int z:q){ if(S[z]) continue; int nl=0,lg=-1,dr=0,dg=-1; for(int g:in[z]) if(alive[g]||(role&&g==CH)){ bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; int h=g==CH?1:hi[g]; if(oth){ dr+=h; dg=g; } else if(self){ nl+=h; lg=g; } }
        if(nl!=1||lo[lg]!=1) continue; if(z==y){ if(!dr){ S[z]='V'; return 2; } } else if(dr==1&&dg!=CH){ alive[dg]=0; settleT(alive,S,lo,role); return 1; } } return 0; };
  auto stdc=[&](vector<char>&alive,vector<char>&S,VI l3,VI h3,int y){ for(int g:D2) l3[g]=h3[g]=1; l3[CH]=h3[CH]=1; for(int g=0;g<E;g++) alive[g]=h3[g]>0; S.assign(N,0); settleT(alive,S,l3,false); while(!S[y]) if(!doors(alive,S,l3,h3,y,false)) break; };
  unordered_map<int,VI> par; map<string,long> st,rs; vector<int> patch; map<string,long> why; vector<int> stk; unordered_set<int> seen; long maxCM=0;
  auto retOK=[&](const Box&x,bool leaf)->string{ // x: 면 L 상자. 면착 → 착샷 샷웰 웰링턴 (턴넬|턴릿|턴불청) 청면 → 같은 상자(면착 0)
    for(int g:D2) if(lo[g]>0) return "길 단어를 상자가 요구"; maxCM=max<long>(maxCM,lo[CM]); if(lo[CM]>=cap[CM]-FIRST) return "청면 모자람";
    bool Q=hi[SM]==0&&lo[NS]>=1,P=lo[SM]>=1&&lo[DS]>=1&&lo[MK]>=1&&lo[NS]>=1; if(!P&&!Q) return "넬 상태"; if(lo[PP]<1||lo[HH]<1) return "짚 상태"; return ""; };
  string line; getline(cin,line); { istringstream is(line); string s,r,w; is>>s>>r; VI c=cap; while(is>>w) c[gi.at(w)]--; int root=-1; for(auto&p:B){ const Box&x=p.second; if(x.y!=MY||x.res!=0) continue; bool in=true; for(auto&k:x.c) if(c[k[0]]<k[1]||(k[2]>=0&&c[k[0]]>k[2])){ in=false; break; } if(in){ root=p.first; break; } } if(root<0) die("root"); if(c[CH]!=0) die("뿌리에 면착이 남아 있음"); for(int g:D2) if(c[g]!=0) die("뿌리에 길 단어가 남아 있음"); stk.push_back(root); seen.insert(root); printf("뿌리 %d, 첫 단어 %d\n",root,FIRST); }
  while(!stk.empty()){ int id=stk.back(); stk.pop_back(); const Box&x=B.at(id); bounds(x); if(hi[CH]!=0){ if(lo[CH]>1) die("?"); st["면착과 상관없는 상자"]++; continue; }
    string bad; auto child=[&](int g)->int{ for(auto&k:x.k) if(k.first==g){ auto q=B.find(k.second); if(q==B.end()) die("missing"); const Box&b=q->second; if(b.y!=to[g]||b.res!=1-x.res) continue; bool ok=true; for(auto&c:b.c){ int l=lo[c[0]],h=hi[c[0]]; if(c[0]==g){ l=max(l,1)-1; h--; } int bl=max(0,c[1]),bh=c[2]<0?cap[c[0]]:c[2]; if(l<bl||h>bh){ ok=false; break; } } if(ok) return k.second; } return -1; };
    if(x.res==1){ int f=-1; bool any=false; for(auto&k:x.k) if(canplay(k.first,x.y)&&lo[k.first]>=1){ int c=child(k.first); if(c<0) continue; any=true; if(d2.count(k.first)) continue; f=c; break; } if(f>=0){ st["B 수"]++; { par[f].push_back(id); if(seen.insert(f).second) stk.push_back(f); } continue; } if(any) bad="B가 길 단어를 씀 "+SS[x.y]; }
    if(bad.empty()&&x.res==0&&fbA.count(x.y)) bad="A가 "+SS[x.y];
    if(bad.empty()&&x.res==0){ VI kids; bool q=true; for(int g:out[x.y]) if(hi[g]){ int c=child(g); if(c<0){ q=false; break; } kids.push_back(c); } if(q&&(x.y!=MY||(bad=retOK(x,false)).empty())){ st[x.y==MY?"면":"A 수"]++; for(int c:kids) { par[c].push_back(id); if(seen.insert(c).second) stk.push_back(c); } continue; } }
    if(bad.empty()){ // 닫힘: B/A 역할을 지키며 다시 구한다
      vector<char> alive(E),S(N,0); VI kids; bool ok=false; stdc(alive,S,lo,hi,x.y); if(S[x.y]&&(S[x.y]=='V')==(x.res==1)){ st["닫힘(실제 판 그대로)"]++; continue; }
      bool fin=false; for(int v=0;v<2&&!fin;v++){ const VI&U=v?D1:D2v; const set<int>&fb=v?fbJ:fbA; // v=0: 긴 길(턴불청), v=1: 짧은 길(착즙 즙청)
        // (나) 면착을 지우고 계산해도 되는 경우. 조건: 길 단어·면착·청면 하나를 '있을 수도 없을 수도'로 놓은 표준 닫힘에서 시작한다.
        // 면착을 뺀 표준 닫힘에서 면이 정해지거나 영역 밖이어야 하고, 고리 규칙을 쓰는 영역에 착·샷·웰·턴이 없어야 하며, 이 넷은 T로 표시되지 않아야 한다.
        VI l4=lo,h4=hi; for(int g:D2) l4[g]=h4[g]=1; for(int g:U) l4[g]=0,h4[g]=min(cap[g],1); l4[CH]=0; h4[CH]=1; if(l4[CM]>0) l4[CM]--; vector<char> a4(E),S4(N,0); for(int g=0;g<E;g++) a4[g]=h4[g]>0; settleT(a4,S4,l4,false); while(!S4[x.y]) if(!doors(a4,S4,l4,h4,x.y,false)) break;
        a4[CH]=0; settleT(a4,S4,l4,false); string e=v?(lo[CM]>=cap[CM]-FIRST?"청면 모자람":""):retOK(x,true); bool good=e.empty(); VI k4; auto ld=[&](){ k4.clear(); if(x.res) return false; for(int g:out[x.y]) if(a4[g]){ int c=child(g); if(c<0) return false; k4.push_back(c); } return true; };
        auto region=[&](){ vector<char> R(N,0); VI q{x.y}; R[x.y]=1; for(size_t i=0;i<q.size();i++) for(int g:out[q[i]]) if(a4[g]&&!R[to[g]]){ R[to[g]]=1; q.push_back(to[g]); } return R; };
        string wh=e; bool done=false; while(good){ for(int f:fb) if(S4[f]=='T') good=false,wh="T:"+SS[f]; if(!good) break; if(S4[x.y]){ done=(S4[x.y]=='V')==(x.res==1); break; } if(ld()){ done=true; break; } vector<char> R=region(); if(!S4[MY]&&R[MY]){ wh="면이 안 정해짐"; for(int g:out[MY]) if(a4[g]&&!S4[to[g]]) wh+=" "+SS[to[g]]; break; } for(int f:fb) if(R[f]) good=false,wh="영역에 "+SS[f]; if(!good) break; if(!doors(a4,S4,l4,h4,x.y,false)){ wh="더 못 줄임"; break; } }
        if(!done) rs[(v?"짧은 길: ":"긴 길: ")+wh]++; if(done&&x.y==MY&&x.res==0&&!e.empty()) done=false;
        if(done){ st[v?"닫힘(면착 지움, 짧은 길)":"닫힘(면착 지움, 긴 길)"]++; for(int c:k4) { par[c].push_back(id); if(seen.insert(c).second) stk.push_back(c); } fin=true; } }
      if(fin) continue;
      alive[CH]=0; for(int g:D2) alive[g]=0; bool myT=S[MY]=='T'; // 여기부터 B는 길 단어를 쓰지 않고 A에게 착·샷·웰·턴을 주지 않는다. 면착은 되돌리기로 따로 막는다
      auto lossdone=[&](){ kids.clear(); for(int g:out[x.y]) if(alive[g]){ int c=child(g); if(c<0) return false; kids.push_back(c); } return true; };
      settleT(alive,S,lo,true); if(S[x.y]) ok=(S[x.y]=='V')==(x.res==1); else if(x.res==0&&!fbA.count(x.y)&&lossdone()) ok=true;
      if(myT) S[MY]=0;
      if(ok&&S[MY]=='T'){ // 닫힘 안에서 면을 받은 A가 면착을 낼 수 있다
        string e=retOK(x,true); if(e.empty()){ VI l2=lo; vector<char> a2(E),S2(N,0); // 되돌린 뒤: 면착 0, 길 단어 0, 청면 하나 덜
         for(int g=0;g<E;g++) a2[g]=hi[g]>0; for(int g:D2) a2[g]=0; if(l2[CM]>0) l2[CM]--; l2=lo; settleT(a2,S2,l2,false); while(!S2[MY]){ int r=doors(a2,S2,l2,hi,MY,false); if(!r) break; } if(S2[MY]!='T') e="되돌린 뒤 닫힘이 안 됨"; } if(!e.empty()) ok=false,bad="닫힘: "+e; }
      if(ok&&x.y==MY&&x.res==0&&S[MY]!='T'){ string e=retOK(x,true); if(!e.empty()) ok=false,bad=e; }
      if(ok){ st["닫힘"]++; for(int c:kids) { par[c].push_back(id); if(seen.insert(c).second) stk.push_back(c); } continue; } if(bad.empty()) bad="닫힘 안 됨 "+SS[x.y]; }
    patch.push_back(id); why[bad]++; }
  printf("본 상자 %zu :",seen.size()); for(auto&p:st) printf(" %s %ld",p.first.c_str(),p.second); printf("\n때울 상자 %zu, 청면 필요 최대 %ld\n",patch.size(),maxCM); vector<pair<long,string>> wv; for(auto&p:why) wv.push_back({-p.second,p.first}); sort(wv.begin(),wv.end()); for(size_t i=0;i<wv.size()&&i<40;i++) printf("  %ld %s\n",-wv[i].first,wv[i].second.c_str());
  puts("(나)가 안 된 까닭"); vector<pair<long,string>> rv; for(auto&p:rs) rv.push_back({-p.second,p.first}); sort(rv.begin(),rv.end()); for(size_t i=0;i<rv.size()&&i<14;i++) printf("  %ld %s\n",-rv[i].first,rv[i].second.c_str());
  if(ac>5){ ofstream f(av[5]); for(int i:patch) f<<i<<"\n"; }

  if(ac>6){ unordered_set<int> bad(patch.begin(),patch.end()); VI q=patch; for(size_t i=0;i<q.size();i++) for(int p:par[q[i]]) if(bad.insert(p).second) q.push_back(p);
    ofstream f(av[6]); long n=0; map<string,int> yc; int nid=0; set<int> sp(D2,D2+4); sp.insert(CH); sp.insert(IJ); sp.insert(CM); sp.insert(D1.begin(),D1.end()); vector<string> buf; for(int id:seen){ if(bad.count(id)) continue; const Box&x=B.at(id); bounds(x); if(hi[CH]!=0) continue; ostringstream o; int c=0; for(auto&k:x.c) if(!sp.count(k[0])){ o<<" "<<k[0]<<","<<k[1]<<","<<k[2]; c++; }
        for(int g:D2){ o<<" "<<g<<",1,-1"; c++; } o<<" "<<CH<<",1,-1 "<<IJ<<",1,-1 "<<CM<<",8,-1"; c+=3; for(int g:D1){ o<<" "<<g<<","<<lo[g]<<","<<(hi[g]>=cap[g]?-1:hi[g]); c++; } f<<++nid<<" "<<x.y<<" "<<x.res<<" "<<c<<o.str()<<" |\n"; n++; if(x.y==MY) yc[x.res?"면W":"면L"]++; }
    printf("보조정리 %ld (면L %d), 때울 것에 기대는 상자 %zu\n",n,yc["면L"],bad.size()); }
}

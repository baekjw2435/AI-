// 증명 줄이기: 근거 상자를, 그 자리를 덮는 다른 상자로 바꿔 가며 필요한 상자만 남긴다.
// 상자마다 따로 검사하고 한 수마다 남은 단어가 줄므로 근거가 서로 물려도 된다(귀납은 남은 단어 수로 한다).
// shrink grp 되풀이 < 증명서(여러 개를 이어 붙여도 됨: 묶음이 같을 때) > 새 증명서.  뿌리는 "R id" 줄(없으면 첫 줄)
#include <bits/stdc++.h>
using namespace std; typedef unsigned char u8;
struct C{int g,lo,hi;}; struct Q{unsigned w[4]; int i; int d=0;}; struct Bk{ vector<unsigned> w0; vector<vector<Q>> v; unordered_map<unsigned,int> m; void add(const Q&q){ auto t=m.emplace(q.w[0],(int)w0.size()); if(t.second){ w0.push_back(q.w[0]); v.emplace_back(); } v[t.first->second].push_back(q); } }; /* 가장 드문 조건으로 나눈 통 */ struct B{long id;int y,r;vector<C> c;vector<pair<int,int>> k;string head;double sc=0;};
int main(int ac,char**av){ ifstream gf(av[1]); vector<int> cap; string l; vector<string> endw; while(getline(gf,l)){ istringstream s(l); string w; int n=0; while(s>>w) n++; cap.push_back(n);}
  vector<int> to(cap.size(),-1); vector<vector<int>> out(512); if(ac>3){ ifstream mf(av[3]); for(size_t g=0;g<cap.size();g++){ int t,n,x; mf>>t>>n; to[g]=t; while(n--){ mf>>x; if(x>=0) out[x].push_back(g);} } } /* 수 표 */ int E=cap.size(); int rep=atoi(av[2]);
  vector<B> b; unordered_map<long,int> ix; vector<vector<pair<int,long>>> kr; vector<long> roots; 
  while(getline(cin,l)){ if(l.empty()) continue; if(l[0]=='R'){ roots.push_back(atol(l.c_str()+2)); continue; } size_t p=l.find('|'); B x; const char*s=l.c_str(); char*e; x.id=strtol(s,&e,10); if(ix.count(x.id)) continue; x.y=strtol(e,&e,10); x.r=strtol(e,&e,10); int n=strtol(e,&e,10); x.head=l.substr(l.find(' ')+1,p-l.find(' ')-1); for(int i=0;i<n;i++){ C c; c.g=strtol(e,&e,10); e++; c.lo=strtol(e,&e,10); e++; c.hi=strtol(e,&e,10); if(c.hi<0||c.hi>cap[c.g]) c.hi=cap[c.g]; x.c.push_back(c);} vector<pair<int,long>> q; e=(char*)s+p+1; while(*e){ while(*e==' ') e++; if(!*e) break; int g=strtol(e,&e,10); e++; long id=strtol(e,&e,10); q.push_back({g,id}); } ix[x.id]=b.size(); b.push_back(x); kr.push_back(q); }
  int N=b.size(); for(int i=0;i<N;i++) for(auto&q:kr[i]){ auto t=ix.find(q.second); if(t==ix.end()){ fprintf(stderr,"근거 없음\n"); return 1; } b[i].k.push_back({q.first,t->second}); } kr.clear(); if(roots.empty()) roots.push_back(b[0].id);
  // 모든 상자에 똑같이 있는 조건은 빼고 견준다
  { unordered_map<long,int> cn; for(auto&x:b) for(auto&c:x.c) cn[((long)c.g<<16)|(c.lo<<8)|c.hi]++; for(auto&x:b){ vector<C> v; for(auto&c:x.c) if(cn[((long)c.g<<16)|(c.lo<<8)|c.hi]<N) v.push_back(c); sort(v.begin(),v.end(),[&](const C&p,const C&q){ return cn[((long)p.g<<16)|(p.lo<<8)|p.hi]<cn[((long)q.g<<16)|(q.lo<<8)|q.hi]; }); x.c=v; } } /* 드문 조건부터 견준다 */
  int Y=0; for(auto&x:b) Y=max(Y,x.y+1); vector<Bk> bk(2*Y); auto mk=[&](int i){ Q q; q.i=i; auto&c=b[i].c; for(int t=0;t<4;t++) q.w[t]=t<(int)c.size()?(unsigned)c[t].g|(unsigned)c[t].lo<<16|(unsigned)c[t].hi<<24:255u<<24; return q; }; for(int i=0;i<N;i++) (void)0;
  vector<int> lo(E),hi(E); int last=N; mt19937 rng(1); fprintf(stderr,"처음 %d",N);
  vector<char> live(N,1); // 이번 바퀴에서 쓸 후보
  for(int it=0;it<rep;it++){ vector<int> deg(N,0); { vector<char> v(N,0); vector<int> st; for(long r:roots){ int i=ix[r]; if(!v[i]){v[i]=1;st.push_back(i);} } while(!st.empty()){ int i=st.back(); st.pop_back(); for(auto&k:b[i].k){ deg[k.second]++; if(!v[k.second]){v[k.second]=1;st.push_back(k.second);} } } if(it) for(int i=0;i<N;i++) live[i]=v[i]; }
    { bk.assign(2*Y,Bk()); vector<int> od; for(int i=0;i<N;i++) if(live[i]&&deg[i]>1) od.push_back(i); stable_sort(od.begin(),od.end(),[&](int a,int c){return deg[a]>deg[c];}); for(int i:od){ Q q=mk(i); q.d=deg[i]; bk[2*b[i].y+b[i].r].add(q); } } /* 많이 쓰이는 것부터 */
    vector<char> in(N,0); vector<Bk> ch(2*Y); deque<int> q; auto add=[&](int i){ if(!in[i]){ in[i]=1; ch[2*b[i].y+b[i].r].add(mk(i)); q.push_back(i);} }; for(long r:roots) add(ix[r]);
    long red=0,sw=0; while(!q.empty()){ int i=q.front(); q.pop_front(); B&x=b[i]; for(int g=0;g<E;g++){ lo[g]=0; hi[g]=cap[g]; } for(auto&c:x.c){ lo[c.g]=max(lo[c.g],c.lo); hi[c.g]=min(hi[c.g],c.hi); }
      auto p0=[&](unsigned w){ int g=w&0xffff; return lo[g]>=(int)(w>>16&255)&&hi[g]<=(int)(w>>24); };
      auto cov=[&](const Q&z){ for(int t=1;t<4;t++){ unsigned w=z.w[t]; int g=w&0xffff; if(lo[g]<(int)(w>>16&255)||hi[g]>(int)(w>>24)) return false; } for(auto&c:b[z.i].c) if(lo[c.g]<c.lo||hi[c.g]>c.hi) return false; return true; };
      if(x.r==1&&!x.k.empty()&&ac>3&&!in[x.k[0].second]){ // 이기는 쪽: 이미 고른 상자로 가는 다른 수가 있으면 그 수로
        bool f=false; for(int g:out[x.y]) if(lo[g]>=1&&to[g]>=0){ int l0=lo[g],h0=hi[g]; lo[g]--; hi[g]--; auto&K=ch[2*to[g]]; for(size_t u=0;u<K.w0.size()&&!f;u++) if(p0(K.w0[u])) for(auto&z:K.v[u]) if(cov(z)){ x.k[0]={g,z.i}; f=true; sw++; break; } lo[g]=l0; hi[g]=h0; if(f) break; }
        if(!f&&it<2){ int bg=-1,bj=-1,bs=deg[x.k[0].second]; for(int g:out[x.y]) if(lo[g]>=1&&to[g]>=0){ int l0=lo[g],h0=hi[g]; lo[g]--; hi[g]--; auto&K=bk[2*to[g]]; for(size_t u=0;u<K.w0.size();u++) if(K.v[u][0].d>bs&&p0(K.w0[u])) for(auto&z:K.v[u]){ if(z.d<=bs) break; if(cov(z)){ bs=z.d; bg=g; bj=z.i; break; } } lo[g]=l0; hi[g]=h0; } if(bj>=0){ x.k[0]={bg,bj}; sw++; } } }
      for(auto&k:x.k){ int g=k.first,o=k.second,key=2*b[o].y+b[o].r; int l0=lo[g],h0=hi[g]; lo[g]=max(l0,1)-1; hi[g]=h0-1; int best=-1; 
        if(in[o]) best=o; if(best<0){ auto&K=ch[key]; for(size_t u=0;u<K.w0.size()&&best<0;u++) if(p0(K.w0[u])) for(auto&z:K.v[u]) if(cov(z)){ best=z.i; break; } }
        if(best<0){ best=o; int bs=deg[o]; auto&K=bk[key]; for(size_t u=0;u<K.w0.size();u++) if(K.v[u][0].d>bs&&p0(K.w0[u])) for(auto&z:K.v[u]){ if(z.d<=bs) break; if(cov(z)){ bs=z.d; best=z.i; break; } } }
        if(best!=o) red++; k.second=best; add(best); lo[g]=l0; hi[g]=h0; } }
    int n=0; for(int i=0;i<N;i++) n+=in[i]; fprintf(stderr," → %d(바꿈 %ld 다른 수 %ld)",n,red,sw); if(n>last*0.995&&it){ last=n; break; } last=n; }
  fprintf(stderr,"\n"); vector<char> v(N,0); vector<int> o; for(long r:roots){ int i=ix[r]; if(!v[i]){v[i]=1;o.push_back(i);} } for(size_t t=0;t<o.size();t++) for(auto&k:b[o[t]].k) if(!v[k.second]){ v[k.second]=1; o.push_back(k.second); }
  string s; for(int i:o){ s=to_string(b[i].id)+" "+b[i].head+"|"; for(auto&k:b[i].k) s+=" "+to_string(k.first)+","+to_string(b[k.second].id); puts(s.c_str()); } }

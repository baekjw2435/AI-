// repair.cpp: 두 증명서(번호 겹치지 않게 밀어 담음)를 판 T에서 다시 검사해 '좋은 상자'만 도서관으로 두고, 나쁜 상자를 구간 상태 탐색으로 다시 푼다.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <cstdint>
#include <algorithm>
#include <ctime>
#include <functional>
using namespace std; typedef vector<int> VI; typedef unsigned char uc;
struct C{uint16_t g; uc lo,hi;}; struct B{uint32_t c0,c1,k0,k1; uint16_t s; uc a;};
int n,m; VI sz,en; vector<VI> out,in_,src; vector<char> dead,fre; vector<C> cs; vector<pair<uint16_t,uint32_t>> ks; vector<B> bs; unordered_map<uint32_t,uint32_t> at; vector<uint32_t> ids; vector<char> bad; vector<vector<uint32_t>> idx;
typedef vector<uc> Iv; struct St{int s; Iv lo,hi;};
VI mp;
void load(FILE*f,uint32_t off){ char*buf=0; size_t cap=0; while(getline(&buf,&cap,f)>0){ char*p=buf; uint32_t id=strtol(p,&p,10)+off; B b; b.s=strtol(p,&p,10); b.a=strtol(p,&p,10); int k=strtol(p,&p,10); b.c0=cs.size();
  for(int i=0;i<k;i++){int g=mp[strtol(p,&p,10)];p++;int lo=strtol(p,&p,10);p++;int h=strtol(p,&p,10); if(h<0||h>sz[g])h=sz[g]; if(fre[g]||dead[g]) continue; cs.push_back({(uint16_t)g,(uc)lo,(uc)h});}
  b.c1=cs.size(); while(*p!='|')p++; p++; b.k0=ks.size(); while(1){while(*p==' ')p++; if(*p=='\n'||!*p)break; int g=mp[strtol(p,&p,10)];p++; uint32_t c=strtol(p,&p,10)+off; ks.push_back({(uint16_t)g,c});} b.k1=ks.size(); at[id]=bs.size(); bs.push_back(b); ids.push_back(id);} }
bool covers(const B&c,const Iv&lo,const Iv&hi){ for(uint32_t j=c.c0;j<c.c1;j++){const C&x=cs[j]; if(lo[x.g]<x.lo||hi[x.g]>x.hi) return false;} return true; }
// 상자 안 규칙. kid(g): g를 내면 상대가 원하는 답과 반대가 되는 게 이미 증명됨. 돌려줌 0 모름, 1 증명됨; 살아남은 것 alive
template<class K> int local(int s0,int a,const Iv&lo,const Iv&hi,K kid,vector<char>&al,vector<char>&S){
 S.assign(m,0); al.assign(n,0); for(int g=0;g<n;g++) al[g]=hi[g]>0;
 auto prop=[&](){ for(bool ch=true;ch;){ ch=false; for(int s=0;s<m;s++) if(!S[s]){ bool any=false,w=false; for(int g:out[s]) if(al[g]){any=true; if(lo[g]>=1&&S[en[g]]=='T') w=true;} if(!any){S[s]='T';ch=true;} else if(w){S[s]='V';ch=true; for(int g:in_[s]) al[g]=0;} } } };
 auto fin=[&](){ if(S[s0]) return (S[s0]=='V')==(a==1); if(a==0){for(int g:out[s0]) if(al[g]&&!kid(g)) return false; return true;} return false; };
 prop();
 while(true){ if(fin()) return 1; if(S[s0]) return 0; vector<char> R(m,0); VI q{s0}; R[s0]=1; for(size_t x=0;x<q.size();x++) for(int g:out[q[x]]) if(al[g]&&!R[en[g]]){R[en[g]]=1;q.push_back(en[g]);}
  bool ch=false; for(int z:q){ if(S[z]) continue; int loops=0,sure=0,door=0; VI lg,dg; bool lone=true,ex=false; for(int g:in_[z]) if(al[g]){ bool self=false,oth=false; for(int s:src[g]) if(R[s])(s==z?self:oth)=true; if(oth){door+=hi[g];dg.push_back(g);} else if(self){loops+=hi[g];sure+=lo[g];lg.push_back(g);} }
   if(!loops||loops!=sure) continue; for(int g:out[z]) if(al[g]){ if(en[g]!=z) ex=true; else if(find(lg.begin(),lg.end(),g)==lg.end()) lone=false; }
   if(!ex&&lone){ S[z]=loops%2?'V':'T'; if(loops%2) for(int g:in_[z]) al[g]=0; prop(); ch=true; break; }
   if(z==s0?door!=0:door!=1) continue; if(loops%2){ if(z==s0) S[z]='V'; else for(int g:dg) al[g]=0; } else for(int g:lg) al[g]=0; prop(); ch=true; break; }
  if(!ch) return 0; } }
long nodes=0,libhit=0; clock_t T0; double LIM=60; map<string,int> memo; vector<string> SN,GN; 
vector<string> trace;
string key(int s,int a,const Iv&lo,const Iv&hi){ string k; k.reserve(2*n+3); k.push_back(s&255); k.push_back(s>>8); k.push_back(a); k.append((const char*)lo.data(),n); k.append((const char*)hi.data(),n); return k; }
int solve(int s,int a,Iv lo,Iv hi,int d,int ind){ // 1 = 이 구간의 모든 상태에서 답 a
 if(double(clock()-T0)/CLOCKS_PER_SEC>LIM) return 0; nodes++;
 for(uint32_t i:idx[s*2+a]) if(!bad[i]&&covers(bs[i],lo,hi)){libhit++;return 1;}
 string k=key(s,a,lo,hi); auto it=memo.find(k); if(it!=memo.end()&&(it->second>=1000||it->second>=d)) return it->second>=1000;
 vector<char> al,S; int r=local(s,a,lo,hi,[](int){return false;},al,S); if(r){memo[k]=1000;return 1;} if(S[s]||d<=0){memo[k]=max(memo[k],S[s]?999:d); return 0;}
 auto after=[&](int g,Iv&L,Iv&H){L=lo;H=hi; if(L[g]<1)L[g]=1; L[g]--;H[g]--;};
 Iv L,H; bool ok=false;
 if(a==0){ ok=true; for(int g:out[s]) if(al[g]){ after(g,L,H); if(!solve(en[g],1,L,H,d-1,ind+1)){ok=false;break;} } }
 else { for(int g:out[s]) if(al[g]&&lo[g]>=1){ after(g,L,H); if(solve(en[g],0,L,H,d-1,ind+1)){ok=true;break;} }
  if(!ok&&d>=2) for(int g:out[s]) if(al[g]&&lo[g]==0&&S[en[g]]!='V'){ after(g,L,H); if(solve(en[g],0,L,H,d-1,ind+1)){ L=lo;H=hi;H[g]=0; if(solve(s,1,L,H,d-1,ind)) ok=true; break; } } }
 if(ok) memo[k]=1000; else memo[k]=max(memo[k],d); return ok; }
int main(int argc,char**v){ // repair 묶음파일 D/F목록 글자파일 뿌리 제한초 증명1 [증명2]
 FILE*f=fopen(v[1],"r"); if(fscanf(f,"%d %d",&n,&m)!=2)return 1; sz.resize(n);en.resize(n);out.resize(m);in_.resize(m);src.resize(n); for(int i=0;i<n;i++){int k; if(fscanf(f,"%d %d %d",&sz[i],&en[i],&k)!=3)return 1; in_[en[i]].push_back(i); while(k--){int s; if(fscanf(f,"%d",&s)!=1)return 1; out[s].push_back(i);src[i].push_back(s);} } fclose(f);
 dead.assign(n,0);fre.assign(n,0); {FILE*q=fopen(v[2],"r");int g;char t; while(fscanf(q," %c %d",&t,&g)==2)(t=='D'?dead:fre)[g]=1; fclose(q);}
 {FILE*q=fopen(v[3],"r"); char b[64]; while(fscanf(q,"%63s",b)==1) SN.push_back(b); fclose(q);} {FILE*q=fopen("gn.txt","r"); char b[256]; while(fscanf(q,"%255s",b)==1) GN.push_back(b); fclose(q);} int root=atoi(v[4]); LIM=atof(v[5]); cs.reserve(30000000);
 for(int a=6;a+1<argc;a+=2){ mp.assign(n,0); FILE*q=fopen(v[a+1],"r"); for(int&x:mp) if(fscanf(q,"%d",&x)!=1) return 1; fclose(q); string c=string("xzcat ")+v[a]; FILE*p=popen(c.c_str(),"r"); load(p,(a-6)/2*10000000u); pclose(p);} idx.resize(2*m); for(size_t i=0;i<bs.size();i++) idx[bs[i].s*2+bs[i].a].push_back(i);
 bad.assign(bs.size(),0); VI bq; Iv lo(n),hi(n); vector<char> al,S;
 auto iv=[&](const B&b){ for(int g=0;g<n;g++){lo[g]=0;hi[g]=dead[g]?0:sz[g];} for(uint32_t j=b.c0;j<b.c1;j++){C&c=cs[j]; lo[c.g]=max(lo[c.g],c.lo); hi[c.g]=min(hi[c.g],c.hi);} };
 auto check=[&](size_t i,bool usebad){ B&b=bs[i]; iv(b); set<int> kid; for(uint32_t j=b.k0;j<b.k1;j++){ int g=ks[j].first; if(hi[g]==0) continue; auto it=at.find(ks[j].second); if(it==at.end()||(usebad&&bad[it->second])) continue; B&c=bs[it->second]; if(c.s!=en[g]||c.a==b.a) continue; uc l0=lo[g],h0=hi[g]; lo[g]=max<int>(l0,1)-1; hi[g]=h0-1; if(covers(c,lo,hi)) kid.insert(g); lo[g]=l0;hi[g]=h0; }
   if(b.a==1) for(int g:kid) if(lo[g]>=1) return true; return local(b.s,b.a,lo,hi,[&](int g){return kid.count(g)>0;},al,S)==1; };
 vector<char> isdirect(bs.size(),0); VI direct; for(size_t i=0;i<bs.size();i++) if(!check(i,false)){bad[i]=1;bq.push_back(i);direct.push_back(i);isdirect[i]=1;} 
 vector<vector<uint32_t>> par(bs.size()); for(size_t i=0;i<bs.size();i++) for(uint32_t j=bs[i].k0;j<bs[i].k1;j++){auto it=at.find(ks[j].second); if(it!=at.end())par[it->second].push_back(i);} for(size_t x=0;x<bq.size();x++) for(uint32_t p:par[bq[x]]) if(!bad[p]){bad[p]=1;bq.push_back(p);} 
 size_t N1=0; while(N1<ids.size()&&ids[N1]<10000000u)N1++; long d1=0,b1=0; for(int i:direct) d1+=(size_t)i<N1; for(int i:bq) b1+=(size_t)i<N1; printf("상자 %zu (첫 증명서 %zu) 바로 실패 %zu (첫 %ld), 기대는 것까지 %zu (첫 %ld)\n",bs.size(),N1,direct.size(),d1,bq.size(),b1); fflush(stdout);
 // 뿌리의 정확한 상태에서 내려가며, 나쁜 상자에 걸리는 상태만 새 상자로 만든다. 돌려줌: 상자 자리(bs의 번호) 또는 -1
 T0=clock(); long gs=0; map<string,long> gm; long nlib=0,nloc=0,nrec=0,fail=0; vector<string> path; vector<char> okb(bs.size(),0);
 auto add=[&](int s,int a,const Iv&lo_,const vector<pair<int,long>>&kd)->long{ B b; b.s=s;b.a=a;b.c0=cs.size(); for(int g=0;g<n;g++) if(!dead[g]) cs.push_back({(uint16_t)g,lo_[g],lo_[g]}); b.c1=cs.size(); b.k0=ks.size(); for(auto&k:kd) ks.push_back({(uint16_t)k.first,ids[k.second]}); b.k1=ks.size(); uint32_t id=90000000u+bs.size(); at[id]=bs.size(); ids.push_back(id); bs.push_back(b); bad.push_back(0); isdirect.push_back(0); return bs.size()-1; };
 function<long(int,int,Iv)> G=[&](int s,int a,Iv c)->long{ gs++;
  string k=key(s,a,c,c); auto it=gm.find(k); if(it!=gm.end()) return it->second;
  for(uint32_t i:idx[s*2+a]) if(!bad[i]&&covers(bs[i],c,c)){nlib++;return gm[k]=i;}
  vector<char> al_,S_; if(local(s,a,c,c,[](int){return false;},al_,S_)){nloc++;return gm[k]=add(s,a,c,{});}
  for(uint32_t i:vector<uint32_t>(idx[s*2+a])) if(bad[i]&&covers(bs[i],c,c)&&!isdirect[i]){ B b=bs[i]; vector<pair<int,long>> kd;
    if(a==1){ for(uint32_t j=b.k0;j<b.k1;j++){ int g=ks[j].first; if(c[g]<1) continue; Iv L=c; L[g]--; long r=G(en[g],0,L); if(r>=0){ kd.push_back({g,r}); nrec++; return gm[k]=add(s,a,c,kd);} } }
    else { bool all=true; for(int g:out[s]) if(al_[g]){ Iv L=c; L[g]--; long r=G(en[g],1,L); if(r<0){all=false;break;} kd.push_back({g,r}); } if(all){nrec++; return gm[k]=add(s,a,c,kd);} } }
  fail++; return gm[k]=-1; };
 Iv L(n); for(int g=0;g<n;g++) L[g]=dead[g]?0:sz[g]; size_t before=bs.size(); long r=G(root,0,L);
 printf("뿌리(온전한 판 T) L %s | 본 상태 %ld: 도서관 %ld, 상자 안 규칙 %ld, 자식으로 %ld, 못 푼 것 %ld | 새 상자 %zu\n",r>=0?"증명됨":"아직 아님",gs,nlib,nloc,nrec,fail,bs.size()-before);
 if(r>=0&&getenv("OUT")){ // 뿌리에서 닿는 상자만 적는다. 죽은 묶음은 빼고 번호를 다시 매긴다
  string o=getenv("OUT"); VI ng(n,-1); int q=0; FILE*fg=fopen((o+".gidx").c_str(),"w"); for(int g=0;g<n;g++) if(!dead[g]){ng[g]=q++; fprintf(fg,"%d\n",g);} fclose(fg);
  vector<long> no(bs.size(),-1); vector<long> od{r}; no[r]=0; for(size_t x=0;x<od.size();x++){ B&b=bs[od[x]]; for(uint32_t j=b.k0;j<b.k1;j++){ if(dead[ks[j].first]) continue; long t=at.at(ks[j].second); if(bad[t]) continue; if(no[t]<0){no[t]=od.size();od.push_back(t);} } }
  FILE*fo=popen(("xz -1 > "+o+".cert.xz").c_str(),"w"); for(long i:od){ B&b=bs[i]; fprintf(fo,"%ld %d %d %u",no[i],b.s,b.a,b.c1-b.c0); for(uint32_t j=b.c0;j<b.c1;j++) fprintf(fo," %d,%d,%d",ng[cs[j].g],cs[j].lo,cs[j].hi); fputs(" |",fo); for(uint32_t j=b.k0;j<b.k1;j++) if(!dead[ks[j].first]&&!bad[at.at(ks[j].second)]) fprintf(fo," %d,%ld",ng[ks[j].first],no[at.at(ks[j].second)]); fputs("\n",fo);} pclose(fo); printf("적은 상자 %zu\n",od.size()); }
}

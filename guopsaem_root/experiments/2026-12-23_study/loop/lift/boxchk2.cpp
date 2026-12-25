// wf/a 독립 상자 검사 2. 판 T: 이름표로 설명된 지운 묶음(DEAD)은 '내면 지는 수'이므로 모든 상자에서 없는 것으로 본다.
// FREE 묶음은 증명서의 조건을 무시하고 [0,전부]로 둔다(그 단어를 온전히 살린 판). 나머지는 증명서 조건 그대로.
// 규칙: (1) 자식 상자 (2) 상자 안 막힘 전파(T/V) (3) 외딴 겹말 규칙(한 번만 들어오는 글자의 겹말 홀짝). 실패한 상자에 기대는 상자도 실패로 돌린다.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <map>
#include <set>
#include <unordered_map>
#include <cstdint>
#include <string>
using namespace std; typedef vector<int> VI;
struct C{uint16_t g; uint8_t lo,hi;}; struct B{uint32_t c0,c1,k0,k1; uint16_t s; uint8_t a;};
int main(int argc,char**v){
 FILE*f=fopen(v[1],"r"); int n,m; if(fscanf(f,"%d %d",&n,&m)!=2)return 1; VI sz(n),en(n); vector<VI> out(m),in(m),src(n);
 for(int i=0;i<n;i++){int k; if(fscanf(f,"%d %d %d",&sz[i],&en[i],&k)!=3)return 1; in[en[i]].push_back(i); while(k--){int s; if(fscanf(f,"%d",&s)!=1)return 1; out[s].push_back(i); src[i].push_back(s);} } fclose(f);
 vector<char> dead(n,0),fre(n,0); {FILE*q=fopen(v[2],"r"); int g; char t; while(fscanf(q," %c %d",&t,&g)==2) (t=='D'?dead:fre)[g]=1; fclose(q);} // D g / F g
 int rootS=atoi(v[3]);
 vector<C> cs; cs.reserve(78000000); vector<pair<uint16_t,uint32_t>> ks; vector<B> bs; vector<uint32_t> ids; unordered_map<uint32_t,uint32_t> at;
 char*buf=0; size_t cap=0;
 while(getline(&buf,&cap,stdin)>0){ char*p=buf; uint32_t id=strtol(p,&p,10); B b; b.s=strtol(p,&p,10); b.a=strtol(p,&p,10); int k=strtol(p,&p,10); b.c0=cs.size();
  for(int i=0;i<k;i++){int g=strtol(p,&p,10);p++;int lo=strtol(p,&p,10);p++;int h=strtol(p,&p,10); if(h<0||h>sz[g])h=sz[g]; if(fre[g]) continue; if(dead[g]) continue; cs.push_back({(uint16_t)g,(uint8_t)lo,(uint8_t)h});}
  b.c1=cs.size(); while(*p==' ')p++; if(*p!='|')return 1; p++; b.k0=ks.size();
  while(1){while(*p==' ')p++; if(*p=='\n'||!*p)break; int g=strtol(p,&p,10);p++; uint32_t c=strtol(p,&p,10); ks.push_back({(uint16_t)g,c});} b.k1=ks.size(); if(at.count(id))return 1; at[id]=bs.size(); bs.push_back(b); ids.push_back(id);}
 VI lo(n),hi(n); vector<char> al(n),St(m); map<string,long> stat; vector<char> bad(bs.size(),0); VI badq; map<int,long> badL;
 vector<char> FposT(m,0); // F가 막힘 전파로 받는 글자
 for(size_t i=0;i<bs.size();i++){ B&b=bs[i]; for(int g=0;g<n;g++){lo[g]=0;hi[g]=dead[g]?0:sz[g];} for(uint32_t j=b.c0;j<b.c1;j++){C&c=cs[j]; if(c.lo>lo[c.g])lo[c.g]=c.lo; if(c.hi<hi[c.g])hi[c.g]=c.hi; if(lo[c.g]>hi[c.g]){puts("빈 상자");return 1;}}
  auto ok=[&](int g,uint32_t cid){auto it=at.find(cid); if(it==at.end())return false; B&c=bs[it->second]; if(c.s!=en[g]||c.a==b.a) return false;
    for(uint32_t j=c.c0;j<c.c1;j++){C&x=cs[j]; int L=lo[x.g],H=hi[x.g]; if(x.g==g){ if(L<1)L=1; L--; H--; } if(L<x.lo||H>x.hi) return false;} return true;};
  set<int> kid; for(uint32_t j=b.k0;j<b.k1;j++){ int g=ks[j].first; bool own=false; for(int h:out[b.s]) own|=h==g; if(own&&hi[g]>0&&ok(g,ks[j].second)) kid.insert(g);}
  string how; 
  if(b.a==1){ for(int g:kid) if(lo[g]>=1) how="자식"; } else { bool all=true; for(int g:out[b.s]) if(hi[g]&&!kid.count(g)) all=false; if(all) how="자식"; }
  if(how.empty()){ fill(St.begin(),St.end(),0); for(int g=0;g<n;g++) al[g]=hi[g]>0; string extra="";
   auto prop=[&](){ for(bool ch=true;ch;){ ch=false; for(int s=0;s<m;s++) if(!St[s]){ bool any=false,w=false; for(int g:out[s]) if(al[g]){ any=true; if(lo[g]>=1&&St[en[g]]=='T') w=true; } if(!any){St[s]='T';ch=true;} else if(w){St[s]='V';ch=true; for(int g:in[s]) al[g]=0;} } } };
   auto fin=[&](){ if(St[b.s]) return (St[b.s]=='V')==(b.a==1); if(b.a==0){ for(int g:out[b.s]) if(al[g]&&!kid.count(g)) return false; return true;} return false; };
   prop();
   while(true){ if(fin()){ how="전파"+extra; break; } if(St[b.s]) break;
     vector<char> R(m,0); VI q{b.s}; R[b.s]=1; for(size_t x=0;x<q.size();x++) for(int g:out[q[x]]) if(al[g]&&!R[en[g]]){R[en[g]]=1;q.push_back(en[g]);}
     bool ch=false;
     for(int z:q){ if(St[z]) continue; int loops=0,sure=0,door=0; VI lg,dg; bool lone=true; bool ex=false;
       for(int g:in[z]) if(al[g]){ bool self=false,oth=false; for(int s:src[g]) if(R[s]) (s==z?self:oth)=true; if(oth){door+=hi[g];dg.push_back(g);} else if(self){loops+=hi[g];sure+=lo[g];lg.push_back(g);} }
       if(!loops||loops!=sure) continue; for(int g:out[z]) if(al[g]){ if(en[g]!=z) ex=true; else {bool in_=false; for(int h:lg) in_|=h==g; if(!in_) lone=false;} }
       if(!ex&&lone){ St[z]=loops%2?'V':'T'; if(loops%2) for(int g:in[z]) al[g]=0; extra="+끝겹말"; prop(); ch=true; break; } // z에 들어오면 다시 나가지 못하므로 한 번뿐
       bool once = z==b.s ? door==0 : door==1; if(!once) continue;
       if(loops%2){ if(z==b.s){St[z]='V';} else for(int g:dg) al[g]=0; extra="+홀수겹말"; prop(); ch=true; break; }
       for(int g:lg) al[g]=0; extra="+짝수겹말"; prop(); ch=true; break; }
     if(!ch) break; }
   if(!how.empty()) for(int s=0;s<m;s++) if(St[s]=='T') FposT[s]=1;
  }
  if(how.empty()){ if(getenv("SHOW")) printf("FAIL %u\n",ids[i]); bad[i]=1;badq.push_back(i);badL[b.s*2+b.a]++;stat["실패"]++;} else stat[how]++;
 }
 printf("상자 %zu 조건 %zu |",bs.size(),cs.size()); for(auto&e:stat) printf(" %s %ld",e.first.c_str(),e.second); puts(""); for(auto&e:badL) printf("  실패 글자 %d 답 %d : %ld\n",e.first/2,e.first%2,e.second);
 // 실패를 위로 전파 (자식이 하나라도 나쁘면 다시 판정하지 않고 나쁘다고 본다: 안전한 쪽)
 vector<vector<uint32_t>> par(bs.size()); for(size_t i=0;i<bs.size();i++) for(uint32_t j=bs[i].k0;j<bs[i].k1;j++){auto it=at.find(ks[j].second); if(it!=at.end()) par[it->second].push_back(i);} 
 for(size_t x=0;x<badq.size();x++) for(uint32_t p:par[badq[x]]) if(!bad[p]){bad[p]=1;badq.push_back(p);}
 printf("기대는 것까지 실패 %zu\n",badq.size());
 // 뿌리: rootS 를 받은 쪽 L, 온전한 판 T(죽은 묶음 0, 나머지 전부 있음)
 long hit=0; for(size_t i=0;i<bs.size();i++) if(!bad[i]&&bs[i].s==rootS&&bs[i].a==0){ bool in_=true; for(uint32_t j=bs[i].c0;j<bs[i].c1;j++) if(sz[cs[j].g]<cs[j].lo||sz[cs[j].g]>cs[j].hi) in_=false; if(in_){ if(!hit) printf("뿌리를 덮는 상자 번호 %u\n",ids[i]); hit++; } } printf("뿌리 증명 %s (%ld)\n",hit?"됨":"안 됨",hit);
}

// cmpct.cpp 입력.ck 출력.ck [실] : 증명에서 어떤 상자의 조건이 더 넓은 상자(글자와 승패가 같음)에 들어가면 넓은 쪽으로 바꿔 쓰고, 뿌리에서 닿는 것만 남긴다.
// 넓은 상자는 늘 '차례가 앞선 것'만 고르므로 돌고 도는 증명이 생기지 않는다. 조건은 고치지 않으므로 vchk3 로 그대로 검사할 수 있다.
#include <bits/stdc++.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <thread>
#include <atomic>
using namespace std; typedef uint32_t u32; typedef unsigned long long u64;
int main(int ac,char**av){ auto t0=chrono::steady_clock::now(); auto el=[&]{ return chrono::duration<double>(chrono::steady_clock::now()-t0).count(); };
 int fd=open(av[1],O_RDONLY); struct stat sb; fstat(fd,&sb); const char*d=(const char*)mmap(0,sb.st_size,PROT_READ,MAP_PRIVATE,fd,0); int NT=ac>3?atoi(av[3]):4;
 auto I=[&](size_t p){ int v; memcpy(&v,d+p,4); return v; }; int m=I(0); size_t p=4+8*(size_t)m; int n=I(p); p+=4; vector<size_t> off(n+1); vector<int> id(n),y(n),r(n),k(n),q(n);
 for(int i=0;i<n;i++){ off[i]=p; id[i]=I(p); y[i]=I(p+4); r[i]=I(p+8); k[i]=I(p+12); p+=16+4*(size_t)k[i]; q[i]=I(p); p+=4+8*(size_t)q[i]; } off[n]=p; fprintf(stderr,"상자 %d 뿌리 %d %.0f초\n",n,m,el());
 int mx=*max_element(id.begin(),id.end()); vector<int> ix(mx+1,-1); for(int i=0;i<n;i++) ix[id[i]]=i;
 auto kid=[&](int i,int j){ return I(off[i]+16+4*(size_t)k[i]+4+8*(size_t)j+4); }; auto kg=[&](int i,int j){ return I(off[i]+16+4*(size_t)k[i]+4+8*(size_t)j); };
 auto kx=[&](int i,int j){ int g=kg(i,j),z=kid(i,j); return (g<0||z<0||z>mx)?-1:ix[z]; };
 // 차례: 자식이 먼저. 같은 조건이면 조건 수가 적은(넓은) 상자를 먼저
 vector<int> dg(n,0); vector<u32> ps(n+1,0); size_t E=0; for(int i=0;i<n;i++) for(int j=0;j<q[i];j++){ int c=kx(i,j); if(c>=0){ dg[i]++; ps[c+1]++; E++; } } for(int i=0;i<n;i++) ps[i+1]+=ps[i]; vector<int> pl(E); { vector<u32> f(ps.begin(),ps.end()-1); for(int i=0;i<n;i++) for(int j=0;j<q[i];j++){ int c=kx(i,j); if(c>=0) pl[f[c]++]=i; } }
 priority_queue<pair<int,int>,vector<pair<int,int>>,greater<>> Q; for(int i=0;i<n;i++) if(!dg[i]) Q.push({k[i],i}); vector<int> T(n,-1),ord; ord.reserve(n); while(!Q.empty()){ int i=Q.top().second; Q.pop(); T[i]=ord.size(); ord.push_back(i); for(u32 a=ps[i];a<ps[i+1];a++) if(!--dg[pl[a]]) Q.push({k[pl[a]],pl[a]}); }
 if((int)ord.size()!=n){ fprintf(stderr,"차례를 못 정함 %zu/%d\n",ord.size(),n); return 1; } fprintf(stderr,"차례 정함 %.0f초\n",el());
 vector<size_t> co(n+1,0); for(int i=0;i<n;i++) co[i+1]=co[i]+k[i]; vector<u32> cc(co[n]); vector<int> kk(n); { atomic<int> z(0); vector<thread> w; for(int t=0;t<NT;t++) w.emplace_back([&]{ int b; while((b=z.fetch_add(4096))<n) for(int i=b;i<min(n,b+4096);i++){ u32*o=&cc[co[i]]; int c=0; for(int j=0;j<k[i];j++){ u32 v=I(off[i]+16+4*(size_t)j); if((v>>16&255)==0&&(v>>24)==255) continue; o[c++]=v; } sort(o,o+c,[](u32 a,u32 b){ return (a&0xffff)<(b&0xffff); }); kk[i]=c; } }); for(auto&x:w) x.join(); } { size_t bad=0; for(int i=0;i<n;i++) for(int j=1;j<kk[i];j++) bad+=(cc[co[i]+j]&0xffff)==(cc[co[i]+j-1]&0xffff); fprintf(stderr,"조건 %.1f개씩, 겹친 조건 %zu\n",double(co[n])/n,bad); }
 typedef array<u64,4> S4; vector<S4> sg(n); for(int i=0;i<n;i++){ S4 s{}; for(int j=0;j<kk[i];j++){ u32 c=cc[co[i]+j]; int g=c&0xffff,lo=c>>16&255,hi=c>>24; u32 h=g*2654435761u; if(lo>0){ u32 a=(h>>24); s[a>>6]|=1ull<<(a&63);} if(hi<255){ u32 a=((h^0x5bd1e995u)*2246822519u)>>24; s[a>>6]|=1ull<<(a&63);} } sg[i]=s; }
 auto sub=[&](int a,int b){ // 상자 a 의 조건이 상자 b 의 조건 안에 들어가는가 (조건은 묶음 번호 차례로 정렬되어 있음)
  const u32*A=&cc[co[a]],*Ae=A+kk[a],*B=&cc[co[b]],*Be=B+kk[b]; for(;B<Be;B++){ u32 c=*B,g=c&0xffff; while(A<Ae&&(*A&0xffff)<g) A++; if(A>=Ae||(*A&0xffff)!=g) return false; bool ok=false; for(const u32*x=A;x<Ae&&(*x&0xffff)==g;x++){ if((*x>>16&255)>=(c>>16&255)&&(*x>>24)<=(c>>24)){ ok=true; break; } } if(!ok) return false; } return true; };
 map<pair<int,int>,vector<int>> G; for(int i:ord) G[{y[i],r[i]}].push_back(i); vector<vector<int>*> L; for(auto&g:G) L.push_back(&g.second); sort(L.begin(),L.end(),[](auto*a,auto*b){return a->size()>b->size();}); fprintf(stderr,"무리 %zu 가장 큰 것 %zu %zu %zu\n",L.size(),L[0]->size(),L[1]->size(),L[2]->size());
 vector<int> rep(n); iota(rep.begin(),rep.end(),0); atomic<int> nx(0); atomic<long> cut(0); vector<thread> th; double lim=ac>4?atof(av[4]):90;
 for(int t=0;t<NT;t++) th.emplace_back([&]{ int a; while((a=nx++)<(int)L.size()){ auto&v=*L[a]; vector<int> kp; vector<S4> ks; for(int i:v){ const S4&s=sg[i]; int f=-1; size_t K=kp.size(); if(el()<lim) for(size_t j=0;j<K;j++){ const S4&b=ks[j]; if((b[0]&~s[0])|(b[1]&~s[1])|(b[2]&~s[2])|(b[3]&~s[3])) continue; if(sub(i,kp[j])){ f=j; break; } } if(f>=0){ rep[i]=kp[f]; cut++; } else { kp.push_back(i); ks.push_back(s); } } } }); for(auto&x:th) x.join();
 fprintf(stderr,"넓은 상자로 바꾼 것 %ld %.0f초\n",cut.load(),el());
 vector<char> in(n,0); vector<int> st; for(int i=0;i<m;i++){ int z=I(4+8*(size_t)i+4); if(z>=0&&z<=mx&&ix[z]>=0){ int c=rep[ix[z]]; if(!in[c]) in[c]=1,st.push_back(c); } } while(!st.empty()){ int i=st.back(); st.pop_back(); for(int j=0;j<q[i];j++){ int c=kx(i,j); if(c>=0){ c=rep[c]; if(!in[c]) in[c]=1,st.push_back(c); } } }
 long nn=0; for(int i=0;i<n;i++) nn+=in[i]; FILE*f=fopen(av[2],"wb"); fwrite(&m,4,1,f); for(int i=0;i<m;i++){ int a=I(4+8*(size_t)i),z=I(4+8*(size_t)i+4); if(z>=0&&z<=mx&&ix[z]>=0) z=id[rep[ix[z]]]; fwrite(&a,4,1,f); fwrite(&z,4,1,f); } int nw=nn; fwrite(&nw,4,1,f);
 for(int i:ord) if(in[i]){ fwrite(d+off[i],1,16+4*(size_t)k[i]+4,f); for(int j=0;j<q[i];j++){ int g=kg(i,j),z=kid(i,j),c=kx(i,j); if(c>=0) z=id[rep[c]]; fwrite(&g,4,1,f); fwrite(&z,4,1,f); } } long sz=ftell(f); if(fclose(f)){ fprintf(stderr,"쓰기 실패\n"); return 1; } printf("상자 %d -> %ld, %ldMB -> %ldMB, %.0f초\n",n,nn,(long)(sb.st_size/1000000),sz/1000000,el()); }

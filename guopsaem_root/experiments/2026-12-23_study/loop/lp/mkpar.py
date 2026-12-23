"""core.cpp -> lp/coreP.cpp : 여러 풀이기가 배운 상자를 공유 메모리로 나눈다. 환경: PARNAME PARID PARN XMIN(내보낼 최소 노드 수)"""
s=open('core.cpp').read()
def R(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:80],c); s=s.replace(a,b)
R("#include <time.h>","#include <time.h>\n#include <sys/mman.h>\n#include <fcntl.h>\n#include <unistd.h>")
R("// ---------------- closure from scratch with reasons","""// ---------------- sharing between processes
int PI_=0,PN_=1; u64 XMIN=8; struct Log{ volatile u64*h; u32*d; u64 cur; }; vector<Log> LG; const u64 LCAP=(3ull<<30)/4; u64 nexp=0,nimp=0;
void parInit(){ const char*nm=getenv("PARNAME"); if(!nm) return; PI_=atoi(getenv("PARID")); PN_=atoi(getenv("PARN")); if(getenv("XMIN")) XMIN=atoll(getenv("XMIN")); for(int j=0;j<PN_;j++){ string p=string("/dev/shm/")+nm+"."+to_string(j); int fd=open(p.c_str(),O_RDWR|O_CREAT,0600); if(fd<0||ftruncate(fd,LCAP*4+64)) { perror("shm"); exit(9); } char*m=(char*)mmap(0,LCAP*4+64,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0); if(m==MAP_FAILED){ perror("mmap"); exit(9); } close(fd); LG.push_back({(volatile u64*)m,(u32*)(m+64),0}); } }
void exportBox(int id){ if(LG.empty()) return; const Box&b=boxes[id]; if(!KD[id].empty()&&KD[id][0].first<0) return; Log&L=LG[PI_]; u64 o=L.cur; if(o+b.n+3>LCAP) return; L.d[o]=id; L.d[o+1]=BY[id]|(u32)b.res<<16; L.d[o+2]=b.n; for(int i=0;i<b.n;i++) L.d[o+3+i]=pk(pool[b.off+i]); L.cur=o+3+b.n; __atomic_store_n((u64*)L.h,L.cur,__ATOMIC_RELEASE); pin[id]=1; nexp++; }
void importAll(){ for(int j=0;j<(int)LG.size();j++) if(j!=PI_){ Log&L=LG[j]; u64 e=__atomic_load_n((u64*)L.h,__ATOMIC_ACQUIRE); while(L.cur<e){ u32*q=L.d+L.cur; int n=q[2],y=q[1]&0xffff,r=q[1]>>16; Box b; b.off=pool.size(); b.n=n; b.res=r; b.dead=0; for(int i=0;i<n;i++){ u32 w=q[3+i]; pool.push_back({(u16)(w&0xffff),(u8)(w>>16&0xff),(u8)(w>>24)}); } int id=boxes.size(); boxes.push_back(b); act.push_back(AINC*0.5f); pin.push_back(0); KD.push_back({{-1-j,(int)q[0]}}); BY.push_back(y); wlpush(LB[r][y],n?pk(pool[b.off]):0xff000000u,id); nimp++; L.cur+=3+n; } } }
// ---------------- closure from scratch with reasons""")
R("for(auto&k:KD[b]) K(k.second); }\n","for(auto&k:KD[b]) if(k.first>=0) K(k.second); }\n")
R("inline void mid(int y,u32 tp,u32 td,V&res,u64 K,int dep){ if(","inline void mid(int y,u32 tp,u32 td,V&res,u64 K,int dep){ if(!LG.empty()){ u64 n0=nodes; mid_(y,tp,td,res,K,dep); if(res.box>=0&&nodes-n0>=XMIN) exportBox(res.box); return; } if(")
R("nodes++; if((nodes&15)==0) gcCheck();","nodes++; if((nodes&1023)==0&&!LG.empty()) importAll(); if((nodes&15)==0) gcCheck();")
R("int rd(){ int x;","""u64 gid(int b){ if(!KD[b].empty()&&KD[b][0].first<0) return (u64)KD[b][0].second*8+(-1-KD[b][0].first); return (u64)b*8+PI_; }
vector<u8> dumped; void dumpP(vector<int> st,FILE*f){ dumped.resize(boxes.size(),0); while(!st.empty()){ int b=st.back(); st.pop_back(); if(dumped[b]) continue; dumped[b]=1; if(!KD[b].empty()&&KD[b][0].first<0){ fprintf(f,"IMP %llu\\n",(unsigned long long)gid(b)); continue; } auto&B=boxes[b]; if(B.dead){ fprintf(f,"DEAD %d\\n",b); continue; } fprintf(f,"%llu %d %d %d",(unsigned long long)gid(b),BY[b],(int)B.res,(int)B.n); for(int i=0;i<B.n;i++){auto&c=pool[B.off+i]; fprintf(f," %d,%d,%d",(int)c.g,(int)c.lb,c.ub==UI?-1:(int)c.ub);} fprintf(f," |"); for(auto&k:KD[b]){ fprintf(f," %d,%llu",k.first,(unsigned long long)gid(k.second)); if(!dumped[k.second]) st.push_back(k.second);} fprintf(f,"\\n"); } }
int rd(){ int x;""")
R("clearT();\n  int q; while(","clearT(); parInit();\n  int q; while(")
R("    if(q==-30){","""    if(q==-33){ char fn[512]; if(scanf("%511s",fn)!=1) return 1; int m=rd(); if(m<0){ dumped.assign(boxes.size(),0); m=-m-1; } FILE*f=fopen(fn,"a"); vector<int> st; while(m--) st.push_back(rd()); dumpP(st,f); fclose(f); puts("D"); fflush(stdout); continue; }
    if(q==-34){ printf("x exp %llu imp %llu live %zu\\n",(unsigned long long)nexp,(unsigned long long)nimp,countLive()); fflush(stdout); continue; }
    if(q==-30){""")
R('else if(s=="LR") LR=x;','else if(s=="LR") LR=x; else if(s=="XMIN") XMIN=x;')
R("tend=t0+secs; stopf=false;","tend=t0+secs; stopf=false; if(!LG.empty()) importAll();")
R('if(R.box>=0){ printf(" id %d :",R.box);','if(R.box>=0){ if(!LG.empty()) exportBox(R.box); printf(" id %d :",R.box);')
open('lp/coreP.cpp','w').write(s)

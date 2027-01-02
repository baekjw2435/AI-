"""mk74.py : coreZ73 의 색인 만들기(-76)만 고쳐 coreZ74 를 만든다. 상자의 조건을 묶음(SXMB. 없으면 남은 메모리의 35%, 300~2500MB)씩 파일 차례대로 한 번 읽어 메모리에 모은 뒤 색인을 만든다. 만드는 법과 결과는 그대로다"""
s=open('lp/coreZ73.cpp').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
i=s.index('struct SXB{'); j=s.index('void sxbuild('); k=s.index('\n',j); B=s[i:k]
B=B.replace('struct SXB{ const WL&L;','struct SXD{ vector<C> c; vector<size_t> o; }; /* 한 글자 목록의 조건만 모은 것: i번째 상자의 조건은 c[o[i]..o[i+1]) */\nstruct SXB{ const SXD*D=nullptr; struct Bx{ const C*c; int n; }; Bx bx(u32 i)const{ if(D) return {&D->c[D->o[i]],(int)(D->o[i+1]-D->o[i])}; const Box&B=boxes[L.id[i]]; return {&pool[B.off],B.n}; } const WL&L;',1)
n1=B.count('const Box&B=boxes[L.id[ix[t]]];'); n2=B.count('pool[B.off+j]'); print('바꾼 곳',n1,n2); assert n1==4 and n2==4
B=B.replace('const Box&B=boxes[L.id[ix[t]]];','const Bx B=bx(ix[t]);').replace('pool[B.off+j]','B.c[j]')
a='void sxbuild(WL&L,int K=48){ SXI*X=new SXI(); X->K=K; X->ns=L.id.size(); SXB b(L,UR[L.yy],*X);'; assert B.count(a)==1
B=B.replace(a,'void sxbuild(WL&L,int K=48,const SXD*D=nullptr){ SXI*X=new SXI(); X->K=K; X->ns=L.id.size(); SXB b(L,UR[L.yy],*X); b.D=D;')
B+='''
/* Lq 의 목록들을 묶음으로 나눠: (1) 상자 번호 차례로 조건을 모으고(파일을 앞에서 뒤로 한 번), (2) 네 가닥으로 색인을 만든다 */
void sxall(vector<WL*>&Lq,int K,size_t cap){ size_t at=0; while(at<Lq.size()){ size_t e=at,tot=0; vector<SXD> D; while(e<Lq.size()){ WL&L=*Lq[e]; size_t m=L.id.size(),z=0; for(u32 x:L.id) z+=boxes[x].n; size_t by=z*sizeof(C)+8*(m+1); if(e>at&&tot+by>cap) break; tot+=by; D.emplace_back(); SXD&d=D.back(); d.o.resize(m+1); z=0; for(size_t i=0;i<m;i++){ d.o[i]=z; z+=boxes[L.id[i]].n; } d.o[m]=z; d.c.resize(z+1); e++; }
  const u32 CH=1u<<15; size_t nc=(boxes.size()+CH-1)/CH; bool srt=true; for(size_t q=at;q<e;q++) srt=srt&&is_sorted(Lq[q]->id.begin(),Lq[q]->id.end()); atomic<size_t> nx{0}; vector<thread> th;
  for(int t=0;t<4;t++) th.emplace_back([&]{ while(true){ size_t c=nx++; if(srt){ if(c>=nc) return; u32 lo=c*CH,hi=min<size_t>(boxes.size(),(c+1)*(size_t)CH); for(size_t q=at;q<e;q++){ const vector<u32>&id=Lq[q]->id; SXD&d=D[q-at]; for(size_t i=lower_bound(id.begin(),id.end(),lo)-id.begin();i<id.size()&&id[i]<hi;i++){ const Box&B=boxes[id[i]]; if(B.n) memcpy(&d.c[d.o[i]],&pool[B.off],B.n*sizeof(C)); } } } else { if(c>=e-at) return; const vector<u32>&id=Lq[at+c]->id; SXD&d=D[c]; for(size_t i=0;i<id.size();i++){ const Box&B=boxes[id[i]]; if(B.n) memcpy(&d.c[d.o[i]],&pool[B.off],B.n*sizeof(C)); } } } }); for(auto&t:th) t.join(); th.clear();
  atomic<size_t> ny{at}; for(int t=0;t<4;t++) th.emplace_back([&]{ while(true){ size_t i=ny++; if(i>=e) return; sxbuild(*Lq[i],K,&D[i-at]); SXD().c.swap(D[i-at].c); } }); for(auto&t:th) t.join(); at=e; } }
unsigned long long sxhash(vector<WL*>&Lq){ unsigned long long h=1469598103934665603ull; auto f=[&](const void*p,size_t n){ const unsigned char*c=(const unsigned char*)p; for(size_t i=0;i<n;i++){ h^=c[i]; h*=1099511628211ull; } }; for(auto*L:Lq){ SXI&X=*L->sx; f(&X.ns,sizeof X.ns); f(&X.nb,sizeof X.nb); f(X.sum.data(),X.sum.size()*4); f(X.su2.data(),X.su2.size()*4); f(X.boff.data(),X.boff.size()*4); f(X.pos.data(),X.pos.size()*4); f(X.gk.data(),X.gk.size()*2); f(X.m.data(),X.m.size()*8); } return h; }'''
s=s[:i]+B+s[k:]
a='atomic<int> nx{0}; vector<thread> th; for(int t=0;t<4;t++) th.emplace_back([&]{ while(true){ int i=nx++; if(i>=(int)Lq.size()) return; sxbuild(*Lq[i],K); } }); for(auto&t:th) t.join(); size_t bl=0;'
r(a,'const char*sm_=getenv("SXMB"); size_t smb=2500; if(sm_) smb=atoll(sm_); else { ifstream mi("/proc/meminfo"); string w_; long v_; while(mi>>w_){ if(w_=="MemAvailable:"){ mi>>v_; smb=max<long>(300,min<long>(2500,v_/1024*35/100)); break; } getline(mi,w_); } } if(smb) sxall(Lq,K,smb<<20); else { '+a.replace(' size_t bl=0;','')+' } size_t bl=0;')
a='printf("X %zu %zu %zu %.1f\\n",Lq.size(),nb,bl,now()-t0);'
r(a,a+' if(getenv("SXH")) printf("H %llx\\n",sxhash(Lq));')
open('lp/coreZ74.cpp','w').write(s)

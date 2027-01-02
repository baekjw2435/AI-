"""mk75.py : coreZ74 에서 coreZ75 를 만든다.
(1) 상자의 위치를 32비트에서 38비트로 넓힌다(칸 17GB 한계 → 48GB). 상자 하나의 크기는 그대로 8바이트.
(2) 처음 실을 때는 큰 목록(1,000개 이상)의 거르개(vb)를 미리 만들지 않는다: 색인이 있는 앞부분은 거르개를 쓰지 않는데, 만드느라 파일을 되풀이해 읽었다. 처음 훑을 때나 색인을 만든 뒤에 뒷부분만 만든다.
(3) 색인 묶음을 최대 4,500MB(남은 메모리의 45%)로"""
s=open('lp/coreZ74.cpp').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('struct Box{u32 off; u16 n; u8 res; u8 dead;};','struct Box{ unsigned long long off:38,n:16,res:2,dead:8; }; static_assert(sizeof(Box)==8,"Box");')
r('static const size_t OWN=4200000000ull;','static const size_t OWN=12000000000ull;')
r('struct WL{ vector<u32> w,id;','int LAZY=1; struct WL{ bool lazy=false,fixd=false; vector<u32> w,id;')
r('void wlpush(WL&L,u32 w,u32 id,int KB=64){ L.w.push_back(w); L.id.push_back(id); size_t n=L.w.size(); if(','''void wlfix(WL&L){ L.lazy=false; L.fixd=true; size_t n=L.w.size(),from=L.sx?min(L.sx->ns,n):0; if(!from){ wlbuild(L,64); return; }
  L.built=n; L.gk.assign(E,255); vector<float> sc(E,0); for(size_t i=n>4000?n-4000:0;i<n;i++){ const Box&B=boxes[L.id[i]]; for(int j=0;j<B.n;j++){ const C&c=pool[B.off+j]; if(c.ub<cap_[c.g]) sc[c.g]+=1-usedRate(c.g); if(c.lb==cap_[c.g]) sc[c.g]+=usedRate(c.g); } } vector<int> o(E); iota(o.begin(),o.end(),0); int K=min(64,E); partial_sort(o.begin(),o.begin()+K,o.end(),[&](int a,int b){return sc[a]>sc[b];}); while(K>0&&sc[o[K-1]]<=0) K--; K=max(K,1); L.K=K; L.pg.assign(o.begin(),o.begin()+K); for(int k=0;k<K;k++) L.gk[o[k]]=k; L.vb.assign(((n-1)/512+1)*K*16,0); for(size_t i=from;i<n;i++) wlbits(L,i); }
void wlpush(WL&L,u32 w,u32 id,int KB=64){ L.w.push_back(w); L.id.push_back(id); size_t n=L.w.size(); if(LAZY&&!L.fixd&&n>=1000){ L.lazy=true; return; } if(''')
r('template<class F> bool wlscan(WL&L,size_t from,F f){ // calls f(i) for possible matches; f returns true to stop\n','template<class F> bool wlscan(WL&L,size_t from,F f){ // calls f(i) for possible matches; f returns true to stop\n  if(L.lazy) wlfix(L);\n')
r('smb=max<long>(300,min<long>(2500,v_/1024*35/100));','smb=max<long>(300,min<long>(4500,v_/1024*45/100));')
r('printf("X %zu %zu %zu %.1f\\n",Lq.size(),nb,bl,now()-t0);','for(int r=0;r<2;r++) for(int y=0;y<S;y++) if(LBS[1][r][y].lazy) wlfix(LBS[1][r][y]); printf("X %zu %zu %zu %.1f\\n",Lq.size(),nb,bl,now()-t0);')
r('p=(C*)m; }\n  void share','p=(C*)m; if(getenv("POOL0")) n=atoll(getenv("POOL0")); /* 시험용: 칸의 먼 쪽부터 채운다 */ }\n  void share')
open('lp/coreZ75.cpp','w').write(s)

// libflt dict syl grp add.txt in.bin out.ok : 상자 묶음의 상자를 모두 axh 규칙으로 검사하고(HOLE 포함), 근거가 무너진 것까지 뺀 표시를 쓴다
#include "../../../audit/a2/axh.hpp"
#include <fstream>
using namespace ax;
int main(int c,char**v){ try{ Checker K; { std::ifstream d(v[1]),s(v[2]),g(v[3]); K.loadBoard(d,s,g); }
  { std::ifstream f(v[4]); int g,lo,hi; char x; while(f>>g>>x>>lo>>x>>hi){ K.lo[g]=lo; if(hi>=0) K.hi[g]=hi; } }
  FILE*f=fopen(v[5],"rb"); u32 n; auto rd=[&](void*p,size_t k){ if(fread(p,1,k,f)!=k) throw Refuse("short"); }; rd(&n,4); std::vector<u16> Y(n); std::vector<u8> R(n); std::vector<u32> nc(n),nk(n); rd(Y.data(),2ull*n); rd(R.data(),n); rd(nc.data(),4ull*n); rd(nk.data(),4ull*n);
  std::vector<int> sy(K.B.S); size_t tc=0,tk=0; for(u32 i=0;i<n;i++){ tc+=nc[i]; tk+=nk[i]; } K.cs.resize(tc); K.ks.resize(tk); static_assert(sizeof(Cond)==4,""); rd(K.cs.data(),4*tc); { std::vector<u32> t(2*tk); rd(t.data(),8*tk); for(size_t i=0;i<tk;i++) K.ks[i]={t[2*i+1],(u16)t[2*i]}; }
  for(auto&q:K.cs) if(q.hi==255) q.hi=K.B.size[q.g]; size_t a=0,b=0; for(u32 i=0;i<n;i++){ if((int)Y[i]==K.rd->hole) throw Refuse("hole box"); K.box.push_back({(u32)a,(u32)b,(u16)nc[i],(u16)nk[i],(u8)Y[i],(u8)(R[i]&1)}); a+=nc[i]; b+=nk[i]; } K.ok.assign(n,1); K.ids.resize(n);
  std::vector<u8> how; K.solve(&how); size_t bad=0; for(u32 i=0;i<n;i++) bad+=!K.ok[i]; printf("hole %d boxes %u bad %zu\n",K.rd->hole,n,bad); std::ofstream o(v[6],std::ios::binary); o.write((char*)K.ok.data(),n); return 0;
}catch(const Refuse&e){ printf("REFUSED %s\n",e.what()); return 3; } }

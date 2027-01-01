// t2.cpp 씨 판수 : sc.hpp 의 고정점 전체를 무작위 작은 게임으로 시험. 뿌리 판의 사실 W(s)/L(s) 를 (1) 그 글자를 지금 받은 것으로, (2) 무작위로 몇 수 둔 뒤 처음 받은 것으로 참값과 견준다
#include "sc.hpp"
int main(int c,char**v){ mt19937 r(atoi(v[1])); long T=atol(v[2]),nf=0,ns=0,bad=0,bad2=0,rob=0,loc=0,bad3=0; for(long t=0;t<T;t++){ Gr G; G.S=3+r()%5; G.E=G.S+r()%(15-G.S); G.to.resize(G.E); G.cap.assign(G.E,1); G.src.resize(G.E); int tot=0; for(int g=0;g<G.E;g++){ G.to[g]=r()%G.S; int a=r()%G.S; G.src[g]={a}; if(r()%8==0){ int b=r()%G.S; if(b!=a) G.src[g].push_back(b); } if(r()%4==0) G.src[g]={G.to[g]}; G.cap[g]=r()%6==0?2:1; tot+=G.cap[g]; } G.fin(); SC s(G); for(int g=0;g<G.E;g++) s.lo[g]=s.hi[g]=G.cap[g]; s.full();
    map<pair<VI,int>,bool> M; function<bool(VI&,int)> win=[&](VI&a,int y)->bool{ auto k=make_pair(a,y); auto it=M.find(k); if(it!=M.end()) return it->second; bool w=false; for(int g:G.out[y]) if(a[g]&&!w){ a[g]--; w=!win(a,G.to[g]); a[g]++; } return M[k]=w; };
    VI a=G.cap; ns+=s.nst;
    for(int y=0;y<G.S;y++) { SC s2(G); s2.lo=s.lo; s2.hi=s.hi; s2.full(y); if(s2.st.v[y]){ loc++; nf+=s2.nnow; if(win(a,y)!=(s2.st.v[y]==1)) if(bad3++<3) printf("지금 어긋남 t%ld y%d\n",t,y); } }
    // (2) 튼튼함: 사실이 있는 글자를 피하지 않고 아무렇게나 두다가, 사실이 있는 글자에 처음 닿으면 견준다
    for(int k=0;k<6;k++){ VI b=G.cap; int y=r()%G.S; while(!s.st.v[y]){ VI o; for(int g:G.out[y]) if(b[g]) o.push_back(g); if(o.empty()) break; int g=o[r()%o.size()]; b[g]--; y=G.to[g]; if(s.st.v[y]){ rob++; if(win(b,y)!=(s.st.v[y]==1)){ if(bad2++<3) printf("튼튼함 어긋남 t%ld y%d\n",t,y); } } } } }
  printf("판 %ld 지금 훔치기 %ld 나중 훔치기 %ld (%ld) | 몇 수 둔 뒤 %ld 어긋남 %ld | 지금만 %ld 어긋남 %ld\n",T,nf,ns,bad,rob,bad2,loc,bad3); }

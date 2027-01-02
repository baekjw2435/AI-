# coreW 에 한쪽 횟수 층을 넣어 coreL 을 만든다. HUB=글자, LT=이기려는 쪽(0 뿌리에서 받은 쪽, 1 뿌리에서 준 쪽), LK=이기려는 쪽이 HUB 를 받을 수 있는 횟수
s=open('/home/user/AI-/.work/research/guopsaem_root/tools/anydict/coreW.cpp').read()
def R(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
R("void mid_(int y,u32 tp,u32 td,V&res,u64 K,int dep){ nodes++;","""int HUB=-1,LT=1,LK=0; int lkL=0; u64 nsoft=0; inline bool lOpp(int dep){ return HUB>=0&&(dep&1)!=LT; } // 이 깊이에서 두는 쪽이 이기려는 쪽의 상대인가
inline u64 lMix(int dep,int k){ return HUB<0?0ull:sm64(0xABCDEF1234ull+(u64)(dep&1)*64+k+(u64)HUB*256+(u64)LT*128); }
struct LKs{ int o; LKs(int dep,int g){ o=lkL; if(lOpp(dep)&&to[g]==HUB) lkL--; } ~LKs(){ lkL=o; } };
void mid_(int y,u32 tp,u32 td,V&res,u64 K,int dep){ nodes++;""")
# 자리 열쇠에 차례와 남은 횟수를 섞는다
R("playS(x.g); int z=to[x.g]; int o=1; x.p=x.d=1; x.k=0; if(z==HOLE) abort(); int b; { Ply p_(dep+1); b=evalPos(z,x.k,o); }","playS(x.g); int z=to[x.g]; int o=1; x.p=x.d=1; x.k=0; if(z==HOLE) abort(); int b; { Ply p_(dep+1); b=evalPos(z,x.k,o); } if(b<0&&x.k) x.k^=lMix(dep+1,lkL-(lOpp(dep)&&z==HUB));")
R("if(!cr&&!x.k){ x.k=keyOf(z);","if(!cr&&!x.k){ x.k=keyOf(z)^lMix(dep+1,lkL-(lOpp(dep)&&z==HUB));")
# 상대 차례이고 남은 횟수가 0 인데 HUB 로 보낼 단어가 있으면 이 층에서는 못 이긴다
R("  while(true){ u32 b1=INF,b2=INF,mx=0; u64 sm=0; int bi=-1,k=0;","  if(lOpp(dep)&&lkL<=0) for(auto&x:c) if(to[x.g]==HUB&&(x.box<0||boxes[x.box].res==0)){ nsoft++; res={0,INF,-2}; put(res,nullptr); return; }\n  bool soft=false;\n  while(true){ u32 b1=INF,b2=INF,mx=0; u64 sm=0; int bi=-1,k=0; soft=false;")
R("if(t){ x.p=t->p; x.d=t->d; if(x.p==0||x.d==0){","if(t){ x.p=t->p; x.d=t->d; if(t->box==-2){ if(lOpp(dep)){ res={0,INF,-2}; put(res,nullptr); return; } soft=true; continue; } if(x.p==0||x.d==0){")
R("mid(to[x.g],INF,INF,r,x.k,dep+1); b=r.box; back(s); inc(x.g); } if(b<0){ res={1,1,-1}; put(res,nullptr); return; }","{ LKs l_(dep,x.g); mid(to[x.g],INF,INF,r,x.k,dep+1); } b=r.box; back(s); inc(x.g); } if(b==-2){ if(lOpp(dep)){ res={0,INF,-2}; put(res,nullptr); return; } soft=true; continue; } if(b<0){ res={1,1,-1}; put(res,nullptr); return; }")
R("if(!k){ inMid=true;","if(!k&&soft){ res={INF,0,-2}; put(res,nullptr); return; } if(!k){ inMid=true;")
R("else mid(z,cp_,cd,r,x.k,dep+1); back(s);","else { LKs l_(dep,x.g); mid(z,cp_,cd,r,x.k,dep+1); } back(s);")
R("x.p=r.p;x.d=r.d;x.box=r.box;","x.p=r.p;x.d=r.d;x.box=r.box==-2?-1:r.box;")
R("R={0,0,b}; if(b>=0) return b;","R={0,0,b}; if(b>=0) return b; lkL=LK; k^=lMix(0,LK);")
R('if(s=="PC") PC=x;','if(s=="PC") PC=x; else if(s=="HUB") HUB=(int)x; else if(s=="LT") LT=(int)x; else if(s=="LK") LK=(int)x;')
R('R.box<0?"?":boxes[R.box].res?"W":"L",(unsigned long long)mism','R.box==-2?"N":R.box<0?"?":boxes[R.box].res?"W":"L",(unsigned long long)mism')

# 빠른 판정: 남은 횟수 0 이면 HUB 로 가는 단어를 가진 글자를 누구에게나 이긴 글자로 친 판(이기려는 쪽에 더 좋은 판)에서도 상대가 이기면 이 층에서는 못 이긴다
R("struct LKs{","""u64 nsl=0,tsl=0; int SL=1; int semiL(int y){ if(!in(Rm,HUB)||in(Wm,HUB)) return 0; tsl++; Save s; sv(s); for(int g:inE[HUB]) if(al[g]) for(int m:src[g]) if(!in(Wm,m)&&!in(Dm,m)){ rowx(m); setb(Wm,m); Jr.push_back({(u32)m,-1}); Qw.push_back(m); } int r=closure(y); back(s); return r; }
struct LKs{""")
R("  vector<Ch> c; struct FR{","  if(SL&&HUB>=0&&lkL<=0){ int r=semiL(y); if(r==(lOpp(dep)?1:2)){ nsl++; if(lOpp(dep)) res={0,INF,-2}; else res={INF,0,-2}; put(res,nullptr); return; } }\n  vector<Ch> c; struct FR{")
R('else if(s=="LK") LK=(int)x;','else if(s=="LK") LK=(int)x; else if(s=="SL") SL=(int)x;')
open('coreL2.cpp','w').write(s)

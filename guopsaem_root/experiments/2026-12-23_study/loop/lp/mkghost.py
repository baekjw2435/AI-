"""core.cpp -> lp/coreG.cpp : 아랫단에서 배운 상자를 되살린 단어 조건만 떼고 '길잡이'로 쓴다(첫 증명수/반증수에만 쓰고 증명에는 쓰지 않는다)."""
s=open('core.cpp').read()
def R(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:80],c); s=s.replace(a,b)
R("// ---------------- learned value guess","""// ---------------- ghosts
vector<WL> GB[2]; vector<int> ghosts; float GW=60,GR=0.97f; u64 ghit=0,gask=0,gconf=0,gok=0,gbad=0;
int gprobe(int r,int y){ WL&L=GB[r][y]; if(L.id.empty()) return -1; int best=-1; wlscan(L,0,[&](size_t i){ u32 id=L.id[i]; int v=viol(boxes[id]); if(v>=0){ L.w[i]=pk(pool[boxes[id].off+v]); return false; } best=id; return true; }); return best; }
int ghost(int y){ if(ghosts.empty()) return -1; gask++; bool l=gprobe(0,y)>=0,w=gprobe(1,y)>=0; if(l&&w){ gconf++; return -1; } if(l||w){ ghit++; return w; } return -1; }
// ---------------- learned value guess""")
R("void prior(int y,int mob,u64 k,u32&p,u32&d){ float r=rate(y);","void prior(int y,int mob,u64 k,u32&p,u32&d){ int gh=ghost(y); if(gh>=0){ float r=gh?GR:1-GR; p=1+(u32)(GW*(1-r)); d=1+(u32)(GW*r); if(noise){ u64 h=sm64(k^seed*0x1234567ull); p+=h%(noise+1); d+=(h>>20)%(noise+1); } return; } float r=rate(y);")
# 새 상자가 생길 때 길잡이가 맞았는지 센다
R("nstore++; useStat();","nstore++; useStat(); if(!ghosts.empty()&&(nstore&15)==0){ int gh=ghost(y); if(gh>=0){ if(gh==res) gok++; else gbad++; } }")
R("    if(q==-30){","""    if(q==-21){ int m=rd(); vector<u8> soft(E,0); while(m--) soft[rd()]=1; for(int id:ghosts){ pin[id]=0; boxes[id].dead=1; boxes[id].n=0; } ghosts.clear(); for(int r=0;r<2;r++) GB[r].assign(S,WL()); if(ghit) {} gok=gbad=ghit=gask=gconf=0; size_t made=0;
      for(int r=0;r<2;r++) for(int y=0;y<S;y++){ vector<u32> ids=LB[r][y].id; for(u32 id:ids){ Box b=boxes[id]; bool hit=false; for(int i=0;i<b.n;i++){ C c=pool[b.off+i]; if(soft[c.g]&&c.ub<cap_[c.g]) hit=true; } if(!hit) continue; Box g; g.off=pool.size(); g.res=r; g.dead=0; for(int i=0;i<b.n;i++){ C c=pool[b.off+i]; if(soft[c.g]){ c.ub=UI; if(!c.lb) continue; } pool.push_back(c); } g.n=pool.size()-g.off; int gi=boxes.size(); boxes.push_back(g); act.push_back(0); pin.push_back(1); KD.push_back({}); BY.push_back(y); ghosts.push_back(gi); wlpush(GB[r][y],g.n?pk(pool[g.off]):0xff000000u,gi); made++; } }
      clearT(); printf("G %zu\\n",made); fflush(stdout); continue; }
    if(q==-22){ printf("g ask %llu hit %llu conf %llu ok %llu bad %llu\\n",(unsigned long long)gask,(unsigned long long)ghit,(unsigned long long)gconf,(unsigned long long)gok,(unsigned long long)gbad); fflush(stdout); continue; }
    if(q==-30){""")
R('if(s=="PC") PC=x;','if(s=="PC") PC=x; else if(s=="GW") GW=x; else if(s=="GR") GR=x;')
open('lp/coreG.cpp','w').write(s)

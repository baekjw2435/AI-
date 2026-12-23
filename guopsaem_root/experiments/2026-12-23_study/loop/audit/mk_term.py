# instrument a copy of vchk2.cpp (hooks only) and make mutants; every replacement must match exactly the stated number of times
import sys
s=open('orig.cpp',encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
mut=sys.argv[1]
# ---- instrumentation
rep('st["move"]++; continue;','st["move"]++; ACC(bp.first,"move"); continue;',2)
rep('else st[how]++; }','else { st[how]++; ACC(bp.first,how.c_str()); } }')
rep('for(auto&bp:B){ const Box&x=bp.second; bounds(x,lo,hi);','for(auto&bp:B){ TRreset(); const Box&x=bp.second; bounds(x,lo,hi);')
rep('st["(odd>1)"]++;','st["(odd>1)"]++,TR.odd3=1;')
rep('how="even";','how="even"; TR.even=1; TR.nl=max(TR.nl,nl); if(z==x.y) TR.eveny=1;')
rep('how="loop";','how="loop"; TR.loop=1; TR.nl=max(TR.nl,nl);')
rep('how="door";','how="door"; TR.door=1; TR.nl=max(TR.nl,nl); if(canplay(dg,x.y)) TR.doory=1; if(canplay(dg,z)) TR.doorself=1;')
rep('if(x.res==0&&lossdone()){ ok=true; break; }','if(x.res==0&&lossdone()){ ok=true; TR.kids=1; break; }')
# ---- mutants
rep('S[z]=n&1?\'V\':\'T\';','S[z]=n&1?\'V\':\'T\'; TR.nl=max(TR.nl,n);')
M={
'none':[],
'tparity':[("S[z]=n&1?'V':'T';","S[z]=n&1?'T':'V';")],
'tpure':[('for(int s:src[g]) if(s!=z&&R[s]) good=false;','')],
'texact':[('if(to[g]!=z||lo[g]!=hi[g]) good=false;','if(to[g]!=z) good=false;')],
'texit':[('if(to[g]!=z||lo[g]!=hi[g]) good=false;','if(to[g]!=z) continue;')],
'nodoors':[('if(z==x.y?doors==0:doors==1){','if(true){'),('if(z==x.y){ if(!doors){','if(z==x.y){ if(true){'),('else if(doors==1){','else if(doors>=1){')],
'door2':[('else if(doors==1){ alive','else if(doors==1||doors==2){ alive')],
'door2even':[('if(z==x.y?doors==0:doors==1){','if(z==x.y?doors==0:doors<=2){')],
'evenAtYdoor1':[('if(z==x.y?doors==0:doors==1){','if(z==x.y?doors<=1:doors==1){')],
'loopYdoor1':[('if(z==x.y){ if(!doors){','if(z==x.y){ if(doors<=1){')],
'doorslo':[('doors+=hi[g];','doors+=max(lo[g],1);')],
'doorfromyfree':[('if(oth){ doors+=hi[g]; dg=g; }','if(oth){ if(z!=x.y||!canplay(g,z)) doors+=hi[g]; dg=g; }')],
'convloop':[('if(oth){ doors+=hi[g]; dg=g; } else if(self)','if(oth&&!self){ doors+=hi[g]; dg=g; } else if(self)')],
'exactoff':[('if(!nl||nlo!=nl) continue;','if(!nl) continue;')],
'evenasodd':[('if(nl%2==0){','if(false){')],
'oddaseven':[('if(nl%2==0){','if(true){')],
'Vlo0':[('if(lo[g]>=1&&S[to[g]]==\'T\') win=true;','if(S[to[g]]==\'T\') win=true;')],
'Tlo':[('alive[g]=hi[g]>0;','alive[g]=lo[g]>0;')],
'movelo0':[('canplay(k.first,x.y)&&lo[k.first]>=1&&','canplay(k.first,x.y)&&hi[k.first]>=1&&')],
'nodec':[('l=max(l,1)-1; h=h-1;',';')],
'dech':[('l=max(l,1)-1; h=h-1;','l=max(l,1); h=h-1;')],
'declo0':[('l=max(l,1)-1; h=h-1;','h=h-1; if(l) l=l;')],
'kidres':[('||b.res!=1-x.res) continue;',') continue;')],
'losslo':[('if(hi[g]&&!goes(g)){ q=false; break; }','if(lo[g]&&!goes(g)){ q=false; break; }')],
'Rfirst':[('for(int g:out[q[i]]) if(alive[g]&&!R[to[g]])','for(int g:out[q[i]]) if(alive[g]&&lo[g]&&!R[to[g]])')],
'dupcond':[('hi[c[0]]=min(hi[c[0]],c[2]);','hi[c[0]]=c[2];')],
'kiddup':[('bool ok=true; for(auto&c:b.c){ int l=','bool ok=true; set<int> sn; for(auto&c:b.c){ if(!sn.insert(c[0]).second) continue; int l=')],
'noprop':[('if(badset.insert(p).second) q.push_back(p); }','; }')],
'querylo':[('if(c[k[0]]<k[1]||(','if((')],
'queryhi':[('||(k[2]>=0&&c[k[0]]>k[2])){',') {')],
'hkid1':[('if(l<bl||h>bh)','if(l<bl||h>bh+1)')],
'evenAnyloops':[("if(!nl||nlo!=nl) continue;","if(!nl||(nlo-nl)%2) continue;")],
'exactfree':[("if(!nl||nlo!=nl) continue;","if(!nl||nlo<1) continue;")],
}
for a,b in M[mut]: rep(a,b)
open(f'chk_{mut}.inc','w',encoding='utf8').write(s)
print(' '.join(M) if mut=='none' else mut)

// own df-pn solver. input: S E root lemma secs maxTT ; each group: k src.. target count
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned __int128 u128; typedef uint8_t u8;
int S,E,ROOT,LEM; double SECS; size_t MAXN;
vector<vector<int>> src,outE,inE; vector<int> to; vector<bool> excl; // excl: group playable from exactly one syllable
vector<vector<u64>> Z1,Z2; vector<u64> X1,X2;
struct K{u64 a,b; bool operator==(const K&o)const{return a==o.a&&b==o.b;}}; struct H{size_t operator()(const K&k)const{return k.a;}};
struct V{unsigned p,d;}; const unsigned INF=1u<<30; unordered_map<K,V,H> T; long long nodes=0; chrono::steady_clock::time_point t0; bool stopf=false;
typedef vector<u8> C;
// canonicalise; returns -1 unknown, 0 receiver loses, 1 wins
int canon(int x,C&c,K&key){
  static vector<int> st,R,OC,DC,LC; static vector<u8> seen,keep;
  while(true){
    seen.assign(S,0); keep.assign(E,0); st.clear(); R.clear(); st.push_back(x); seen[x]=1; OC.assign(S,0);DC.assign(S,0);LC.assign(S,0);
    while(!st.empty()){int y=st.back();st.pop_back();R.push_back(y); for(int g:outE[y]) if(c[g]){keep[g]=1; OC[y]++; if(!seen[to[g]]){seen[to[g]]=1;st.push_back(to[g]);}}}
    for(int g=0;g<E;g++) if(!keep[g]) c[g]=0;
    if(!OC[x]) return 0;
    if(!LEM) break;
    bool ch=false;
    for(int g=0;g<E;g++) if(c[g]){ int y=to[g]; bool at=false,ot=false; for(int s:src[g]) if(seen[s]){ if(s==y) at=true; else ot=true;} if(at&&!ot) LC[y]+=c[g]; else DC[y]+=c[g]; }
    for(int y:R) if(LC[y]>=2){ int r=LC[y]&1; ch=true; for(int g:inE[y]) if(c[g]){ bool at=false,ot=false; for(int s:src[g]) if(seen[s]){ if(s==y) at=true; else ot=true;} if(at&&!ot){ if(r){c[g]=1;r=0;} else c[g]=0; } } }
    if(ch) continue;   // recount after loop-pair cancelling
    if(LC[x]==1&&DC[x]==0) return 1;
    if(LEM>=2){
      for(int y:R){ if(y==x) continue;
        if(LC[y]==1&&DC[y]==1){ for(int g:inE[y]) if(c[g]){ bool at=false,ot=false; for(int s:src[g]) if(seen[s]){ if(s==y) at=true; else ot=true;} if(!(at&&!ot)){c[g]=0;ch=true;} } }   // only door always loses
        else if(OC[y]==0){ // y is lost for its receiver whenever entered
          for(int g:inE[y]) if(keep[g]) for(int z:src[g]) if(seen[z]){ if(z==x) return 1; for(int h:inE[z]) if(c[h]&&h!=g){c[h]=0;ch=true;} } }
      }
      if(ch) continue; }
    break; }
  key.a=X1[x];key.b=X2[x]; for(int g=0;g<E;g++) if(c[g]){key.a^=Z1[g][c[g]];key.b^=Z2[g][c[g]];}
  return -1; }
struct Ch{int g; C c; K k; int st; int mob;};
double el(){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}
void mid(int x,const C&c,const K&k,unsigned tp,unsigned td,V&res){
  nodes++; if((nodes&1023)==0&&(el()>SECS||T.size()>MAXN)) stopf=true;
  vector<Ch> ch; for(int g:outE[x]) if(c[g]){Ch h; h.g=g;h.c=c;h.c[g]--; h.st=canon(to[g],h.c,h.k); if(h.st==0){res={0,INF};T[k]=res;return;} if(h.st==1)continue; h.mob=0; for(int q:outE[to[g]]) h.mob+=h.c[q]>0; ch.push_back(move(h));}
  if(ch.empty()){res={INF,0};T[k]=res;return;}
  while(true){ unsigned long long sum=0; unsigned mn=INF,mn2=INF; int best=-1; unsigned bp=0,bd=0;
    // p(node)=min d(child); d(node)=sum p(child)
    for(int i=0;i<(int)ch.size();i++){ V v; auto it=T.find(ch[i].k); if(it==T.end()) v={(unsigned)1,(unsigned)max(1,ch[i].mob)}; else v=it->second;
      // v.p : proof number that mover-at-child wins ; v.d : disproof
      sum+=v.p; if(v.d<mn||(v.d==mn&&best>=0&&v.p<bp)){mn2=mn;mn=v.d;best=i;bp=v.p;bd=v.d;} else mn2=min(mn2,v.d); }
    // child win(p) is bad for us. our proof = min child d ; our disproof= sum child p
    unsigned P=mn, D=(unsigned)min<unsigned long long>(sum, INF); bool anyInf=false; 
    if(P==0) D=INF; 
    // if all children proven winning for child => p=0 => sum==0 -> D==0
    if(D==0) P=INF;
    res={P,D}; if(P>=tp||D>=td||P==0||D==0||stopf){T[k]=res;return;}
    unsigned cd=min(tp,mn2>=INF?INF:mn2+1+mn2/4); unsigned long long cp=(unsigned long long)td-D+bp; if(cp>INF)cp=INF; V r; mid(to[ch[best].g],ch[best].c,ch[best].k,(unsigned)cp,cd,r); if(stopf){T[k]=res;return;} }
}
int main(){ double a;size_t m; if(!(cin>>S>>E>>ROOT>>LEM>>SECS>>MAXN)) return 1; src.resize(E);to.resize(E);outE.resize(S);inE.resize(S);Z1.resize(E);Z2.resize(E); mt19937_64 rg(12345); C c(E);
  for(int g=0;g<E;g++){int k,n;cin>>k;src[g].resize(k);for(int&s:src[g]){cin>>s;outE[s].push_back(g);} cin>>to[g]>>n;c[g]=n;inE[to[g]].push_back(g); for(int i=0;i<=n;i++){Z1[g].push_back(rg());Z2[g].push_back(rg());}}
  for(int i=0;i<S;i++){X1.push_back(rg());X2.push_back(rg());}
  t0=chrono::steady_clock::now(); K k; int st=canon(ROOT,c,k); if(st>=0){cout<<(st?"W":"L")<<" nodes 0 static\n";return 0;}
  V r; mid(ROOT,c,k,INF,INF,r); cout<<(r.p==0?"W":r.d==0?"L":"?")<<" nodes "<<nodes<<" tt "<<T.size()<<" "<<fixed<<setprecision(1)<<el()<<"s"<<endl; if(r.p==0){cout<<"best"; for(int g:outE[ROOT]) if(c[g]){C d=c;d[g]--;K q;int s=canon(to[g],d,q); if(s==0||(s<0&&T.count(q)&&T[q].d==0)) cout<<" "<<g;} cout<<endl;} }

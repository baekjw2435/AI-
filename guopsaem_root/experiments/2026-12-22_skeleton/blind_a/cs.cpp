#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned u32; typedef bitset<2304> B;
int n,m,st0; vector<string> sn,wn; vector<int> cv,src,tg; vector<vector<int>> O,I,P; vector<B> Ob; vector<int> excl;
vector<u64> zw,zs; B U; u64 H=0;
struct Cert{int x;bool win;bool steal;int w;int ch;vector<pair<int,int>> kids;B R,Q;int nr,nq;};
deque<Cert> C; vector<vector<int>> idx[2];
bool valid(const Cert&c,const B&V){return (c.R&V).none()&&(c.Q&~V).none();}
int maxkeep=14;
int addCert(Cert&&c){c.nr=c.R.count();c.nq=c.Q.count();C.push_back(c);int id=C.size()-1;auto&L=idx[c.win][c.x];
  if(c.nq<=8){for(int j:L)if((C[j].R&~c.R).none()&&(C[j].Q&~c.Q).none())return id;
    L.erase(remove_if(L.begin(),L.end(),[&](int j){return (c.R&~C[j].R).none()&&(c.Q&~C[j].Q).none();}),L.end());
    auto sc=[&](int j){return C[j].nq*12+C[j].nr;};size_t k=0;while(k<L.size()&&sc(L[k])<=sc(id))k++;L.insert(L.begin()+k,id);if((int)L.size()>maxkeep)L.pop_back();}
  return id;}
// static state
int st[300],cntN[300],lpw[300],lpc[300],sid[300],sw[300]; int stealw[2304]; B SR[300],SQ[300]; int qu[300]; int mat[300]; 
int stealCert(int x,int l){B R,Q;R[l]=1;for(int w:I[x])if(w!=l)Q[w]=1;
  for(int j:idx[1][x])if(C[j].steal)return j; Cert c;c.x=x;c.win=true;c.steal=true;c.w=l;c.ch=-1;c.R=R;c.Q=Q;return addCert(move(c));}
bool stealable(int x,int&l,int&nin){int k=0;l=-1;nin=0;for(int w:I[x])if(!U[w]){ bool lp=false; if(src[w]==x||cv[x]==src[w])lp=true; if(lp){k++;l=w;}else nin++;}
  return k==1&&excl[l]&&l>=0;}
static vector<int> stealTouched;
void finishL(int x,int&qt,bool&ok){ // all nonloop unused words resolved W
  B R,Q=Ob[x]&U; ok=true;
  for(int w:O[x])if(!U[w]&&tg[w]!=x){ if(stealw[w]>=0){const Cert&c=C[stealw[w]];R|=c.R;B q=c.Q;q[w]=0;Q|=q;}
     else{int y=tg[w];R|=SR[y];B q=SQ[y];q[w]=0;Q|=q;}}
  if(lpc[x]==0){st[x]=1;SR[x]=R;SQ[x]=Q;sw[x]=-1;qu[qt++]=x;}
  else if(lpc[x]==1&&!R[lpw[x]]){st[x]=2;R[lpw[x]]=1;SR[x]=R;Q[lpw[x]]=0;SQ[x]=Q;sw[x]=lpw[x];qu[qt++]=x;}
}
void stat(){
  int qh=0,qt=0;bool ok; for(int w:stealTouched)stealw[w]=-1;stealTouched.clear();
  for(int x=0;x<n;x++){st[x]=0;sid[x]=-1;mat[x]=-1;int c=0,l=0;for(int w:O[x])if(!U[w]){if(tg[w]==x){l++;lpw[x]=w;}else c++;}cntN[x]=c;lpc[x]=l;}
  for(int x=0;x<n;x++){int l,k;if(lpc[x]==1&&stealable(x,l,k)&&k==1){for(int w:I[x])if(w!=l&&!U[w]){stealw[w]=stealCert(x,l);stealTouched.push_back(w);}}}
  for(int x=0;x<n;x++){for(int t=0;t<2&&!st[x];t++)for(int j:idx[t][x])if(!C[j].steal&&valid(C[j],U)){st[x]=t+1;sid[x]=j;SR[x]=C[j].R;SQ[x]=C[j].Q;qu[qt++]=x;break;}}
  // steal words count as resolved
  for(int w:stealTouched)for(int p:P[src[w]])cntN[p]--;
  for(int x=0;x<n;x++)if(!st[x]&&cntN[x]==0)finishL(x,qt,ok);
  while(qh<qt){int y=qu[qh++];
    for(int w:I[y])if(!U[w]&&stealw[w]<0&&!SR[y][w]){
      if(st[y]==1){for(int p:P[src[w]])if(!st[p]){st[p]=2;sw[p]=w;SR[p]=SR[y];SR[p][w]=1;SQ[p]=SQ[y];SQ[p][w]=0;qu[qt++]=p;}}
      else for(int p:P[src[w]])if(p!=y&&!st[p]){if(--cntN[p]==0)finishL(p,qt,ok);}}
  }
}
int materialize(int x){ if(sid[x]>=0)return sid[x]; if(mat[x]>=0)return mat[x];
  Cert c;c.x=x;c.win=st[x]==2;c.steal=false;c.w=-1;c.ch=-1;c.R=SR[x];c.Q=SQ[x];
  auto kids=[&](vector<pair<int,int>>&k){for(int w:O[x])if(!U[w]&&tg[w]!=x)k.push_back({w,stealw[w]>=0?stealw[w]:materialize(tg[w])});};
  if(c.win&&tg[sw[x]]==x){Cert d;d.x=x;d.win=false;d.steal=false;d.w=-1;d.ch=-1;d.R=SR[x];d.R[sw[x]]=0;d.Q=SQ[x];d.Q[sw[x]]=1;kids(d.kids);int id=addCert(move(d));c.w=sw[x];c.ch=id;}
  else if(c.win){c.w=sw[x];c.ch=materialize(tg[sw[x]]);}
  else kids(c.kids);
  return mat[x]=addCert(move(c));}
// cert for word w from cur at state U (valid at U+w): want=0 child L, 1 child W
int wordCert(int w,int want){int y=tg[w]; if(want&&stealw[w]>=0)return stealw[w]; for(int j:idx[want][y]){const Cert&c=C[j];if(c.R[w])continue;U[w]=1;bool v=valid(c,U);U[w]=0;if(v)return j;} return -1;}
unordered_map<u64,int> proven; // state key -> cert
struct E{u64 k;u32 pn,dn;}; vector<E> tt; u64 mask; const u32 INF=1000000000;
E* look(u64 k){E*e=&tt[k&mask];for(int i=0;i<4;i++)if(e[i].k==k)return &e[i];return nullptr;}
void store(u64 k,u32 p,u32 d){E*e=&tt[k&mask];int b=0;u32 bs=~0u;for(int i=0;i<4;i++){if(e[i].k==k||!e[i].k){b=i;break;}u32 s=e[i].pn+e[i].dn;if(s<bs){bs=s;b=i;}}e[b]={k,p,d};}
long nodes=0; clock_t T0; double TL; bool stop_=false;
double el(){return double(clock()-T0)/CLOCKS_PER_SEC;}
// try to prove current state; returns cert id or -1.  children certs in kid[]
int tryProve(int x,vector<int>*und){
  u64 k=H^zs[x]; auto it=proven.find(k); if(it!=proven.end())return it->second;
  int l,ni; if(stealable(x,l,ni)&&ni==0){int id=stealCert(x,l);if(valid(C[id],U)){proven[k]=id;return id;}}
  stat(); if(st[x]){int id=materialize(x);proven[k]=id;return id;}
  vector<pair<int,int>> kids; bool all=true;
  for(int w:O[x])if(!U[w]){ int y=tg[w]; int id=-1; auto p=proven.find((H^zw[w])^zs[y]); if(p!=proven.end())id=p->second; 
     if(id<0)id=wordCert(w,0); if(id<0)id=wordCert(w,1);
     if(id<0&&y!=x&&st[y]&&!SR[y][w])id=materialize(y);
     if(id>=0&&!C[id].win){Cert c;c.x=x;c.win=true;c.steal=false;c.w=w;c.ch=id;c.R=C[id].R;c.R[w]=1;c.Q=C[id].Q;c.Q[w]=0;int r=addCert(move(c));proven[k]=r;return r;}
     if(id<0){all=false;if(und)und->push_back(w);} else kids.push_back({w,id});}
  if(all){Cert c;c.x=x;c.win=false;c.steal=false;c.w=-1;c.ch=-1;c.Q=Ob[x]&U;for(auto&p:kids){c.R|=C[p.second].R;B q=C[p.second].Q;q[p.first]=0;c.Q|=q;}c.kids=kids;int r=addCert(move(c));proven[k]=r;return r;}
  return -1;}
void mid(int x,u32 phi,u32 del,u32&rp,u32&rd){
  nodes++; if(el()>TL||C.size()>900000)stop_=true;
  u64 k=H^zs[x]; vector<int> cs; int id=tryProve(x,&cs);
  if(id>=0){if(C[id].win){rp=0;rd=INF;}else{rp=INF;rd=0;}return;}
  while(true){
    u32 bd=INF,b2=INF;u64 sp=0;int bi=-1;u32 bphi=0;bool pr=false;
    for(size_t i=0;i<cs.size();i++){int w=cs[i];E*e=look((H^zw[w])^zs[tg[w]]);u32 p=1,d=1;if(e){p=e->pn;d=e->dn;}
      else {d=1; int c=0;for(int v:O[tg[w]])if(!U[v])c++; d=1+c/3;}
      sp+=p;if(d<bd){b2=bd;bd=d;bi=i;bphi=p;}else if(d<b2)b2=d;}
    if(sp>INF/2)sp=INF/2;
    if(bd>=phi||sp>=del||stop_){rp=bd;rd=sp;store(k,rp,rd);return;}
    u32 cphi=(u32)min<u64>(INF,(u64)del-sp+bphi),cdel=min(phi,(u32)min<u64>(INF,(u64)b2+1+b2/8));
    int w=cs[bi];U[w]=1;H^=zw[w];u32 a,b;mid(tg[w],cphi,cdel,a,b);U[w]=0;H^=zw[w];
    if(stop_){rp=bd;rd=sp;return;}
    if(a==0||b==0){ cs.clear(); id=tryProve(x,&cs); if(id>=0){if(C[id].win){rp=0;rd=INF;}else{rp=INF;rd=0;}return;} }
  }
}
int solve(int x,double tl){nodes=0;stop_=false;TL=tl;T0=clock();u32 p=1,d=1;while(!stop_&&p&&d)mid(x,INF,INF,p,d);
  return p==0?2:d==0?1:0;}
int dagsize(int id,set<int>&s){if(!s.insert(id).second)return 0;if(C[id].ch>=0)dagsize(C[id].ch,s);for(auto&p:C[id].kids)dagsize(p.second,s);return s.size();}
void dump(int id,ostream&o){set<int> s;dagsize(id,s);for(int i:s){auto&c=C[i];o<<i<<" "<<sn[c.x]<<" "<<(c.win?"W":"L")<<" "<<(c.steal?"steal":"-")<<" "<<(c.w>=0?wn[c.w]:"-")<<" "<<c.ch<<" K";for(auto&p:c.kids)o<<" "<<wn[p.first]<<":"<<p.second;o<<" R";for(int w=0;w<m;w++)if(c.R[w])o<<" "<<wn[w];o<<" Q";for(int w=0;w<m;w++)if(c.Q[w])o<<" "<<wn[w];o<<"\n";}}
int main(int ac,char**v){ifstream f(v[1]);double tnode=atof(v[2]);int rounds=atoi(v[3]);double tmove=atof(v[4]);
 f>>n>>m>>st0;sn.resize(n);cv.resize(n);for(int i=0;i<n;i++)f>>sn[i]>>cv[i];wn.resize(m);src.resize(m);tg.resize(m);O.resize(n);I.resize(n);P.resize(n);Ob.resize(n);excl.assign(m,1);
 for(int i=0;i<n;i++)P[i].push_back(i);for(int i=0;i<n;i++)if(cv[i]>=0)P[cv[i]].push_back(i);
 mt19937_64 r(7);for(int i=0;i<m;i++){f>>wn[i]>>src[i]>>tg[i];I[tg[i]].push_back(i);zw.push_back(r());for(int p:P[src[i]]){O[p].push_back(i);Ob[p][i]=1;}}
 for(int i=0;i<m;i++)for(int p:P[src[i]])if(p!=tg[i])excl[i]=0;
 for(int i=0;i<n;i++)zs.push_back(r());idx[0].resize(n);idx[1].resize(n);memset(stealw,-1,sizeof stealw);
 tt.assign((1<<21)+8,{0,0,0});mask=(1<<21)-1;
 vector<int> val(n,0);
 for(int rd=0;rd<rounds;rd++){int nw=0,nl=0;clock_t a=clock();for(int x=0;x<n;x++)if(!val[x]){U.reset();H=0;val[x]=solve(x,tnode*(1<<rd));}
   for(int x=0;x<n;x++){nw+=val[x]==2;nl+=val[x]==1;}cerr<<"round "<<rd<<" fresh W "<<nw<<" L "<<nl<<" of "<<n<<" certs "<<C.size()<<" t "<<double(clock()-a)/CLOCKS_PER_SEC<<endl;}
 for(int t=1;t<3;t++){cout<<(t==1?"L:":"W:");for(int x=0;x<n;x++)if(val[x]==t)cout<<sn[x];cout<<endl;}
 cout<<"?:";for(int x=0;x<n;x++)if(!val[x])cout<<sn[x];cout<<endl;
 if(ac>6&&string(v[5])=="pos"){for(int a=6;a<ac;a++){string q=v[a],t;stringstream ss(q);getline(ss,t,':');int x=find(sn.begin(),sn.end(),t)-sn.begin();U.reset();H=0;
   while(getline(ss,t,',')){int w=find(wn.begin(),wn.end(),t)-wn.begin();if(w==m){cerr<<"no word "<<t<<endl;continue;}U[w]=1;H^=zw[w];}
   B U0=U;u64 H0=H;int r=solve(x,tmove);cout<<q<<" -> "<<(r==2?"MOVER WINS":r==1?"MOVER LOSES":"unknown")<<" nodes "<<nodes;
   if(r){int id=proven[H0^zs[x]];set<int> s;cout<<" dag "<<dagsize(id,s)<<" R="<<C[id].nr<<" Q="<<C[id].nq;ofstream o("pos_"+to_string(a-5)+".txt");o<<q<<" root "<<id<<"\n";dump(id,o);}cout<<" t "<<el()<<endl;} return 0;}
 for(int w:O[st0]){U.reset();U[w]=1;H=zw[w];int q=solve(tg[w],tmove);cout<<wn[w]<<" -> "<<(q==2?"LOSES (mover at "+sn[tg[w]]+" wins)":q==1?"WINS":"unknown");
   if(q){int id=proven[H^zs[tg[w]]];set<int> s;cout<<" cert "<<id<<" dag "<<dagsize(id,s)<<" |R|="<<C[id].nr<<" |Q|="<<C[id].nq;ofstream o("proof_"+wn[w]+".txt");dump(id,o);}
   cout<<" nodes "<<nodes<<endl;}
 if(ac>5){for(int x=0;x<n;x++)if(val[x]){U.reset();H=0;ofstream o("node_"+sn[x]+".txt");dump(proven[zs[x]],o);}}
}

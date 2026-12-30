"""nbase.py : 증명(.ck)을 numpy 배열로 읽는다(2백만 상자에 몇 초, 메모리 작음). N(y,r,ptr,kg,kn,par,pg,dep,root,topo)"""
import ctypes,os,subprocess,sys
import numpy as np
SRC='''
#include <bits/stdc++.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
using namespace std; typedef int32_t i32;
extern "C" int nb_load(const char*fn,i32*n_,i32*e_,i32**Y,i32**R,i32**P,i32**KG,i32**KN,i32**PAR,i32**PG,i32**DEP,i32**TOPO,i32*root){
 int fd=open(fn,O_RDONLY); if(fd<0) return 1; struct stat sb; fstat(fd,&sb); const char*d=(const char*)mmap(0,sb.st_size,PROT_READ,MAP_PRIVATE,fd,0); if(d==MAP_FAILED) return 2; auto I=[&](size_t p){ i32 v; memcpy(&v,d+p,4); return v; };
 int m=I(0); int rt=I(8); size_t p=4+8*(size_t)m; int n=I(p); p+=4; vector<i32> id(n); *Y=(i32*)malloc(4*(size_t)n); *R=(i32*)malloc(4*(size_t)n); *P=(i32*)malloc(4*((size_t)n+1)); vector<i32> kg,kn; int mx=0; (*P)[0]=0;
 for(int i=0;i<n;i++){ id[i]=I(p); mx=max(mx,id[i]); (*Y)[i]=I(p+4); (*R)[i]=I(p+8); int k=I(p+12); p+=16+4*(size_t)k; int q=I(p); p+=4; for(int j=0;j<q;j++){ int g=I(p),z=I(p+4); p+=8; if(g>=0&&z>=0){ kg.push_back(g); kn.push_back(z); } } (*P)[i+1]=kg.size(); }
 vector<i32> ix(mx+1,-1); for(int i=0;i<n;i++) ix[id[i]]=i; for(size_t j=0;j<kn.size();j++) kn[j]=kn[j]<=mx?ix[kn[j]]:-1;
 for(auto z:kn) if(z<0) return 3; *KG=(i32*)malloc(4*kg.size()+4); *KN=(i32*)malloc(4*kn.size()+4); memcpy(*KG,kg.data(),4*kg.size()); memcpy(*KN,kn.data(),4*kn.size());
 *PAR=(i32*)malloc(4*(size_t)n); *PG=(i32*)malloc(4*(size_t)n); *DEP=(i32*)malloc(4*(size_t)n); *TOPO=(i32*)malloc(4*(size_t)n); fill(*PAR,*PAR+n,-2); int r=ix[rt]; vector<i32> q{r}; (*PAR)[r]=-1; (*PG)[r]=-1; (*DEP)[r]=0; for(size_t h=0;h<q.size();h++){ int v=q[h]; for(int j=(*P)[v];j<(*P)[v+1];j++){ int z=kn[j]; if((*PAR)[z]==-2){ (*PAR)[z]=v; (*PG)[z]=kg[j]; (*DEP)[z]=(*DEP)[v]+1; q.push_back(z); } } }
 // 후위 순서(자식이 먼저)
 vector<char> c(n,0); vector<pair<i32,i32>> st{{r,(*P)[r]}}; c[r]=1; int t=0; while(!st.empty()){ auto&s=st.back(); if(s.second<(*P)[s.first+1]){ int z=kn[s.second++]; if(!c[z]){ c[z]=1; st.push_back({z,(*P)[z]}); } } else { (*TOPO)[t++]=s.first; st.pop_back(); } } for(;t<n;t++) (*TOPO)[t]=-1;
 *n_=n; *e_=kg.size(); *root=r; munmap((void*)d,sb.st_size); return 0; }
extern "C" int nb_free(const char*fn,int n,int nl,const i32*lv,const i32*cap,int8_t*out){ int fd=open(fn,O_RDONLY); struct stat sb; fstat(fd,&sb); const char*d=(const char*)mmap(0,sb.st_size,PROT_READ,MAP_PRIVATE,fd,0); auto I=[&](size_t p){ i32 v; memcpy(&v,d+p,4); return v; }; int m=I(0); size_t p=4+8*(size_t)m+4; vector<char> in(65536,0); for(int i=0;i<nl;i++) in[lv[i]]=1;
 for(int i=0;i<n;i++){ int k=I(p+12); p+=16; int f=1; for(int j=0;j<k;j++){ uint32_t c=I(p+4*(size_t)j); int g=c&0xffff; if(in[g]&&((c>>16&255)>0||(int)(c>>24)<cap[g])){ f=0; break; } } out[i]=f; p+=4*(size_t)k; int q=I(p); p+=4+8*(size_t)q; } munmap((void*)d,sb.st_size); return 0; }
// 실제로 낼 수 있는 단어로만 가는 길을 다시 잡는다. av: 뿌리에서 묶음마다 남은 개수. 낼 수 없는 가지는 지운다(kn=-1)
extern "C" int nb_legal(int n,int root,const i32*P,const i32*KG,i32*KN,const i32*av,int E,i32*PAR,i32*PG,i32*DEP,i32*TOPO){ fill(PAR,PAR+n,-2); PAR[root]=-1; PG[root]=-1; DEP[root]=0; vector<i32> q{root},c(av,av+E),st; for(size_t h=0;h<q.size();h++){ int v=q[h]; st.clear(); for(int x=v;PAR[x]>=0;x=PAR[x]) st.push_back(PG[x]); for(int g:st) c[g]--; for(int j=P[v];j<P[v+1];j++){ int g=KG[j],z=KN[j]; if(c[g]<=0){ KN[j]=-1; continue; } if(PAR[z]==-2){ PAR[z]=v; PG[z]=g; DEP[z]=DEP[v]+1; q.push_back(z); } } for(int g:st) c[g]++; }
 vector<char> s(n,0); vector<pair<i32,i32>> t{{root,P[root]}}; s[root]=1; int k=0; while(!t.empty()){ auto&a=t.back(); if(a.second<P[a.first+1]){ int z=KN[a.second++]; if(z>=0&&!s[z]){ s[z]=1; t.push_back({z,P[z]}); } } else { TOPO[k++]=a.first; t.pop_back(); } } int m=k; for(;k<n;k++) TOPO[k]=-1; return m; }
'''
def lib():
    so='lp/libnb_.bin'; c='lp/nbase.cpp'
    if not os.path.exists(so) or not os.path.exists(c) or open(c).read()!=SRC: open(c,'w').write(SRC); subprocess.run(['g++','-O2','-march=native','-std=c++17','-shared','-fPIC','-o',so,c],check=True)
    return ctypes.CDLL(os.path.abspath(so))
class N: pass
def load(fn):
    L=lib(); I=ctypes.c_int32; P=ctypes.POINTER(I); n,e,root=I(),I(),I(); a=[P() for _ in range(9)]; r=L.nb_load(fn.encode(),ctypes.byref(n),ctypes.byref(e),*[ctypes.byref(x) for x in a],ctypes.byref(root)); assert r==0,(fn,r)
    o=N(); o.n=n.value; o.root=root.value
    for nm,x,k in zip(('y','r','ptr','kg','kn','par','pg','dep','topo'),a,(o.n,o.n,o.n+1,e.value,e.value,o.n,o.n,o.n,o.n)): setattr(o,nm,np.ctypeslib.as_array(x,shape=(k,)).copy())
    return o
def legal(o,av):
    """av: 뿌리에서 묶음마다 남은 개수(막은 것과 쓴 것을 뺀 값). 길과 가지를 실제로 낼 수 있는 것만으로 고친다"""
    I=ctypes.c_int32; P=ctypes.POINTER(I); av=np.array(av,np.int32); f=lambda a:a.ctypes.data_as(P); o.kn=o.kn.copy(); m=lib().nb_legal(o.n,o.root,f(o.ptr),f(o.kg),f(o.kn),f(av),len(av),f(o.par),f(o.pg),f(o.dep),f(o.topo))
    k=o.kn>=0; c=np.concatenate([[0],np.cumsum(k)]).astype(np.int32); o.ptr=c[o.ptr]; o.kn=o.kn[k].copy(); o.kg=o.kg[k].copy(); return m
def free(fn,n,lv,cap):
    """되살릴 묶음 lv 에 기대지 않는(그대로 쓸 수 있는) 상자면 1"""
    a=np.zeros(n,np.int8); l=np.array(lv,np.int32); c=np.array(cap,np.int32); P=ctypes.POINTER(ctypes.c_int32); lib().nb_free(fn.encode(),n,len(l),l.ctypes.data_as(P),c.ctypes.data_as(P),a.ctypes.data_as(ctypes.POINTER(ctypes.c_int8))); return a
def path(o,x):
    r=[]
    while o.par[x]>=0: r.append(int(o.pg[x])); x=o.par[x]
    return r[::-1]
if __name__=='__main__':
    import time; t=time.time(); o=load(sys.argv[1]); print(o.n,'뿌리',o.root,'닿는 것',int((o.par>-2).sum()),'깊이',int(o.dep[o.par>-2].max()),f'{time.time()-t:.1f}초')

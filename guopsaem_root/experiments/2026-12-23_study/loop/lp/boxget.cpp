// boxget 저장본 : 표준입력으로 상자 번호들을 받아 "번호 글자 승패 n g lb ub ..." 를 적는다
#include <cstdio>
#include <vector>
#include <unordered_set>
#include <cstring>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
using namespace std; int main(int c,char**v){ int fd=open(v[1],O_RDONLY); struct stat s; fstat(fd,&s); const char*d=(const char*)mmap(0,s.st_size,PROT_READ,MAP_PRIVATE,fd,0); madvise((void*)d,s.st_size,MADV_SEQUENTIAL); auto I=[&](size_t p){ int x; memcpy(&x,d+p,4); return x; }; unordered_set<int> w; int x; while(scanf("%d",&x)==1) w.insert(x); size_t p=4+8*(size_t)I(0); int n=I(p); p+=4; for(int i=0;i<n;i++){ int id=I(p),y=I(p+4),r=I(p+8),k=I(p+12); p+=16; if(w.count(id)){ printf("%d %d %d %d",id,y,r,k); for(int j=0;j<k;j++){ const unsigned char*q=(const unsigned char*)d+p+4*j; printf(" %d %d %d",q[0]|q[1]<<8,q[2],q[3]); } puts(""); } p+=4*(size_t)k; int m=I(p); p+=4+8*(size_t)m; } }

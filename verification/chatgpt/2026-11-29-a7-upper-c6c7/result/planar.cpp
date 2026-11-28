// Shared exhaustive planar-pattern generator. Bit r*n+c represents (r,c).
// ban[a][b] contains every other grid point collinear with a,b.
// rec visits each row once, with deficit d relative to two points per row.
#include <array>
#include <vector>
#include <iostream>
#include <cstdint>
#include <chrono>
#include <algorithm>
using U=uint64_t;
int n,D; U ban[49][49]; std::vector<U> patterns[15]; unsigned long long nodes=0;
void rec(int r,int d,U chosen,U blocked){
 ++nodes;
 if(r==n){patterns[d].push_back(chosen);return;}
 U avail=(((U(1)<<n)-1)<<(r*n))&~blocked;
 if(d+2<=D) rec(r+1,d+2,chosen,blocked);
 while(avail){int p=__builtin_ctzll(avail);avail&=avail-1;U bp=blocked;for(U s=chosen;s;s&=s-1)bp|=ban[p][__builtin_ctzll(s)];
 if(d+1<=D)rec(r+1,d+1,chosen|(U(1)<<p),bp);
 for(U a=avail&~bp;a;a&=a-1){int q=__builtin_ctzll(a);U bq=bp|ban[p][q];for(U s=chosen;s;s&=s-1)bq|=ban[q][__builtin_ctzll(s)];rec(r+1,d,chosen|(U(1)<<p)|(U(1)<<q),bq);}
 }
}
void generate(int nn,int dd){n=nn;D=dd;for(auto &p:patterns)p.clear();nodes=0;for(int a=0;a<n*n;a++)for(int b=0;b<n*n;b++){ban[a][b]=0;if(a==b)continue;for(int c=0;c<n*n;c++)if(c!=a&&c!=b&&(b/n-a/n)*(c%n-a%n)==(b%n-a%n)*(c/n-a/n))ban[a][b]|=U(1)<<c;}rec(0,0,0,0);}

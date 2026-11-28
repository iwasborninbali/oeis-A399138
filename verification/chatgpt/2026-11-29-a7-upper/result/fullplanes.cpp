// Exhaustive full-plane compatibility relaxation. No symmetry reduction.
#include "planar.cpp"
#include <bitset>
#include <cassert>
#include <numeric>
using B=std::bitset<256>;
B compat[21][21][256]; B all; int P; unsigned long long searchnodes=0, cases=0; std::vector<int> active;
int rowmask(int i,int p,int j){int a=i/n,b=j/n;int coord[3]={};coord[a]=i%n;coord[b]=j%n;int free=3-a-b,mask=0;int axes[2],k=0;for(int t=0;t<3;t++)if(t!=a)axes[k++]=t;for(int v=0;v<n;v++){coord[free]=v;int bit=coord[axes[0]]*n+coord[axes[1]];if((patterns[0][p]>>bit)&1)mask|=1<<v;}return mask;}
void prepare(){P=patterns[0].size();assert(P<=256);all.reset();for(int p=0;p<P;p++)all.set(p);for(int i=0;i<3*n;i++)for(int j=0;j<3*n;j++)if(i/n!=j/n)for(int p=0;p<P;p++)for(int q=0;q<P;q++)if(rowmask(i,p,j)==rowmask(j,q,i))compat[i][j][p].set(q);}
using Domains=std::array<B,21>;
bool dfs(Domains dom){++searchnodes;bool changed=true;while(changed){changed=false;for(int i:active)for(int j:active)if(i/n!=j/n){B support;for(int p=0;p<P;p++)if(dom[i][p])support|=compat[i][j][p];B next=dom[j]&support;if(next.none())return false;if(next!=dom[j]){dom[j]=next;changed=true;}}}
 int best=-1;size_t m=257;for(int i:active)if(dom[i].count()>1&&dom[i].count()<m){best=i;m=dom[i].count();}if(best==-1)return true;for(int p=0;p<P;p++)if(dom[best][p]){Domains nd=dom;nd[best].reset();nd[best].set(p);if(dfs(nd))return true;}return false;}
int main(int argc,char**argv){int nn=atoi(argv[1]),d=atoi(argv[2]),axes=atoi(argv[3]);generate(nn,0);prepare();std::vector<int> masks;for(int m=0;m<(1<<n);m++)if(__builtin_popcount((unsigned)m)==n-d)masks.push_back(m);std::cout<<"n="<<n<<" deficit="<<d<<" axes="<<axes<<" full_patterns="<<P<<" planar_nodes="<<nodes<<std::endl;for(int a:masks)for(int b:masks)for(int c:(axes==3?masks:std::vector<int>{0})){// axes may be permuted and reflected, but here no reduction
 active.clear();for(int i=0;i<n;i++){if(a>>i&1)active.push_back(i);if(b>>i&1)active.push_back(n+i);if(c>>i&1)active.push_back(2*n+i);}Domains dom;for(int i:active)dom[i]=all;++cases;if(dfs(dom)){std::cout<<"RELAXATION SAT cases="<<cases<<" nodes="<<searchnodes<<" masks="<<a<<","<<b<<","<<c<<std::endl;return 2;}}std::cout<<"EXHAUSTED cases="<<cases<<" nodes="<<searchnodes<<std::endl;}

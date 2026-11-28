// Exact layer assembly for the small negative and positive controls.
#include "planar.cpp"
#include <cassert>
#include <fstream>
#include <numeric>
U bad[125][125][5]; U chosen[5]; int target, deficit[5], order[5]; unsigned long long visits=0, profiles=0;
bool collinear(int a,int b,int c){int ax=a/(n*n),ay=a/n%n,az=a%n,bx=b/(n*n),by=b/n%n,bz=b%n,cx=c/(n*n),cy=c/n%n,cz=c%n;return (bx-ax)*(cy-ay)==(by-ay)*(cx-ax)&&(bx-ax)*(cz-az)==(bz-az)*(cx-ax)&&(by-ay)*(cz-az)==(bz-az)*(cy-ay);}
void prepare_bad(){for(int a=0;a<n*n*n;a++)for(int b=0;b<n*n*n;b++)if(a/(n*n)!=b/(n*n))for(int c=0;c<n*n*n;c++)if(c/(n*n)!=a/(n*n)&&c/(n*n)!=b/(n*n)&&collinear(a,b,c))bad[a][b][c/(n*n)]|=U(1)<<(c%(n*n));}
bool search(int depth,std::array<U,5> blocked){++visits;if(depth>=n)return true;assert(depth<5);int x=order[depth];for(U pat:patterns[deficit[x]])if(!(pat&blocked[x])){chosen[x]=pat;auto next=blocked;for(int j=0;j<depth&&j<5;j++){int y=order[j];for(U a=pat;a;a&=a-1)for(U b=chosen[y];b;b&=b-1){int pa=x*n*n+__builtin_ctzll(a),pb=y*n*n+__builtin_ctzll(b);for(int k=depth+1;k<n&&k<5;k++)next[order[k]]|=bad[pa][pb][order[k]];}}if(search(depth+1,next))return true;}return false;}
bool distribute(int x,int left){if(x==n){if(left)return false;++profiles;std::iota(order,order+n,0);std::stable_sort(order,order+n,[](int a,int b){return patterns[deficit[a]].size()<patterns[deficit[b]].size();});return search(0,{});}for(int d=0;d<=std::min(left,2*n);d++){deficit[x]=d;if(distribute(x+1,left-d))return true;}return false;}
int main(int argc,char**argv){int nn=atoi(argv[1]);target=atoi(argv[2]);assert(nn>=3&&nn<=4);int d=2*nn*nn-target;generate(nn,std::min(d,2*nn));prepare_bad();bool found=distribute(0,d);std::cout<<"n="<<n<<" target="<<target<<" "<<(found?"SAT":"EXHAUSTED")<<" profiles="<<profiles<<" search_nodes="<<visits<<" planar_nodes="<<nodes<<"\n";if(found){std::ofstream f(argv[3]);for(int x=0;x<n;x++)for(U s=chosen[x];s;s&=s-1){int p=__builtin_ctzll(s);f<<x<<" "<<p/n<<" "<<p%n<<"\n";}}}

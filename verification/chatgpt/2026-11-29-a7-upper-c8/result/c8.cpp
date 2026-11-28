// Independent C8 refinement. The planar generator is the reviewed C1-C7 code.
#include "planar.cpp"
#include <bitset>
#include <cassert>
#include <numeric>
#include <fstream>
#include <string>
#include <stdexcept>
using G=std::bitset<343>; using V=std::vector<uint16_t>;
struct Pattern {U mask; uint8_t deficit; std::array<uint8_t,14> line;};
std::vector<Pattern> pp; V allp,fullp,near1;
int N,K,r; G universe,third[343][343],pm[21]; int pix[21][49],loc[21][343];
std::vector<G> axislines[3]; int crossidx[21][21];
uint64_t nodes8=0,geom=0,cap=0,arc=0,gnodes8=0,leaf=0,activations=0,splitnear=0;
std::array<int,3> coord8(int p){return {p/(n*n),p/n%n,p%n};}
int id8(std::array<int,3> a){return (a[0]*n+a[1])*n+a[2];}
bool col8(int a,int b,int c){auto x=coord8(a),y=coord8(b),z=coord8(c);int u[3],v[3];for(int i=0;i<3;i++){u[i]=y[i]-x[i];v[i]=z[i]-x[i];}return u[0]*v[1]==u[1]*v[0]&&u[0]*v[2]==u[2]*v[0]&&u[1]*v[2]==u[2]*v[1];}
void prepare8(int nn){generate(nn,1);N=n*n*n;r=std::max(0,n-(2*n*n-K)/2);int lm[128],l=0;for(int m=0;m<(1<<n);m++)if(__builtin_popcount((unsigned)m)<=2)lm[m]=l++;
 for(int d=0;d<=1;d++)for(U p:patterns[d]){Pattern t{};t.mask=p;t.deficit=d;for(int j=0;j<n;j++){int a=0,b=0;for(int k=0;k<n;k++){if(p>>(j*n+k)&1)a|=1<<k;if(p>>(k*n+j)&1)b|=1<<k;}t.line[j]=lm[a];t.line[n+j]=lm[b];}assert(pp.size()<65536);uint16_t idx=pp.size();pp.push_back(t);allp.push_back(idx);(d?near1:fullp).push_back(idx);}
 for(int p=0;p<N;p++)universe.set(p);
 for(int i=0;i<3*n;i++){std::fill(loc[i],loc[i]+343,-1);int a=i/n;for(int p=0;p<N;p++){auto c=coord8(p);if(c[a]!=i%n)continue;int v=0;for(int b=0;b<3;b++)if(b!=a)v=v*n+c[b];pix[i][v]=p;loc[i][p]=v;pm[i].set(p);}for(int j=0;j<3*n;j++)if(i/n!=j/n){int b=j/n;int first=a==0?1:0;crossidx[i][j]=(b==first?0:n)+j%n;}}
 uint64_t nt=0;for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)for(int c=b+1;c<N;c++)if(col8(a,b,c)){nt++;third[a][b].set(c);third[b][a].set(c);third[a][c].set(b);third[c][a].set(b);third[b][c].set(a);third[c][b].set(a);}
 for(int a=0;a<3;a++)for(int p=0;p<N;p++)if(coord8(p)[a]==0){G line;auto c=coord8(p);for(int j=0;j<n;j++){c[a]=j;line.set(id8(c));}axislines[a].push_back(line);}
 std::cout<<"n="<<n<<" K="<<K<<" full="<<fullp.size()<<" near1="<<near1.size()<<" planar_nodes="<<nodes<<" triples="<<nt<<" guaranteed_near="<<r<<std::endl;
}
struct State {G s,e; std::array<int,21> lo{},hi{}; std::array<V,21> d;};
U local(int i,const G& g){U u=0;for(int j=0;j<n*n;j++)if(g[pix[i][j]])u|=U(1)<<j;return u;}
void embed(int i,U u,G& g){for(;u;u&=u-1)g.set(pix[i][__builtin_ctzll(u)]);}
bool bans8(const G& s,G& b){b.reset();std::vector<int> v;for(int p=0;p<N;p++)if(s[p])v.push_back(p);for(size_t i=0;i<v.size();i++)for(size_t j=0;j<i;j++){b|=third[v[i]][v[j]];if((b&s).any())return false;}return true;}
// Axis line capacity and selected per-plane cardinality intervals.
bool bounds(State& t,bool& changed){G a=universe&~(t.s|t.e);if(t.s.count()+a.count()<(size_t)K)return false;
 for(int d=0;d<3;d++){int c=0;for(const G& l:axislines[d]){int k=(l&t.s).count();if(k>2)return false;c+=k+std::min(2-k,(int)(l&a).count());}if(c<K)return false;}
 int maxp[21],minp[21];for(int i=0;i<3*n;i++){U s=local(i,t.s),a=local(i,universe&~t.e);int mn=__builtin_popcountll(s),mx=__builtin_popcountll(a);for(int dim=0;dim<2;dim++){int sum=0;for(int j=0;j<n;j++){U mask=0;for(int k=0;k<n;k++)mask|=U(1)<<(dim? k*n+j:j*n+k);sum+=std::min(2,__builtin_popcountll(a&mask));}mx=std::min(mx,sum);}minp[i]=std::max(mn,t.lo[i]);maxp[i]=std::min(mx,t.hi[i]);if(minp[i]>maxp[i])return false;}
 for(int d=0;d<3;d++){int sum=0,mins=0;for(int j=0;j<n;j++){sum+=maxp[d*n+j];mins+=minp[d*n+j];}if(sum<K||mins>K)return false;for(int j=0;j<n;j++){int i=d*n+j,lo=std::max(minp[i],K-sum+maxp[i]),hi=std::min(maxp[i],K-mins+minp[i]);if(lo>hi)return false;if(lo!=t.lo[i]||hi!=t.hi[i]){t.lo[i]=lo;t.hi[i]=hi;changed=true;}}}
 return true;
}
// Activate a planar domain exactly when its required occupancy is >=2n-1.
bool propagate(State& t){bool changed=true;while(changed){changed=false;if((t.s&t.e).any()){++geom;return false;}G b;if(!bans8(t.s,b)){++geom;return false;}G e=t.e|b;if(e!=t.e){t.e=e;changed=true;}if(!bounds(t,changed)){++cap;return false;}
  for(int i=0;i<3*n;i++)if(t.lo[i]>=2*n-1&&t.d[i].empty()){t.d[i]=(t.lo[i]==2*n?fullp:t.hi[i]==2*n-1?near1:allp);++activations;changed=true;}
  uint32_t sup[21][14]={}; U common[21]={},poss[21]={};
  for(int i=0;i<3*n;i++)if(!t.d[i].empty()){U s=local(i,t.s),e2=local(i,t.e);auto& v=t.d[i];size_t old=v.size();v.erase(std::remove_if(v.begin(),v.end(),[&](uint16_t q){auto &p=pp[q];int cnt=2*n-p.deficit;return cnt<t.lo[i]||cnt>t.hi[i]||(p.mask&s)!=s||(p.mask&e2)!=0;}),v.end());if(v.empty()){++arc;return false;}if(v.size()!=old)changed=true;common[i]=(U(1)<<(n*n))-1;for(auto q:v){auto &p=pp[q];common[i]&=p.mask;poss[i]|=p.mask;for(int j=0;j<2*n;j++)sup[i][j]|=uint32_t(1)<<p.line[j];}}
  for(int i=0;i<3*n;i++)if(!t.d[i].empty()){G s=t.s,e2=t.e;embed(i,common[i],t.s);embed(i,((U(1)<<(n*n))-1)&~poss[i],t.e);if(s!=t.s||e2!=t.e)changed=true;uint32_t allow[14];std::fill(allow,allow+14,~uint32_t(0));for(int j=0;j<3*n;j++)if(i/n!=j/n&&!t.d[j].empty())allow[crossidx[i][j]]&=sup[j][crossidx[j][i]];auto &v=t.d[i];size_t old=v.size();v.erase(std::remove_if(v.begin(),v.end(),[&](uint16_t q){for(int k=0;k<2*n;k++)if(!(allow[k]>>(pp[q].line[k])&1))return true;return false;}),v.end());if(v.empty()){++arc;return false;}if(v.size()!=old)changed=true;}
 }return true;}
void witness(G s){std::cout<<"WITNESS";for(int p=0;p<N;p++)if(s[p]){auto c=coord8(p);std::cout<<" "<<c[0]<<","<<c[1]<<","<<c[2];}std::cout<<std::endl;}
// Exact include/exclude completion with per-plane intervals. The domain choices
// are fixed before entry, so their required/excluded points already encode them.
bool finish8(State t){++gnodes8;bool changed=false;if((t.s&t.e).any()||!bounds(t,changed)){++cap;return false;}if(t.s.count()==(size_t)K){witness(t.s);return true;}G a=universe&~(t.s|t.e);int best=-1;size_t score=0;G bb;for(int p=0;p<N;p++)if(a[p]){G b;for(int q=0;q<N;q++)if(t.s[q])b|=third[p][q];size_t v=(b&a).count();if(best<0||v>score){best=p;score=v;bb=b;}}assert(best>=0);State in=t;in.s.set(best);in.e|=bb;if(finish8(std::move(in)))return true;t.e.set(best);return finish8(std::move(t));}
bool search8(State t){++nodes8;if(!propagate(t))return false;if(t.s.count()==(size_t)K){witness(t.s);return true;}
 int best=-1;size_t m=SIZE_MAX;for(int i=0;i<3*n;i++)if(t.d[i].size()>1&&t.d[i].size()<m){best=i;m=t.d[i].size();}
 if(best>=0){ // branch on a single cell, or directly on the two patterns if only two remain.
  if(m<=8){V v=t.d[best];for(auto q:v){State u=t;u.d[best]={q};if(search8(std::move(u)))return true;}return false;}
  int bit=-1;size_t bal=0;for(int k=0;k<n*n;k++){size_t z=0;for(auto q:t.d[best])z+=(pp[q].mask>>k)&1;size_t v=std::min(z,m-z);if(v>bal){bal=v;bit=k;}}assert(bit>=0);int p=pix[best][bit];State u=t;u.s.set(p);if(search8(std::move(u)))return true;t.e.set(p);return search8(std::move(t));
 }
 // Once assigned planes are fixed, exact completion is often cheaper than
 // adding domains. For large residuals, split near-full vs <=2n-2 explicitly.
 G a=universe&~(t.s|t.e);if(a.count()>45){int choose=-1,score=-1;for(int d=0;d<3;d++){int have=0;for(int j=0;j<n;j++)have+=t.lo[d*n+j]>=2*n-1;if(have>=r)continue;for(int j=0;j<n;j++){int i=d*n+j;if(t.lo[i]<2*n-1&&t.hi[i]>=2*n-1){int v=(t.s&pm[i]).count();if(v>score){score=v;choose=i;}}}}if(choose>=0){++splitnear;State u=t;u.lo[choose]=2*n-1;if(search8(std::move(u)))return true;t.hi[choose]=2*n-2;return search8(std::move(t));}}
 ++leaf;return finish8(std::move(t));}
// Case types: an anchor full plane at distance 0..floor((n-1)/2)
// from boundary, or sentinel n meaning no full planes (only allowed d=n).
// Reflection and axis permutation canonicalize the three choices.
int main(int argc,char**argv){if(argc!=5){std::cerr<<"usage: c8 n K begin end (-1=all)\n";return 3;}int nn=atoi(argv[1]);K=atoi(argv[2]);int start=atoi(argv[3]),end=atoi(argv[4]);if(nn<3||nn>7||K<2*nn*nn-nn||K>2*nn*nn)return 3;prepare8(nn);std::vector<int> types;for(int i=0;i<=(n-1)/2;i++)types.push_back(i);if(2*n*n-K==n)types.push_back(n);std::vector<std::array<int,3>> cases;for(int i:types)for(int j:types)for(int k:types)if(i<=j&&j<=k)cases.push_back({i,j,k});if(end==-1)end=cases.size();if(start<0||end<start||end>(int)cases.size())return 3;std::cout<<"cases="<<cases.size()<<" range="<<start<<":"<<end<<std::endl;
 for(int k=start;k<end;k++){auto c=cases[k];std::cout<<"BEGIN "<<k<<" types="<<c[0]<<","<<c[1]<<","<<c[2]<<std::endl;State t;for(int d=0;d<3;d++)for(int j=0;j<n;j++){int i=d*n+j;t.hi[i]=2*n;if(c[d]==n)t.lo[i]=t.hi[i]=2*n-1;else if(j==c[d])t.lo[i]=2*n;}
 if(search8(std::move(t))){std::cout<<"SAT case="<<k<<std::endl;return 2;}std::cout<<"DONE "<<k<<" cnodes="<<nodes8<<" geom="<<geom<<" cap="<<cap<<" arc="<<arc<<" leaves="<<leaf<<" gnodes="<<gnodes8<<" activations="<<activations<<" near_splits="<<splitnear<<std::endl;}
 std::cout<<"EXHAUSTED range="<<start<<":"<<end<<std::endl;return 0;}

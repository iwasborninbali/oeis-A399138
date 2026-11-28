// Reviewed planar generator, strengthened by exact 3-D completion.
#include "planar.cpp"
#include <bitset>
#include <cassert>
using B=std::bitset<256>; using G=std::bitset<343>; using Dom=std::array<B,21>;
int N,K,P; bool audit=false; B compat[21][21][256],all; G pat[21][256],plane[21],third[343][343],universe;
std::vector<std::vector<int>> axislines; std::vector<int> active;
uint64_t cnodes=0,forcedbad=0,capbad=0,leaves=0,gnodes=0,directbad=0,leafcases=0;
std::array<int,3> coord(int p){return {p/(n*n),p/n%n,p%n};}
int id(std::array<int,3> a){return (a[0]*n+a[1])*n+a[2];}
bool col(int a,int b,int c){auto x=coord(a),y=coord(b),z=coord(c);for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)if((y[i]-x[i])*(z[j]-x[j])!=(y[j]-x[j])*(z[i]-x[i]))return false;return true;}
void prepare(int nn){generate(nn,0);N=n*n*n;P=patterns[0].size();assert(P>0&&P<=256);for(int p=0;p<P;p++)all.set(p);for(int k=0;k<N;k++)universe.set(k);
 for(int i=0;i<3*n;i++){int a=i/n;for(int k=0;k<N;k++)if(coord(k)[a]==i%n)plane[i].set(k);for(int p=0;p<P;p++)for(int k=0;k<N;k++)if(plane[i][k]){auto c=coord(k);int v=0;for(int b=0;b<3;b++)if(b!=a)v=v*n+c[b];if(patterns[0][p]>>v&1)pat[i][p].set(k);}}
 for(int i=0;i<3*n;i++)for(int j=0;j<3*n;j++)if(i/n!=j/n){G x=plane[i]&plane[j];for(int p=0;p<P;p++)for(int q=0;q<P;q++)if((pat[i][p]&x)==(pat[j][q]&x))compat[i][j][p].set(q);}
 uint64_t triples=0;for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)for(int c=b+1;c<N;c++)if(col(a,b,c)){++triples;third[a][b].set(c);third[b][a].set(c);third[a][c].set(b);third[c][a].set(b);third[b][c].set(a);third[c][b].set(a);}
 for(int a=0;a<3;a++)for(int k=0;k<N;k++)if(coord(k)[a]==0){std::vector<int> line;auto c=coord(k);for(int i=0;i<n;i++){c[a]=i;line.push_back(id(c));}axislines.push_back(line);}
 std::cout<<"n="<<n<<" K="<<K<<" patterns="<<P<<" planar_nodes="<<nodes<<" triples="<<triples<<std::endl;
}
// All third points of pairs of selected points are forbidden.
bool bans(G s,G& b){b.reset();std::vector<int> pts;for(int i=0;i<N;i++)if(s[i])pts.push_back(i);for(size_t i=0;i<pts.size();i++)for(size_t j=0;j<i;j++){b|=third[pts[i]][pts[j]];if((b&s).any())return false;}return true;}
// Each axis direction partitions the cube into disjoint lines of capacity two.
bool capacity(G s,G avail){if(s.count()+avail.count()<(size_t)K)return false;int cap[3]={};int l=0;for(auto& line:axislines){int a=0,b=0;for(int p:line){a+=s[p];b+=avail[p];}if(a>2)return false;cap[l/(n*n)]+=a+std::min(2-a,b);l++;}return *std::min_element(cap,cap+3)>=K;}
// Invariant: s is triple-free and avail excludes all third points of its pairs.
bool finish(G s,G avail){++gnodes;if(s.count()>=(size_t)K){std::cout<<"WITNESS";for(int i=0;i<N;i++)if(s[i]){auto c=coord(i);std::cout<<" "<<c[0]<<","<<c[1]<<","<<c[2];}std::cout<<std::endl;return true;}if(!capacity(s,avail)){++capbad;return false;}
 int best=-1;size_t score=0;G bb;for(int p=0;p<N;p++)if(avail[p]){G b;for(int q=0;q<N;q++)if(s[q])b|=third[p][q];size_t v=(b&avail).count();if(best<0||v>score){best=p;score=v;bb=b;}}
 assert(best>=0);avail.reset(best);G ss=s;ss.set(best);if(finish(ss,avail&~bb))return true;return finish(s,avail);
}
// Independent direct test of the union at a complete plane assignment.
bool direct(G s){std::vector<int> v;for(int p=0;p<N;p++)if(s[p])v.push_back(p);for(size_t i=0;i<v.size();i++)for(size_t j=i+1;j<v.size();j++)for(size_t k=j+1;k<v.size();k++)if(col(v[i],v[j],v[k]))return false;return true;}
bool search(Dom dom){++cnodes;bool changed=true;while(changed){changed=false;for(int i:active)for(int j:active)if(i/n!=j/n){B support;for(int p=0;p<P;p++)if(dom[i][p])support|=compat[i][j][p];B next=dom[j]&support;if(next.none())return false;if(next!=dom[j]){dom[j]=next;changed=true;}}}
 G s,excluded;int best=-1;size_t m=257;for(int i:active){G common=plane[i],possible;for(int p=0;p<P;p++)if(dom[i][p]){common&=pat[i][p];possible|=pat[i][p];}s|=common;excluded|=plane[i]&~possible;if(dom[i].count()>1&&dom[i].count()<m){best=i;m=dom[i].count();}}
 // In audit mode, do not apply geometric or capacity pruning before all planes are assigned.
 if(best<0){++leaves;if(audit&&!direct(s)){++directbad;return false;}}
 if(!audit||best<0){
  G blocked;if((s&excluded).any()||!bans(s,blocked)){++forcedbad;return false;}
  G avail=universe&~(s|excluded|blocked);if(!capacity(s,avail)){++capbad;return false;}
  if(best<0)return finish(s,avail);
 }
 for(int p=0;p<P;p++)if(dom[best][p]){Dom next=dom;next[best].reset();next[best].set(p);if(search(next))return true;}
 return false;
}
int main(int argc,char**argv){if(argc!=6){std::cerr<<"usage: c5 n K begin end audit(0 or 1) (half-open range; -1 means all)\n";return 3;}int nn=atoi(argv[1]);K=atoi(argv[2]);int start=atoi(argv[3]),end=atoi(argv[4]);assert(nn>=3&&nn<=7&&K>0&&K<=2*nn*nn);audit=atoi(argv[5]);int full=std::max(0,nn-(2*nn*nn-K));prepare(nn);std::vector<int> masks;for(int m=0;m<(1<<n);m++)if(__builtin_popcount((unsigned)m)==full)masks.push_back(m);int total=masks.size()*masks.size()*masks.size();if(end==-1)end=total;assert(start>=0&&start<=end&&end<=total);std::cout<<"cases="<<total<<" range="<<start<<":"<<end<<" full="<<full<<" audit="<<audit<<std::endl;int index=0;for(int a:masks)for(int b:masks)for(int c:masks){int k=index++;if(k<start||k>=end)continue;active.clear();for(int i=0;i<n;i++){if(a>>i&1)active.push_back(i);if(b>>i&1)active.push_back(n+i);if(c>>i&1)active.push_back(2*n+i);}Dom dom;for(int i:active)dom[i]=all;uint64_t before=leaves;if(search(dom)){std::cout<<"SAT case="<<k<<std::endl;return 2;}if(leaves>before)++leafcases;}
 std::cout<<"EXHAUSTED range="<<start<<":"<<end<<" cnodes="<<cnodes<<" forcedbad="<<forcedbad<<" capbad="<<capbad<<" leaves="<<leaves<<" gnodes="<<gnodes<<" directbad="<<directbad<<" leafcases="<<leafcases<<std::endl;
}

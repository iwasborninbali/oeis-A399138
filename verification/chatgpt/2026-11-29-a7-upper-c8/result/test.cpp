// Independent planar generator and residual-completion oracle.
#define main c8_original_main
#include "c8.cpp"
#undef main
#include <random>
#include <sstream>
#include <set>
void check(bool b,const char* msg){if(!b)throw std::runtime_error(msg);}
bool col2(int a,int b,int c){return (b/n-a/n)*(c%n-a%n)==(b%n-a%n)*(c/n-a/n);}
std::set<U> oracleplanar[2];
void roworacle(int row,int deficit,std::vector<int>& v,U mask){if(row==n){oracleplanar[deficit].insert(mask);return;}for(int a=0;a<n;a++)for(int b=a;b<n;b++){int dd=(a==b);if(dd+deficit>1)continue;int p=row*n+a,q=row*n+b;bool ok=true;for(size_t i=0;i<v.size()&&ok;i++){if(p!=q&&col2(v[i],p,q))ok=false;for(size_t j=0;j<i&&ok;j++)if(col2(v[i],v[j],p)||col2(v[i],v[j],q))ok=false;}if(!ok)continue;v.push_back(p);if(p!=q)v.push_back(q);roworacle(row+1,deficit+dd,v,mask|(U(1)<<p)|(U(1)<<q));v.pop_back();if(p!=q)v.pop_back();}}
bool valid(G s){std::vector<std::array<int,3>> v;for(int p=0;p<N;p++)if(s[p])v.push_back({p/(n*n),p/n%n,p%n});for(size_t i=0;i<v.size();i++)for(size_t j=0;j<i;j++)for(size_t k=0;k<j;k++){auto a=v[i],b=v[j],c=v[k];int x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],u=c[0]-a[0],w=c[1]-a[1],h=c[2]-a[2];if(y*h==z*w&&z*u==x*h&&x*w==y*u)return false;}return true;}
bool intervals(const State& t,G s){for(int i=0;i<3*n;i++){int count=(s&pm[i]).count();if(count<t.lo[i]||count>t.hi[i])return false;}return true;}
G outputwitness(const std::string& str){std::istringstream in(str);std::string word;in>>word;check(word=="WITNESS","no witness marker");G s;while(in>>word){std::istringstream p(word);int x,y,z;char a,b;check(bool(p>>x>>a>>y>>b>>z)&&a==','&&b==','&&x>=0&&x<n&&y>=0&&y<n&&z>=0&&z<n,"invalid coordinate");int id=(x*n+y)*n+z;check(!s[id],"duplicate");s.set(id);}return s;}
int main(int argc,char**argv){if(argc!=2)return 3;int nn=atoi(argv[1]);K=2*nn*nn-nn;prepare8(nn);std::vector<int> v;roworacle(0,0,v,0);for(int d=0;d<2;d++){std::set<U> actual(patterns[d].begin(),patterns[d].end());check(actual.size()==patterns[d].size()&&actual==oracleplanar[d],"planar pattern disagreement");}std::cout<<"independent planar sets match: n="<<n<<" full="<<oracleplanar[0].size()<<" near="<<oracleplanar[1].size()<<std::endl;if(n==7)return 0;
 std::mt19937 rng(399138+n);int positives=0,negatives=0;for(int trial=0;trial<160;trial++){std::vector<int> perm(N);std::iota(perm.begin(),perm.end(),0);std::shuffle(perm.begin(),perm.end(),rng);State t;for(int i=0;i<3*n;i++)t.hi[i]=2*n;for(int p:perm){G s=t.s;s.set(p);if(valid(s))t.s=s;if(t.s.count()>=(size_t)(2+trial%9))break;}G raw;for(int p:perm)if(!t.s[p]&&raw.count()<10)raw.set(p);t.e=universe&~(t.s|raw);G b;check(bans8(t.s,b),"invalid seed");t.e|=b;G a=universe&~(t.s|t.e);std::vector<int> pool;for(int p=0;p<N;p++)if(a[p])pool.push_back(p);
 // Occasionally give a tighter plane interval; independent brute force honors it.
 if(trial%3==0){int i=rng()%(3*n),s=(t.s&pm[i]).count(),mx=std::min(2*n,(int)((t.s|a)&pm[i]).count());t.lo[i]=s+(mx>s?1:0);t.hi[i]=mx;}
 std::vector<bool> feasible(N+1);for(unsigned m=0;m<(1u<<pool.size());m++){G s=t.s;for(size_t j=0;j<pool.size();j++)if(m>>j&1)s.set(pool[j]);if(valid(s)&&intervals(t,s))feasible[s.count()]=true;}
 for(int test=0;test<2;test++){K=t.s.count()+rng()%(pool.size()+1);if(test==1){int m=-1;for(int j=0;j<=N;j++)if(feasible[j])m=j;if(m>=0)K=m;}bool expect=feasible[K];std::ostringstream out;auto* old=std::cout.rdbuf(out.rdbuf());bool got=finish8(t);std::cout.rdbuf(old);check(got==expect,"completion disagrees with oracle");if(got){G s=outputwitness(out.str());check(s.count()==(size_t)K&&valid(s)&&intervals(t,s)&&(s&t.s)==t.s&&(s&t.e).none(),"bad completion witness");++positives;}else ++negatives;
 // Check full propagation/search also agrees on same residual, without using
 // the near-full count lemma unless applicable. Small pools skip optional split.
 std::ostringstream out2;old=std::cout.rdbuf(out2.rdbuf());bool got2=search8(t);std::cout.rdbuf(old);check(got2==expect,"propagation disagrees with oracle");if(got2){G s=outputwitness(out2.str());check(s.count()==(size_t)K&&valid(s)&&intervals(t,s)&&(s&t.s)==t.s&&(s&t.e).none(),"bad propagation witness");}}
 }std::cout<<"oracle comparisons: "<<positives+negatives<<" residual instances each for finish and search; positive="<<positives<<" negative="<<negatives<<std::endl;}

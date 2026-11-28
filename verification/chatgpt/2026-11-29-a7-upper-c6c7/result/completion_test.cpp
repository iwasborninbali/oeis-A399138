// Test the unchanged completion routines against an independent integer oracle.
#define main original_c5_main
#include "c5.cpp"
#undef main
#include <fstream>
#include <sstream>
#include <random>
#include <stdexcept>

// A separate cross-product test, with coordinates decoded locally.
bool oracle_col(int i,int j,int k){
 int ax=i/(n*n), ay=i/n%n, az=i%n;
 int bx=j/(n*n)-ax, by=j/n%n-ay, bz=j%n-az;
 int cx=k/(n*n)-ax, cy=k/n%n-ay, cz=k%n-az;
 return by*cz-bz*cy==0 && bz*cx-bx*cz==0 && bx*cy-by*cx==0;
}
std::vector<int> points(G s){std::vector<int> v;for(int p=0;p<N;p++)if(s[p])v.push_back(p);return v;}
bool oracle_valid(G s){auto v=points(s);for(size_t i=0;i<v.size();i++)for(size_t j=i+1;j<v.size();j++)for(size_t k=j+1;k<v.size();k++)if(oracle_col(v[i],v[j],v[k]))return false;return true;}
G oracle_banned(G s){G b;auto v=points(s);for(size_t i=0;i<v.size();i++)for(size_t j=i+1;j<v.size();j++)for(int p=0;p<N;p++)if(p!=v[i]&&p!=v[j]&&oracle_col(v[i],v[j],p))b.set(p);return b;}
void require(bool b,const char* msg){if(!b)throw std::runtime_error(msg);}
// Deliberately no geometric pruning, capacity bounds, or use of third/bans/finish.
int oracle_max(G s,G a){auto v=points(a);require(v.size()<=15,"oracle pool too large");int best=-1;for(unsigned mask=0;mask<(1u<<v.size());mask++){int count=s.count()+__builtin_popcount(mask);if(count<=best)continue;G t=s;for(size_t j=0;j<v.size();j++)if(mask>>j&1)t.set(v[j]);if(oracle_valid(t))best=count;}return best;}
G load(const char* filename){std::ifstream in(filename);require(bool(in),"cannot open witness");G w;std::string line;while(std::getline(in,line)){if(line.empty()||line[0]=='#')continue;std::istringstream is(line);int x,y,z;require(bool(is>>x>>y>>z),"bad coordinate");require(x>=0&&x<n&&y>=0&&y<n&&z>=0&&z<n,"out of bounds");int p=(x*n+y)*n+z;require(!w[p],"duplicate");w.set(p);}return w;}
// Capture and independently verify the actual emitted witness, not just bool.
bool tested_finish(G s,G a,int target){K=target;std::ostringstream out;auto* old=std::cout.rdbuf(out.rdbuf());bool yes=finish(s,a);std::cout.rdbuf(old);if(yes){std::istringstream is(out.str());std::string w,t;is>>w;require(w=="WITNESS","no witness marker");G got;while(is>>t){int x,y,z;char c,d;std::istringstream ts(t);require(bool(ts>>x>>c>>y>>d>>z)&&c==','&&d==','&&x>=0&&x<n&&y>=0&&y<n&&z>=0&&z<n,"bad output coordinate");int p=(x*n+y)*n+z;require(!got[p],"duplicate output");got.set(p);}require((got&s)==s&&(got&~(s|a)).none()&&got.count()>=(size_t)K&&oracle_valid(got),"invalid output witness");}else require(out.str().empty(),"unexpected witness");return yes;}
G legal(G s,G raw){G b;require(bans(s,b),"bans rejected valid seed");require(b==oracle_banned(s),"bans differs from oracle");return raw&~(s|b)&universe;}
int main(int argc,char**argv){if(argc!=3)return 3;int nn=atoi(argv[1]);require(nn==4||nn==5,"n");int optimum=nn==4?28:40;K=optimum;prepare(nn);G w=load(argv[2]);require(w.count()==(size_t)optimum&&oracle_valid(w),"invalid input witness");std::mt19937 rng(20261129+nn);
 // Exhaustively verify table for all distinct triples, including the 3 possible pairs.
 uint64_t triplechecks=0;for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)for(int k=j+1;k<N;k++){bool e=oracle_col(i,j,k);require(third[i][j][k]==e&&third[j][i][k]==e&&third[i][k][j]==e&&third[k][i][j]==e&&third[j][k][i]==e&&third[k][j][i]==e,"third table mismatch");++triplechecks;}
 std::cout<<"third table checked unordered triples="<<triplechecks<<"\n";
 // Check rejection of explicitly collinear seed and accepted empty seed.
 G bad;bad.set(0);bad.set(1);bad.set(2);G b;require(!bans(bad,b)&&!oracle_valid(bad),"collinear seed not rejected");require(bans(G(),b)&&b.none(),"empty seed failed");
 int yes_count=0,no_count=0;uint64_t nodes0=gnodes;auto wp=points(w);std::vector<int> allp=points(universe);
 for(int test=0;test<100;test++){
  G s;std::shuffle(wp.begin(),wp.end(),rng);std::shuffle(allp.begin(),allp.end(),rng);
  if(test%2==0){int take=optimum-4-test%7;for(int j=0;j<take;j++)s.set(wp[j]);}
  else{int take=3+test%12;for(int p:allp){G t=s;t.set(p);if(oracle_valid(t))s=t;if(s.count()>=(size_t)take)break;}}
  require(oracle_valid(s),"seed invalid");G raw;for(int p:wp)if(!s[p]&&raw.count()<6)raw.set(p);for(int p:allp)if(!s[p]&&raw.count()<12)raw.set(p);
  G a=legal(s,raw);int m=oracle_max(s,a);require(m>=int(s.count()),"oracle failed");
  // At the optimum, capacity must not prune, and finish must find a witness.
  K=m;require(capacity(s,a),"capacity underestimated optimum");require(tested_finish(s,a,m),"finish false negative");++yes_count;
  // At one above the optimum, any positive is a false positive.
  require(!tested_finish(s,a,m+1),"finish false positive");++no_count;
 }
 std::cout<<"residual tests="<<yes_count+no_count<<" yes="<<yes_count<<" no="<<no_count<<" completion_nodes="<<gnodes-nodes0<<"\n";
 // Dense seed: independently choose a prefix of a known maximum witness; do not
 // restrict any remaining point other than the original bans. This is a genuine
 // completion control, not an unrestricted rediscovery or global upper bound.
 G s;auto v=points(w);int take=optimum-12;for(int j=0;j<take;j++)s.set(v[j]);G a=legal(s,universe);nodes0=gnodes;require(tested_finish(s,a,optimum),"dense positive failed");std::cout<<"dense seed="<<s.count()<<" available="<<a.count()<<" K="<<optimum<<" SAT nodes="<<gnodes-nodes0<<" (witness checked)\n";nodes0=gnodes;require(!tested_finish(s,a,optimum+1),"dense negative failed");std::cout<<"dense seed="<<s.count()<<" available="<<a.count()<<" K="<<optimum+1<<" EXHAUSTED nodes="<<gnodes-nodes0<<" (conditional on seed)\n";
 return 0;
}

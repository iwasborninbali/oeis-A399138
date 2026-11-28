// Optional independent positive search, with the original exact finish as final step.
#define main original_c5_main
#include "c5.cpp"
#undef main
#include <random>
#include <cmath>
// Number of collinear triples involving p and two currently selected points.
int conflicts(int p,G s){int c=0;for(int q=0;q<N;q++)if(s[q]&&q!=p)c+=(third[p][q]&s).count();return c/2;}
int main(){K=40;prepare(5);std::mt19937 rng(399138);std::uniform_real_distribution<double> u(0,1);std::vector<int> v(N);for(int i=0;i<N;i++)v[i]=i;int best=10000;for(int restart=0;restart<100;restart++){
 std::shuffle(v.begin(),v.end(),rng);G s;for(int i=0;i<K;i++)s.set(v[i]);int score=0;for(int i=0;i<K;i++)score+=conflicts(v[i],s);score/=3;
 for(int it=0;it<30000;it++){
  int a=rng()%K,b=K+rng()%(N-K),p=v[a],q=v[b];int delta=-conflicts(p,s);s.reset(p);delta+=conflicts(q,s);s.set(p);
  double temp=1.5*std::pow(0.06,double(it)/30000);if(delta<=0||u(rng)<std::exp(-delta/temp)){s.reset(p);s.set(q);std::swap(v[a],v[b]);score+=delta;}
  if(score<best){best=score;std::cout<<"best conflicts="<<best<<" restart="<<restart<<" step="<<it<<std::endl;}
  if(score<=3 && (it%50==0||score==0)){
   // Always force a real extension: remove at least one selected point, even when score is zero.
   G seed=s;while(true){int p=-1,m=0;for(int k=0;k<N;k++)if(seed[k]&&conflicts(k,seed)>m){m=conflicts(k,seed);p=k;}if(p<0)break;seed.reset(p);}if(seed.count()==40)seed.reset(v[0]);
   G b;assert(bans(seed,b));if(seed.count()>=35&&finish(seed,universe&~(seed|b))){std::cout<<"COMPLETED seed="<<seed.count()<<" restart="<<restart<<" step="<<it<<" gnodes="<<gnodes<<std::endl;return 0;}
  }
 }
}std::cout<<"NOT FOUND best="<<best<<"\n";return 1;}

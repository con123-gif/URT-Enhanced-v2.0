// Independent four-dimensional realization of contact growth, all isolated
// intersections of four unit spheres with independent centre differences.
#include <cmath>
#include <vector>
#include <iomanip>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
struct V { double a[4];
 V operator+(V b)const{for(int i=0;i<4;i++)b.a[i]+=a[i]; return b;}
 V operator-(V b)const{for(int i=0;i<4;i++)b.a[i]=a[i]-b.a[i];return b;}
 V operator*(double h)const{V t=*this; for(auto&x:t.a)x*=h;return t;}
 double dot(V v)const{double t=0;for(int i=0;i<4;i++)t+=a[i]*v.a[i];return t;}
 double sq()const{return dot(*this);}
};
struct Candidate{V v; int score; long long r;};
int main(int argc,char**argv){
 int N=argc>1?atoi(argv[1]):2000,reverse=argc>2?atoi(argv[2]):0;
 double eps=1e-9,lo=(1-eps)*(1-eps),hi=(1+eps)*(1+eps);
 vector<V>P={{{0,0,0,0}},{{1,0,0,0}},{{.5,sqrt(.75),0,0}},{{.5,sqrt(1./12),sqrt(2./3),0}},{{.5,sqrt(1./12),sqrt(1./24),sqrt(5./8)}}};
 vector<Candidate> bag;
 auto add=[&](int k){
   V o=P[k];vector<int> near,n;
   for(int i=0;i<(int)P.size();i++)if(i!=k&&(P[i]-o).sq()<=4*hi){
     near.push_back(i);if(i<k)n.push_back(i);
   }
   int m=n.size();
   for(int a=0;a<m;a++)for(int b=a+1;b<m;b++){
     V u=P[n[a]]-o,v=P[n[b]]-o;
     if((u-v).sq()>4*hi)continue;
     double U=u.sq();V r=v-u*(v.dot(u)/U);
     double R=r.sq();if(R<1e-22)continue;
     V x=u*.5+r*((v.sq()-u.dot(v))*.5/R);
     if(x.sq()>hi)continue;
     for(int c=b+1;c<m;c++){
       V w=P[n[c]]-o;
       if((w-v).sq()>4*hi||(w-u).sq()>4*hi)continue;
       V t=w-u*(w.dot(u)/U)-r*(w.dot(r)/R);
       double B=t.sq();if(B<1e-22)continue;
       V y=x+t*((.5*w.sq()-x.dot(w))/B);
       double h=1-y.sq();if(h<-1e-13)continue;
       V normal{};double best=-1;
       for(int j=0;j<4;j++){
         V d{};d.a[j]=1;d=d-u*(u.a[j]/U)-r*(r.a[j]/R)-t*(t.a[j]/B);
         if(d.sq()>best){best=d.sq();normal=d;}
       }
       normal=normal*sqrt(max(0.,h)/best);
       for(int sign:{1,-1}){
         V q=o+y+normal*sign;int score=1;
         for(int i:near){
           double z=(q-P[i]).sq();
           if(z<lo){score=-1;break;}
           if(z<=hi)score++;
         }
         if(score>=4)bag.push_back({q,score,llround(sqrt(q.sq())*1e9)});
       }
     }
   }
 };
 add(3);add(4);
 while((int)P.size()<N){
   assert(!bag.empty());int a=0;
   for(int j=1;j<(int)bag.size();j++){
     auto&x=bag[j];auto&y=bag[a];
     if(x.score>y.score||(x.score==y.score&&(x.r<y.r||(x.r==y.r&&reverse))))a=j;
   }
   V q=bag[a].v;P.push_back(q);int w=0;
   for(auto &v:bag){
     double t=(q-v.v).sq();if(t<lo)continue;
     if(t<=hi)v.score++;
     bag[w++]=v;
   }
   bag.resize(w);add(P.size()-1);
 }
 cout<<setprecision(17);
 for(auto v:P)cout<<v.a[0]<<","<<v.a[1]<<","<<v.a[2]<<","<<v.a[3]<<"\n";
}

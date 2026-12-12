// IEEE binary64 interval certificate: compile g++ -O3 -ffp-contract=off -fno-fast-math cone.cpp -o cone
#include <array>
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <cassert>
#include <algorithm>
#include <chrono>
#include <limits>
using namespace std;
static_assert(numeric_limits<double>::is_iec559 && numeric_limits<double>::digits==53);
struct I {double l,h; I(double x=0):l(x),h(x){} I(double a,double b):l(a),h(b){assert(a<=b);} };
double lo(double x){return nextafter(x,-INFINITY);} double hi(double x){return nextafter(x,INFINITY);}
I operator+(I a,I b){return {lo(a.l+b.l),hi(a.h+b.h)};}
I operator-(I a,I b){return {lo(a.l-b.h),hi(a.h-b.l)};}
I operator*(I a,I b){double c[]={a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h};return {lo(*min_element(c,c+4)),hi(*max_element(c,c+4))};}
I operator/(I a,I b){assert(b.l>0);return a*I(lo(1/b.h),hi(1/b.l));}
I sq(I a){if(a.l>=0)return {lo(a.l*a.l),hi(a.h*a.h)};if(a.h<=0)return {lo(a.h*a.h),hi(a.l*a.l)};return {0,hi(max(a.l*a.l,a.h*a.h))};}
I logsmall(I y){ // y in [1,2], atanh series
 I z=(y-I(1))/(y+I(1)), z2=sq(z), pow=z, s=0;
 for(int k=0;k<24;k++){s=s+pow/I(2*k+1);pow=pow*z2;}
 double rem=(I(2)*I(max(abs(pow.l),abs(pow.h)))/I(49)/(I(1)-z2)).h;
 return I(2)*s+I(-rem,rem);
}
I logpt(double x){assert(x>0);int e;double m=frexp(x,&e)*2;return logsmall(I(m))+I(e-1)*logsmall(I(2));}
I phipt(double t){if(t==-1)return 1;if(t==0)return .5; if(abs(t)<=.25){I p=1,s=0;for(int n=0;n<24;n++){s=s+p/I((n+1)*(n+2));p=p*I(-t);} double rem=(I(max(abs(p.l),abs(p.h)))/I(25*26)/I(1-abs(t))).h;return s+I(-rem,rem);} // t grid dyadic, 1+t exactly for table range
 assert((1+t)-1==t);return (I(1+t)*logpt(1+t)-I(t))/sq(I(t));}
constexpr int G=2048; vector<I> table;
I phi(I t){ // monotonic since phi(t)=integral_0^1 (1-s)/(1+s*t) ds
 t.l=max(t.l,-1.); t.h=max(t.h,-1.);int a=(int)floor(t.l*G)+G,b=(int)ceil(t.h*G)+G; assert(a>=0&&b<(int)table.size());return {table[b].l,table[a].h};}
using V=array<I,5>;using Mat=array<V,5>;
V mul(Mat A,V b){V z{};for(int i=0;i<5;i++)for(int j=0;j<5;j++)z[i]=z[i]+A[i][j]*b[j];return z;}
Mat mul(Mat A,Mat B){Mat C{};for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int k=0;k<5;k++)C[i][j]=C[i][j]+A[i][k]*B[k][j];return C;}
struct Vertex{V u,v,d,e,f;array<double,5> w;};
Vertex mid(Vertex a,Vertex b){Vertex c;for(int i=0;i<5;i++){c.u[i]=(a.u[i]+b.u[i])*I(.5);c.v[i]=(a.v[i]+b.v[i])*I(.5);c.d[i]=(a.d[i]+b.d[i])*I(.5);c.e[i]=(a.e[i]+b.e[i])*I(.5);c.f[i]=(a.f[i]+b.f[i])*I(.5);c.w[i]=(a.w[i]+b.w[i])*.5;}return c;}
struct Cell{array<Vertex,4> z; double a,b; int depth;};
V q; I rate=1; long long ncells=0,done=0; int depthmax=0;double minlower=INFINITY;
bool cert(const Cell &c){V a,b;for(int i=0;i<5;i++){double l=INFINITY,h=-INFINITY,l2=INFINITY,h2=-INFINITY;for(auto &v:c.z){l=min(l,v.u[i].l);h=max(h,v.u[i].h);l2=min(l2,v.v[i].l);h2=max(h2,v.v[i].h);}a[i]=rate*phi(I(l,h)*I(c.a,c.b));b[i]=phi(I(l2,h2)*I(c.a,c.b));}
 for(int j=0;j<4;j++)for(int k=j;k<4;k++){I s=0;for(int i=0;i<5;i++){
  auto &J=c.z[j];auto &K=c.z[k];
  I A=j==k?sq(J.d[i]):J.d[i]*K.d[i], B=j==k?sq(J.e[i]):J.e[i]*K.e[i];
  I naive=I(a[i].l)*A-I(b[i].h)*B;
  I diff=J.f[i]*K.d[i]+J.e[i]*K.f[i];
  I corr=I(a[i].l)*diff+(I(a[i].l)-I(b[i].h))*B;
  I term(max(naive.l,corr.l),min(naive.h,corr.h));s=s+term/q[i];
 }if(s.l<=0)return false;minlower=min(minlower,s.l);}return true;}
int main(int argc,char**argv){ // x range exact binary endpoints supplied as hexadecimal or decimal; print actual binary range
 double xl=argc>1?stod(argv[1]):1.,xh=argc>2?stod(argv[2]):xl;I x(xl,xh);if(argc>3)rate=I(stoi(argv[3]))/I(100);assert(rate.l>0&&rate.h<=1.000000000000001);assert(x.l>0&&x.h<=1);
 // sqrt5 bounded by exact squares of dyadic endpoints, checked via interval product
 I root(2.236067977499789,2.236067977499791);assert(sq(I(root.l)).h<5 && sq(I(root.h)).l>5);
 I p=(I(490)+I(105)*root/I(2))/I(739);
 Mat L{};L[0][0]=1;L[1][1]=1;L[1][2]=I(1)-p;L[2][2]=p;L[3][3]=.5;L[3][4]=.75;L[4][3]=.5;L[4][4]=.25;
 int N[5][5]={{0,4,2,0,0},{2,0,0,1,2},{1,0,0,0,2},{0,5,0,1,0},{0,2,2,0,1}},lev[5]={0,1,1,2,2},size[5]={60,120,120,24,120};
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(lev[i]!=lev[j]&&N[i][j]){assert(abs(lev[i]-lev[j])==1);assert(size[i]*N[i][j]==size[j]*N[j][i]);}
 // Exact q_i(x)=c_i*x^level_i/(60+240x+144x^2), with only one possible interior extremum.
 V coeff{I(60),I(120)*(I(2)-p),I(120)*p,I(102),I(42)};
 I critical(.645497224367901,.645497224367905);assert(sq(I(critical.l)).h< (I(5)/I(12)).l && sq(I(critical.h)).l>(I(5)/I(12)).h);
 auto qfun=[&](int i,I y){return coeff[i]*(lev[i]==0?I(1):lev[i]==1?y:sq(y))/(I(60)+I(240)*y+I(144)*sq(y));};
 for(int i=0;i<5;i++){I l=qfun(i,I(x.l)),h=qfun(i,I(x.h));q[i]=I(min(l.l,h.l),max(l.h,h.h));if(lev[i]==1&&x.l<=critical.h&&x.h>=critical.l)q[i].h=max(q[i].h,qfun(i,critical).h);assert(q[i].l>0);}
 // f=(L-LT) columns are fractional-linear in x; hull of endpoints is exact enclosure.
 auto ffun=[&](int i,int k,I y){I f=0;for(int j=0;j<5;j++)if(lev[k]!=lev[j]&&N[k][j])f=f+(L[i][k]-L[i][j])*I(N[k][j])*(lev[j]>lev[k]?y:I(1));return f/(I(13)*(I(1)+y));};
 double maxu=1;
 array<Vertex,5> verts;for(int k=0;k<5;k++)for(int i=0;i<5;i++){I l=ffun(i,k,I(x.l)),h=ffun(i,k,I(x.h));verts[k].w[i]=i==k;verts[k].d[i]=L[i][k]-q[i];verts[k].f[i]=I(min(l.l,h.l),max(l.h,h.h));verts[k].e[i]=verts[k].d[i]-verts[k].f[i];verts[k].u[i]=L[i][k]/q[i]-I(1);verts[k].v[i]=(L[i][k]-verts[k].f[i])/q[i]-I(1);maxu=max({maxu,verts[k].u[i].h,verts[k].v[i].h});}
 int end=(int)ceil(maxu*G)+2;assert(end<2000000);for(int j=-G;j<=end;j++)table.push_back(phipt(double(j)/G));
 vector<Cell> stack; for(int f=0;f<5;f++){Cell c;int j=0;for(int k=0;k<5;k++)if(k!=f)c.z[j++]=verts[k];c.a=0;c.b=1;c.depth=0;stack.push_back(c);}
 auto start=chrono::steady_clock::now();
 while(!stack.empty()){Cell c=stack.back();stack.pop_back();ncells++;depthmax=max(depthmax,c.depth);if(cert(c)){done++;continue;}if(ncells%100000==0)cerr<<ncells<<" done "<<done<<" stack "<<stack.size()<<" depth "<<depthmax<<endl; if(c.depth>=50||ncells>=10000000){cerr<<"INCOMPLETE "<<ncells<<" stack "<<stack.size()<<" depth "<<depthmax<<endl;return 2;}
 // longest edge, comparing barycentric distance to radial width. Radial split when angular cells fine enough.
 int i0=0,j0=1;double dmax=-1;for(int j=0;j<4;j++)for(int k=j+1;k<4;k++){double d=0;for(int i=0;i<5;i++){double e=c.z[j].w[i]-c.z[k].w[i];d+=e*e;}if(d>dmax){dmax=d;i0=j;j0=k;}}
 Cell l=c,r=c;l.depth=r.depth=c.depth+1;if(c.b-c.a>sqrt(dmax)*.75){double m=(c.a+c.b)/2;l.b=m;r.a=m;}else{Vertex m=mid(c.z[i0],c.z[j0]);l.z[i0]=m;r.z[j0]=m;}stack.push_back(r);stack.push_back(l);
 }
 cout<<setprecision(17)<<"PASS x=["<<xl<<","<<xh<<"] cells="<<ncells<<" leaves="<<done<<" depth="<<depthmax<<" min tested pair lower="<<minlower<<" seconds="<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
}

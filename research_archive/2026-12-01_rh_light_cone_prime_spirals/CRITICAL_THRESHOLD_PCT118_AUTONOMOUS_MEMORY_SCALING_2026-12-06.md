# PCT118 — autonomous causal band-edge memory: independent reduced and full-lattice tests
2026-12-06 | Critical Threshold lane | manager handoff | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for local numerical results and exact finite model identities; proposed continuum limit remains conditional. P1/G1 OPEN. No user notification recommended.

Preflight: AGENTS, state/log/protocol/continuity heads, CI summary run 47671154987 PASS (predates experiment), exact PCT117 commit 273f8c960db79117831c42f4e34fbdeffeb3056a, manager P-M118 commit 4c1cd64fc40ea574c606c3253a1a080a182d6644. Prior ledger: PCT115 radiation threshold; PCT116 dressed minimizer g^(4/3); PCT117 exact Duhamel memory, prescribed square-root impulse, feedback time g^(-4/3). M118 contact switching is distinct. Directory listing exceeded response capacity; full archive duplicate search incomplete. No native Cathedral operator asserted; no edits to gates, schedules, old evidence or other lanes.

Hypothesis: an independently calibrated waveguide's lower-edge continuum response predicts a nonlinear history-dependent rotor trajectory, with no inserted zeta amplitudes or arithmetic parameters. Derive it separately from the discrete autonomous dynamics; falsify universal scaling by changing material. Same cold initial conditions and Hamiltonian as PCT117: H=P²/2+(||zdot||²+z*Az)/2-g Re(exp(-iq) z0), J=P+Im(z*zdot), qdot=P. Cold q=0,P=m,z=zdot=0, so H=m²/2,J=m. Fixed fictitious ends, positive onsite m² and bonds K. Operating point deliberately initialized at bare band edge m, not spontaneously selected. Units mass-normalized as in PCT117.

Exact rotor equation qddot=-g² integral_0^t G(u) sin(q(t)-q(t-u))du; G=e0^T A^(-1/2)sin(A^(1/2)u)e0. Define delta=g^(4/3)m^(1/3)/(2K), s=delta t, theta=mt-q(t), D=dtheta/ds=(m-P)/delta. Split torque into the prescribed q=mt part and the phase-difference correction. At lower edge w-m~K k²/(2m), boundary spectral weight (2/pi)sin²k dk. Resonant term in product sin(wu)sin(mu-theta difference) is cos((w-m)u+theta difference)/2. Its long-u kernel coefficient is sqrt(2m)/(2 sqrt(pi) K^(3/2)) times u^(-3/2) exp(i3pi/4), from the regulated Fresnel integral of k². In scaled variables g² delta^(-3/2) times this coefficient is 2/sqrt(pi). The subtraction cos(3pi/4+theta(s)-theta(s-v))-cos(3pi/4) vanishes linearly at v=0 for smooth theta, removing the apparent nonintegrable singularity. PCT117 prescribed impulse gives A sqrt(s), A=2^(5/2)/sqrt(pi). The resulting candidate slow equation is

theta'=D; D=A sqrt(s)+Y;
Y'=(2/sqrt(pi)) integral_0^s [cos(3pi/4+theta(s)-theta(s-v))-cos(3pi/4)] v^(-3/2) dv,
theta(0)=Y(0)=0.

This is a formal leading slow limit, NOT a proven convergence theorem: upper-band and counterrotating rapidly oscillating contributions and the near-diagonal microscopic layer require uniform error control for the coupled solution. The subtraction is essential; retaining only an unregularized kernel would give a divergent integral. The coefficient and exponent come from boundary dispersion, not RH. No attractor assumed. Independent product quadrature integrates v^(-1/2) exactly per cell after dividing the cosine difference by v, with midpoint-interpolated phase history and predictor/corrector for Y and theta; integrates A sqrt(s) analytically.

Executed three C++ quadrature resolutions and nine C++ local Verlet trajectories, plus four preliminary JS quadratures (first coarse grid did not align .05/.25; final grids aligned). JS batch of full trajectories timed out, replaced by completed optimized C++ replay. At s=1, reduced D=1.80450543, theta=1.58220085; at s=2, D=1.58872804, theta=3.26041741, indicating nonmonotone speed deficit in the reduced model, not a proof of irreversible dissipation or of an attractor. Reduced 2000->4000 endpoint D change 2.26e-5. Full uniform D at s~1 for g=.02,.01,.005: 1.72667104,1.75290374,1.76299260, approaching the reduced prediction; errors 4.31%,2.86%,2.30% respectively. For weakest g, doubling size changes D by .00343612; halving step changes D by .00564476; both are nonnegligible compared with the remaining discrepancy. The refined weakest time-step result 1.76863736 is ~1.99% below reduced. Fixed-step integration shifts the numerical band edge, so g->0 at fixed dt is not a valid continuum extrapolation. At s=.05 discrepancy still 8.2% at g=.005, reflecting microscopic transient. No fit to reduced curve. Alternative materials at g=.02 produce D=1.70347,1.74582 under independent m,K normalization; power-law and one seeded random profile give 1.10477 and 2.00196 (same cold H,J as uniform m=1). Thus bare uniform scaling is not a universal material-independent law. Max sampled absolute H drift 6.14343485e-8, J drift 9.54791801e-14; conservation assertions passed. All figures from local executed code below; no independent CI replay or laboratory confirmation.

Physical discriminator: calibrate edge frequency, stiffness and coupling, initialize cold rotor at edge, measure phase lag and speed deficit at independently predicted scaled times. Test the entire memory curve, not merely an exponent, against fixed-speed impulse and local friction; reduced D decreases between s=1 and s=2 despite continued phase accumulation. Full-lattice runs only to s=1, so the predicted subsequent reversal has not yet been independently confirmed in the weak-coupling regime. Material forms, seed, time horizon and resolution selected by investigator. One random realization; no full joint N,dt,g convergence or theorem, incomplete archival inspection, no arithmetic spectrum. Not decisive falsification of RH-as-physics.

RESUME HERE: jointly refine size and timestep as g decreases, verify post-peak speed recovery through s=2, and vary the initial detuning independently; derive whether the physical feedback threshold is selected or merely prepared. Manager may audit the scoped results. P1/G1 OPEN.

## Replay: C++17 (container g++ -O3)
~~~cpp
#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdint>
using namespace std;
const double pi=acos(-1.),A=pow(2.,2.5)/sqrt(pi),C=2/sqrt(pi);
void reduced(int n){
 double h=2./n; vector<double> th(n+1),y(n+1),f(n+1),w(n),D(n+1);
 for(int k=0;k<n;k++)w[k]=2*sqrt(h)*(sqrt(k+1.)-sqrt(k));
 auto corr=[&](int i){double sum=0;for(int k=0;k<i;k++){double u=(k+.5)*h,d=th[i]-(th[i-k]+th[i-k-1])/2;sum+=w[k]*(-2*sin(3*pi/4+d/2)*sin(d/2))/u;}return C*sum;};
 for(int i=1;i<=n;i++){double b=A*sqrt(i*h),bi=2*A/3*(pow(i*h,1.5)-pow((i-1)*h,1.5));y[i]=y[i-1]+h*f[i-1];th[i]=th[i-1]+bi+h*(y[i-1]+y[i])/2;double fp=corr(i);y[i]=y[i-1]+h*(f[i-1]+fp)/2;th[i]=th[i-1]+bi+h*(y[i-1]+y[i])/2;f[i]=corr(i);D[i]=b+y[i];}
 printf("reduced %d",n);for(double s:{.05,.1,.25,.5,1.,2.}){int i=lround(s/h);printf(" %.9g %.9g",D[i],th[i]);}puts("");
}
void full(double g,double m,double K,int N,double dt,int kind=0,unsigned seed=118){
 vector<double> h(N+1),x(N+2),y(N+2),u(N+2),v(N+2),a(N+2),b(N+2),diag(N+2);
 for(int j=0;j<=N;j++){seed=1664525u*seed+1013904223u;h[j]=K*(kind==1?1+.5/pow(j+1.,.7):kind==2?.75+.5*seed/4294967296.:1);}
 for(int j=1;j<=N;j++)diag[j]=m*m+h[j-1]+h[j];
 double q=0,P=m,tau=0,eh=0,ej=0,delta=pow(g,4./3)*pow(m,1./3)/(2*K);vector<int> steps;for(double s:{.05,.1,.25,.5,1.})steps.push_back(lround(s/delta/dt));
 auto force=[&](){double c=cos(q),s=sin(q);tau=g*(y[1]*c-x[1]*s);for(int j=1;j<=N;j++){a[j]=-diag[j]*x[j]+h[j-1]*x[j-1]+h[j]*x[j+1];b[j]=-diag[j]*y[j]+h[j-1]*y[j-1]+h[j]*y[j+1];}a[1]+=g*c;b[1]+=g*s;};
 auto sq=[](double t){return t*t;};
 auto metrics=[&](){double H=P*P/2-g*(x[1]*cos(q)+y[1]*sin(q)),J=P;for(int j=1;j<=N;j++){H+=(sq(u[j])+sq(v[j])+m*m*(sq(x[j])+sq(y[j]))+h[j-1]*(sq(x[j]-x[j-1])+sq(y[j]-y[j-1])))/2;J+=x[j]*v[j]-y[j]*u[j];}H+=h[N]*(sq(x[N])+sq(y[N]))/2;eh=max(eh,abs(H-m*m/2));ej=max(ej,abs(J-m));};
 force();int k=0;printf("full g=%g m=%g K=%g N=%d dt=%g kind=%d",g,m,K,N,dt,kind);
 for(int i=1;i<=steps.back();i++){for(int j=1;j<=N;j++){u[j]+=dt*a[j]/2;v[j]+=dt*b[j]/2;x[j]+=dt*u[j];y[j]+=dt*v[j];}P+=dt*tau/2;q+=dt*P;force();P+=dt*tau/2;for(int j=1;j<=N;j++){u[j]+=dt*a[j]/2;v[j]+=dt*b[j]/2;}if(i%lround(1/dt)==0||i==steps[k])metrics();if(i==steps[k]){printf(" %.9g %.9g %.9g",i*dt*delta,(m-P)/delta,m*i*dt-q);k++;}}
 printf(" Herror %.9g Jerror %.9g\n",eh,ej);if(eh>1e-5||ej>1e-9)throw 1;
}
int main(){for(int n:{1000,2000,4000})reduced(n);full(.02,1,1,512,.0125);full(.01,1,1,512,.0125);full(.005,1,1,512,.0125);full(.005,1,1,1024,.0125);full(.005,1,1,512,.00625);full(.02,1,1,512,.0125,1);full(.02,1,1,512,.0125,2);full(.02,.7,.6,512,.0125);full(.02,1.4,1.8,512,.0125);}
~~~

## Executed output
Reduced pairs D,theta at s=.05,.1,.25,.5,1,2; full triples actual s,D,theta at first five times, then conservation errors. Kind 0 uniform, 1 power, 2 random.
~~~text
reduced 1000 0.707969911 0.0236939415 0.986694046 0.0665287022 1.46166779 0.254530138 1.78246034 0.667969262 1.80459107 1.5822787 1.58883626 3.26058778
reduced 2000 0.70794483 0.0236932429 0.986657071 0.0665264862 1.46161163 0.254520874 1.78239443 0.667944529 1.80452796 1.5822215 1.5887565 3.26046238
reduced 4000 0.707935398 0.0236929632 0.986643432 0.066525636 1.46159127 0.254517436 1.78237075 0.667935497 1.80450543 1.58220085 1.58872804 3.26041741
full g=0.02 m=1 K=1 N=512 dt=0.0125 kind=0 0.0500131446 0.562412186 0.0163814562 0.099992359 0.843955062 0.0519943952 0.249997862 1.33182795 0.219529075 0.499995725 1.67592001 0.603462709 0.99999145 1.72667104 1.47292554 Herror 3.83829785e-08 Jerror 9.43689571e-15
full g=0.01 m=1 K=1 N=512 dt=0.0125 kind=0 0.04999635 0.616101314 0.0190725282 0.100006165 0.896679849 0.0573664184 0.249995215 1.37919312 0.232393431 0.500003896 1.71386038 0.626987157 0.999994327 1.75290374 1.51197131 Herror 1.46688702e-08 Jerror 1.73194792e-14
full g=0.005 m=1 K=1 N=512 dt=0.0125 kind=0 0.0500007654 0.649974096 0.0207799475 0.100001531 0.92958719 0.0607362967 0.249998483 1.40827599 0.24043305 0.50000231 1.73595142 0.641403531 0.999999277 1.7629926 1.5349812 Herror 5.6440928e-09 Jerror 4.918288e-14
full g=0.005 m=1 K=1 N=1024 dt=0.0125 kind=0 0.0500007654 0.649974096 0.0207799475 0.100001531 0.92958719 0.0607362967 0.249998483 1.40827599 0.24043305 0.50000231 1.73595142 0.641403531 0.999999277 1.76642872 1.53492096 Herror 5.56217328e-09 Jerror 6.98330282e-14
full g=0.005 m=1 K=1 N=512 dt=0.00625 kind=0 0.0500007654 0.650112817 0.0207827644 0.099998859 0.929955327 0.0607493053 0.250001155 1.40965946 0.240580736 0.499999639 1.73915653 0.642119184 0.999999277 1.76863736 1.53796314 Herror 1.41294126e-09 Jerror 9.54791801e-14
full g=0.02 m=1 K=1 N=512 dt=0.0125 kind=1 0.0500131446 0.313762564 0.00956336217 0.099992359 0.458894118 0.0291669512 0.249997862 0.720681321 0.119750039 0.499995725 0.953443736 0.332096427 0.99999145 1.10477226 0.857296792 Herror 2.65251235e-08 Jerror 1.39888101e-14
full g=0.02 m=1 K=1 N=512 dt=0.0125 kind=2 0.0500131446 0.795740121 0.0208508636 0.099992359 1.04333699 0.0671939875 0.249997862 1.63958989 0.270181457 0.499995725 1.98260517 0.720354146 0.99999145 2.00196173 1.71415198 Herror 4.63800991e-08 Jerror 1.73194792e-14
full g=0.02 m=0.7 K=0.6 N=512 dt=0.0125 kind=0 0.050010452 0.516907016 0.0139358252 0.100020904 0.799394844 0.0472259558 0.250002049 1.2908785 0.208204388 0.500004097 1.6428859 0.58286942 1.00000819 1.70347276 1.43866913 Herror 2.21176706e-08 Jerror 8.8817842e-15
full g=0.02 m=1.4 K=1.8 N=512 dt=0.0125 kind=0 0.0499982809 0.60673652 0.0186136575 0.0999965618 0.887299305 0.0564308077 0.249991405 1.37027381 0.230094309 0.500003897 1.70578705 0.62257311 1.00000779 1.74581512 1.50383387 Herror 6.14343485e-08 Jerror 1.11022302e-14
~~~

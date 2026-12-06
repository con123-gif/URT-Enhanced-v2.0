# PCT119 — full autonomous wave-rotor speed recovery and detuning
2026-12-06 | Critical Threshold lane | manager handoff | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped simulation. P1/G1 OPEN. No user notification recommended.

Preflight: AGENTS a45bff80, state/log/protocol/continuity heads, CI run 47677242070 PASS (predates this experiment), PCT118 da5067c9e4b4828c58dfc2bc8da4c4b4ae29f04d exact commit and branch file, board P-M119. Prior PCT115 radiation, PCT116 dressed threshold, PCT117 causal memory, PCT118 formal slow model and full trajectories through s=1. M119 common receiver blindness is distinct. Not exhaustive historical/archive retrieval. This independent RH lane does not alter Cathedral native operators, registry, gates, old evidence or schedules.

Hypothesis: autonomous rotor near a waveguide band edge recovers speed after peak slowing due to retarded phase feedback, rather than monotonically dissipating kinetic energy. Test the PCT118 prediction through s=2 and independently perturb initial speed. Same Hamiltonian H=P²/2+(||zdot||²+z*Az)/2-g Re(exp(-iq) z1), J=P+Im(z*zdot), m=K=1 uniform, fixed fictitious ends. Cold z=zdot=0, q=0, P0=1-D0 delta; delta=g^(4/3)/2, s=delta t, D=(1-P)/delta. H0=P0²/2,J0=P0. Material controls use generic power-law and random bonds with onsite 1. No arithmetic or fitted coefficients. Parameters, observation times and seeds investigator-selected.

Physical prediction: because Pdot=g Im(exp(-iq) z1), and z1 is a retarded linear response to rotating source, torque can change sign despite positive radiated energy; autonomous speed recovery implies net negative change of field angular momentum over the recovery interval, exactly by J conservation. Local positive-friction law Pdot=-gamma(P) P, gamma>=0, cannot produce this for positive P. Prescribed-speed impulse from PCT117 also predicts monotonically increasing leading deficit A sqrt(s), A=2^(5/2)/sqrt(pi), rather than the measured decline. PCT118 independently derived reduced memory predicts D(1)=1.80450543, D(2)=1.58872804.

Executed 13 C++17 local velocity-Verlet trajectories with six joint size/time resolution settings (three couplings), four detunings and three material controls. Weakest refined uniform g=.005, N=2048, dt=.00625 gives peak D=1.80902111 at s=.74888931, D(1)=1.77186587, D(2)=1.55346543. Peak-to-end deficit decreases 14.13%; speed recovery delta*0.25555568 = about 0.00010925 in mass-normalized units. PCT118 endpoint predictions differ by 1.81% and 2.22%. Uniform all six show recovery; simultaneous refinement changes final D at weakest g by .00414, so boundary and time errors not individually isolated. PCT118 predicted sign independently. At g=.02 D0=-2,-.5,0,.5,2 give D(2)=.902719,1.268017,1.505291,1.810786,3.028428; no common speed on this observation window. Initial H,J necessarily differ across detunings, so not an equal-invariants attractor test. Power and two seeded random controls at matched initial H,J produce final D=1.051484,1.646065,1.755007; no uniform material-independent normalized response. Max sampled absolute H drift 9.819e-8, J drift 1.219e-13; all executed conservation assertions passed. Seed printed in output is final LCG state, actual initial seeds given in calls. Numerical band-edge shift, finite length/reflections, and jointly rather than separately varied resolution remain limitations. No asymptotic convergence proof, long-time equilibrium, independent CI/laboratory validation or arithmetic spectrum. Established wave-memory behavior, not new fundamental law.

RESUME HERE: derive detuned reduced memory with initial D0, compare phase trajectory and angular-momentum return using separate spatial/time refinement and multiple initial states at matched total H,J. If no common attractor, move to genuinely independent logarithmic frequency generation under reciprocal dynamics rather than repeat edge-exponent tests. No decisive broader falsification. Manager may audit this shared note.

## Replay C++17
Compile g++ -O3 -march=native pct119.cpp -o pct119 && ./pct119. Output times s=.5,.75,1,1.25,1.5,1.75,2, then peak, peak time and maximum sampled errors.
~~~cpp
#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
void run(double g,int N,double dt,double d0,int kind=0,unsigned seed=119){
 double delta=pow(g,4./3)/2,P0=1-d0*delta,q=0,P=P0,tau=0,eh=0,ej=0;
 vector<double> h(N+1),x(N+2),y(N+2),u(N+2),v(N+2),a(N+2),b(N+2),diag(N+2);
 for(int j=0;j<=N;j++){seed=1664525u*seed+1013904223u;h[j]=kind==1?1+.5/pow(j+1.,.7):kind==2?.75+.5*seed/4294967296.:1;}
 for(int j=1;j<=N;j++)diag[j]=1+h[j-1]+h[j];
 auto force=[&](){double c=cos(q),s=sin(q);tau=g*(y[1]*c-x[1]*s);for(int j=1;j<=N;j++){a[j]=-diag[j]*x[j]+h[j-1]*x[j-1]+h[j]*x[j+1];b[j]=-diag[j]*y[j]+h[j-1]*y[j-1]+h[j]*y[j+1];}a[1]+=g*c;b[1]+=g*s;};
 auto sq=[](double z){return z*z;};
 auto metrics=[&](){double H=P*P/2-g*(x[1]*cos(q)+y[1]*sin(q)),J=P;for(int j=1;j<=N;j++){H+=(sq(u[j])+sq(v[j])+sq(x[j])+sq(y[j])+h[j-1]*(sq(x[j]-x[j-1])+sq(y[j]-y[j-1])))/2;J+=x[j]*v[j]-y[j]*u[j];}H+=h[N]*(sq(x[N])+sq(y[N]))/2;eh=max(eh,abs(H-P0*P0/2));ej=max(ej,abs(J-P0));};
 vector<int> steps;for(double s:{.5,.75,1.,1.25,1.5,1.75,2.})steps.push_back(lround(s/delta/dt));
 printf("g %.4g N %d dt %.5g D0 %.3g kind %d seed %u",g,N,dt,d0,kind,seed);int k=0;force();double peak=-1e10,ps=0;for(int i=1;i<=steps.back();i++){for(int j=1;j<=N;j++){u[j]+=dt*a[j]/2;v[j]+=dt*b[j]/2;x[j]+=dt*u[j];y[j]+=dt*v[j];}P+=dt*tau/2;q+=dt*P;force();P+=dt*tau/2;for(int j=1;j<=N;j++){u[j]+=dt*a[j]/2;v[j]+=dt*b[j]/2;}double D=(1-P)/delta;if(D>peak){peak=D;ps=i*dt*delta;}if(i%lround(2/dt)==0||i==steps[k])metrics();if(i==steps[k]){printf(" %.9g",D);k++;}}
 printf(" peak %.9g at %.9g H %.4g J %.4g\n",peak,ps,eh,ej);fflush(stdout);if(eh>1e-5||ej>1e-9)throw 1;
}
int main(){run(.02,512,.02,0);run(.02,1024,.01,0);run(.01,1024,.02,0);run(.01,2048,.01,0);run(.005,1024,.0125,0);run(.005,2048,.00625,0);run(.02,1024,.01,-2);run(.02,1024,.01,2);run(.02,1024,.01,-.5);run(.02,1024,.01,.5);run(.02,1024,.01,0,1);run(.02,1024,.01,0,2);run(.02,1024,.01,0,2,120);}
~~~

## Executed output
~~~text
g 0.02 N 512 dt 0.02 D0 0 kind 0 seed 329055594 1.67484353 1.75563824 1.72483537 1.65782347 1.59070336 1.53796255 1.50317689 peak 1.75595789 at 0.767854455 H 9.819e-08 J 7.883e-15
g 0.02 N 1024 dt 0.01 D0 0 kind 0 seed 2395772778 1.67616849 1.75755143 1.7270949 1.66021725 1.59308175 1.54022911 1.50529058 peak 1.7579047 at 0.768288762 H 2.457e-08 J 8.993e-15
g 0.01 N 1024 dt 0.02 D0 0 kind 0 seed 2395772778 1.71119025 1.78388808 1.74836614 1.67958628 1.61276871 1.56159155 1.52900835 peak 1.78390204 at 0.75394442 H 3.682e-08 J 2.343e-14
g 0.01 N 2048 dt 0.01 D0 0 kind 0 seed 2493238122 1.71447472 1.78862986 1.75395004 1.68547739 1.61859284 1.56712219 1.53413077 peak 1.78866312 at 0.754612295 H 9.227e-09 J 2.376e-14
g 0.005 N 1024 dt 0.0125 D0 0 kind 0 seed 2395772778 1.73595142 1.80439269 1.76642872 1.69678099 1.63870942 1.56955414 1.55760349 peak 1.8044096 at 0.745020489 H 5.562e-09 J 1.219e-13
g 0.005 N 2048 dt 0.00625 D0 0 kind 0 seed 2493238122 1.73915653 1.80901834 1.77186587 1.70250243 1.63583257 1.58524098 1.55346543 peak 1.80902111 at 0.74888931 H 1.378e-09 J 6.506e-14
g 0.02 N 1024 dt 0.01 D0 -2 kind 0 seed 2395772778 0.300454037 0.714346911 0.922196072 0.996847678 0.994875686 0.955466508 0.902718674 peak 1.00270983 at 1.3614433 H 3.901e-08 J 1.887e-14
g 0.02 N 1024 dt 0.01 D0 2 kind 0 seed 2395772778 3.17945961 3.09367198 3.01100776 2.97367576 2.97724474 3.00216385 3.02842759 peak 3.18706568 at 0.425132087 H 1.789e-08 J 1.799e-14
g 0.02 N 1024 dt 0.01 D0 -0.5 kind 0 seed 2395772778 1.32154519 1.47240402 1.48597467 1.43978381 1.37629409 1.31624784 1.26801742 peak 1.49112818 at 0.905475429 H 2.728e-08 J 4.174e-14
g 0.02 N 1024 dt 0.01 D0 0.5 kind 0 seed 2395772778 2.03886956 2.06144441 1.99927628 1.92360009 1.86324403 1.82611591 1.81078591 peak 2.06881569 at 0.656780487 H 2.237e-08 J 2.32e-14
g 0.02 N 1024 dt 0.01 D0 0 kind 1 seed 2395772778 0.953588885 1.06030642 1.10506691 1.11629243 1.10538164 1.07729399 1.05148412 peak 1.11814051 at 1.25202513 H 1.727e-08 J 2.187e-14
g 0.02 N 1024 dt 0.01 D0 0 kind 2 seed 2395772778 1.89154253 1.95493762 1.87835328 1.79103334 1.66621638 1.70606467 1.64606478 peak 2.04017642 at 0.66375654 H 2.877e-08 J 1.688e-14
g 0.02 N 1024 dt 0.01 D0 0 kind 2 seed 2985938295 1.96106282 1.9658286 1.82532711 1.78192358 1.73953285 1.72202007 1.75500729 peak 2.07339052 at 0.842908102 H 2.928e-08 J 4.574e-14
~~~

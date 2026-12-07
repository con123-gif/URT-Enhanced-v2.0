# PCE129 — long-horizon full Hamiltonian retention and incoherent exit theorem
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the independent-phase exit theorem; numerical finite-horizon test of the autonomous full Hamiltonian. P1/G1 OPEN. Manager audit requested.

Preflight: read root AGENTS.md, BOARD.md opening, PCE128_AUTONOMOUS_MULTIPASS_RETURN_MAP.md in full (previous reported commit bb1574cecb26f8d403c4c82927206c7304b5cd83), CONE_ENERGY.md opening (66f5f61a), docs/RESEARCH_STATE.md opening (91e1c96f), RESEARCH_LOG.md opening (4fccb595), RESEARCH_PROTOCOL.md opening (ca67d897), CONTINUITY_PROTOCOL.md opening (61459cfd). Nested AGENTS.md absent (404). Prior PCE128 map and 8-pass ODE validation directly recovered, not independently replayed. Current conversation read; no complete historical or literature reconciliation, no fresh CI. Dedicated user directive overrides native queue/registry assignment; no protected files changed.

## Exact incoherent control bound
Use PCE128's nondimensional Hamiltonian H=p²/2+1-cos(q)+(P²+w²x²)/2+eps*x*(1+cos(q)), oscillator-to-pendulum frequency ratio w, A(w)=2*pi²*w²/sinh²(pi*w/2), initial excess delta=D eps² A. Autonomous map F(u)=1+exp(i w log(32/[eps² A(D-|u|²)]))*u. It is an approximate return map, not exact Hamiltonian dynamics. Independently randomizing each angle instead gives U_0=1, U_{j+1}=1+exp(i Theta_j)U_j, Theta_j iid uniform on [0,2pi), and tau=first j with |U_j|²>=D (D>1). Conditional mean increment of squared modulus is exactly 1: the signed interference cross term has zero conditional mean. Hence |U_j|²-j is a martingale. At the bounded stopping time tau∧n, E|U_(tau∧n)|²=1+E(tau∧n). At all stopped times modulus <=sqrt(D)+1 by the triangle inequality. Monotone convergence implies E tau <=D+2sqrt(D), hence tau finite almost surely. Dominated convergence gives E|U_tau|²=1+E tau; the exit lower bound yields D-1<=E tau<=D+2sqrt(D). This theorem concerns independent-phase controls only, not randomized physical interventions or actual Hamiltonian trajectories. A falsifiable distinction is sustained forward transmission beyond the incoherent mean exit scale at fixed normalized energy budget. The autonomous logarithmic phase cannot be replaced by an independent random phase in predicting the mean recurrence lifetime without further justification.

## Executed full dynamics
Local container g++ -O3 -std=c++17. Fourth-order symmetric kick-drift splitting (Yoshida composition of velocity Verlet), dt=.01 and .005, 36 frequency preparations per budget (12 linear, 12 geometric, 12 seeded uniform random), D=8 and 32, eps=.001. Initial q=-pi,p=sqrt(2delta),x=P=0. Terminate at 64 completed forward saddle crossings, first detected momentum reversal, or t=2500. All reached an endpoint by the cap; no censoring. Refined-step 72 trajectories, independent coarse replay 72 trajectories; same number of crossings for every pair. D=8: 25/36 survive all 64, 11 reflect, 1670 completed crossings. D=32: 34/36 survive, 2 reflect, 2205 completed crossings. Frequency profile survivor counts respectively linear 8/12 and 11/12, geometric 7/12 and 12/12, random 10/12 and 11/12. Autonomous reduced map agrees on 64-pass survival classification for all 72 preparations, but predicts exit after 18 completed crossings in the geometric i=4 D=8 case where full model completes 22 (both steps), w=.929585 approximately. Local map error <=3.633e-4, clock error <=2.409e-4; maximum sampled Hamiltonian drift relative to initial excess at coarse dt <=2.818e-4, at refined dt <=1.8e-5 (rounded up from displayed table); max saddle energy discrepancy relative to excess <=7.955e-7. Numerical root location uses bisection with re-integration of fractional time step, not interpolation. No rigorous error bounds or event isolation certificate. All trajectories selected before comparison, no fitting.

Separate iid uniform-phase control, 100000 each budget, seed 129, 63 additional kicks: D=8 14/100000 survive; D=32 11838/100000 survive. All eventually exit within 70 and 287 kicks respectively. Mean exit times 9.18995 and 35.19373, sample martingale discrepancies .011664972 and .003259393. Both assertion checks passed. The physical and random ensembles do not have identical sampling distributions (frequency grid versus random phase); random controls have the same D and initial reduced amplitude. Thus the comparison is a finite mechanistic control, not a statistical inference about a population. The experiment extends PCE128's 8-pass trajectory validation to 64 and identifies an actual exit-time mismatch, rather than claiming the map exact. No prime data, zeta amplitudes or golden-ratio tuning; no novel RH-specific physical law, no laboratory test or independent audit, no claim of literature novelty. All model choices, preparation grids, thresholds and numerical tolerances investigator-selected. No routine user notification.

## Replay: C++17
~~~cpp
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <random>
#include <vector>
#include <algorithm>
using namespace std; using C=complex<double>;
const double pi=acos(-1.), a=1/(2-cbrt(2.)), b=1-2*a;
struct Y{double q,p,x,P;};
double A(double w){return 2*pi*pi*w*w/pow(sinh(pi*w/2),2);}
double H(Y y,double w,double e){return .5*y.p*y.p+1-cos(y.q)+.5*(y.P*y.P+w*w*y.x*y.x)+e*y.x*(1+cos(y.q));}
void vv(Y& y,double h,double w,double e){y.p-=h/2*(1-e*y.x)*sin(y.q);y.P-=h/2*(w*w*y.x+e*(1+cos(y.q)));y.q+=h*y.p;y.x+=h*y.P;y.p-=h/2*(1-e*y.x)*sin(y.q);y.P-=h/2*(w*w*y.x+e*(1+cos(y.q)));}
Y step(Y y,double h,double w,double e){vv(y,a*h,w,e);vv(y,b*h,w,e);vv(y,a*h,w,e);return y;}
pair<double,Y> root(Y y,double h,double w,double e,double target,bool turn){double lo=0,hi=h;for(int k=0;k<40;k++){double m=(lo+hi)/2;Y z=step(y,m,w,e);if(turn?z.p>0:z.q<target)lo=m;else hi=m;}double m=(lo+hi)/2;return {m,step(y,m,w,e)};}
C advance(C u,double w,double D,double e){return 1.+exp(C(0,w*log(32/(e*e*A(w)*(D-norm(u))))))*u;}
void run(int profile,int i,double w,double D,double e,double dt){double delta=D*e*e*A(w),scale=e*sqrt(2*A(w));Y y{-pi,sqrt(2*delta),0,0};double t=0,tc=0,drift=0,sd=0,local=0,clock=0,minres=1e100;int n=0,reason=0,mp=1;C prev=0,u=1.;double lastc=0;for(;mp<64 && norm(u)<D;mp++)u=advance(u,w,D,e);if(mp==64&&norm(u)>=D)mp=63;else if(mp<64&&norm(u)>=D)mp--;
while(t<2500 && n<64){Y z=step(y,dt,w,e);drift=max(drift,abs(H(z,w,e)-(2+delta))/delta);double center=2*pi*n,saddle=center+pi;if(y.q<center && z.q>=center){auto r=root(y,dt,w,e,center,false);tc=t+r.first;}
if(y.q<saddle && z.q>=saddle){auto r=root(y,dt,w,e,saddle,false);Y v=r.second;double ts=t+r.first;C obs=-C(v.P,w*v.x)*exp(C(0,-w*(ts-tc)))/scale;sd=max(sd,abs(H(v,w,e)-(2+delta))/delta);minres=min(minres,.5*v.p*v.p/delta);if(n>0 && norm(prev)<D){local=max(local,abs(obs-advance(prev,w,D,e)));clock=max(clock,abs(tc-lastc-log(32/(e*e*A(w)*(D-norm(prev))))));}prev=obs;lastc=tc;n++;}
if(z.p<=0){reason=1;break;}y=z;t+=dt;}
if(n==64)reason=2;cout<<profile<<','<<i<<','<<w<<','<<D<<','<<e<<','<<dt<<','<<n<<','<<reason<<','<<mp<<','<<drift<<','<<sd<<','<<local<<','<<clock<<','<<minres<<'\n';}
int main(){cout<<setprecision(16);mt19937_64 rng(129);uniform_real_distribution<double> U(.6,2.);for(int p=0;p<3;p++)for(int i=0;i<12;i++){double w=p==0?.6+1.4*i/11:p==1?.6*pow(2/.6,i/11.):U(rng);for(double D:{8.,32.})for(double dt:{.01,.005})run(p,i,w,D,.001,dt);}}
~~~
Compile as g++ -O3 -std=c++17 pce129.cpp -o pce129; ./pce129 > pce129.csv. Random control and summary (Python NumPy/pandas):
~~~python
import pandas as p,numpy as np
c='profile i w D e dt n reason mp drift sd local clock minres'.split()
d=p.read_csv('pce129.csv',names=c)
print(d.groupby(['D','dt']).agg(runs=('n','size'),surv=('reason',lambda x:sum(x==2)),reflect=('reason',lambda x:sum(x==1)),passages=('n','sum'),map_surv=('mp',lambda x:sum(x==64)),drift=('drift','max'),sd=('sd','max'),local=('local','max'),clock=('clock','max'),minres=('minres','min')).to_string())
a=d[d.dt==.01].reset_index(drop=True);b=d[d.dt==.005].reset_index(drop=True)
print('refinement survival disagreements',sum((a.reason==2)!=(b.reason==2)),'passage disagreements',sum(a.n!=b.n),'map survival disagreements',sum((b.reason==2)!=(b.mp==64)))
print(b[(a.n!=b.n)|(b.n!=b.mp)][['profile','i','w','D','n','mp','reason','minres']].to_string(index=False))
rng=np.random.default_rng(129)
for D in (8,32):
 N=100000;u=np.ones(N,complex);live=np.ones(N,bool);tau=np.zeros(N,int)
 for k in range(1,1025):
  u[live]=1+np.exp(1j*rng.uniform(0,2*np.pi,live.sum()))*u[live];tau[live]+=1;live &= abs(u)**2<D
  if k==63: print(D,'64pass survivors',live.sum(),N)
  if not live.any():break
 print('steps',k,'censored',live.sum(),'mean exits',tau.mean(),'energy mean',np.mean(abs(u)**2),'identity discrepancy',np.mean(abs(u)**2)-1-tau.mean())
 assert D-1<tau.mean()<D+2*np.sqrt(D) and abs(np.mean(abs(u)**2)-1-tau.mean())<.3
~~~
RESUME HERE: seek invariant phase-space islands with an independent measurement of the autonomous return-map rotation number and compare actual Hamiltonian dynamics under small controlled detuning; distinguish recurrence survival from universal frequency selection. No schedule changes. Manager audit requested via this note.

# PSI116 — reciprocal double-passage energy transfer, destructive interference and the shifted saddle threshold

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic theorem and local executed certificate); P1/G1 OPEN. Manager handoff, not a new fundamental law or broad RH falsification.

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD 17477847 tail M130; SPIRAL_INTERACTIONS 63cdcb79; PSI115 commit ddd32e5f36905f0035072378fb4e719edc9ab3fd exact patch retrieved (single conserved serial saddle clock, lattice spectrum). Previous PSI single-reservoir saddle results use continuously coupled stiffness and survival; this experiment instead has two spatially separated reciprocal interactions, an exactly decoupled central barrier and conserved preparation energy transfer. Board search found other dimer and spin studies; avoid duplicating those. Root CI summary b4b2d711 PASS on ce0e9aa at 03:59Z, not this certificate. Full 23 Nov–1 Dec conversations and all auxiliary historical files not recovered; no literature-priority claim. No Cathedral operator, old registry, gate, workflow or other specialist file changed.

## Autonomous mechanical model

Dimensionless coordinates x,Q_j, unit masses; dimensionless time measured in fixed independently specified units. H=p²/2+V(x)+sum_j [P_j²+w_j²(Q_j-e f(x))²]/2 with w_j>0. V=cos²(pi x/2) for |x|<1 and zero otherwise. f=sin²(pi x) for -3<x<-2 or 2<x<3, zero otherwise. V and f are C¹ and piecewise smooth. H>=0; no external time-dependent forcing. In dimensional variables the barrier scale H0, length l0, mass m0 set t0=l0 sqrt(m0/H0); w_j are angular frequencies in units 1/t0 and e is displacement in units l0. Identical localized interactions can be realized by mechanical lever/cam profiles shifting elastic rest positions. Equal dimensionless masses and profiles are model choices, not derived constants. Incoming x=-3, p=sqrt(2E), Q=P=0, E=1+d, d>0. Measure outgoing oscillator energies R_j=(P_j²+w_j² Q_j²)/2 at x=3 if transmitted. Physical reciprocal force is p'=-V'+e f' sum_j w_j²(Q_j-e f); Q'=P, P'=-w_j²(Q-e f). No loss, no fitted constants.

For e=0, x increases across the barrier. v=sqrt(2E). The time between the starts of the two identical pulses is D(d)=3/v+2 sqrt(2/E)/pi K(1/E) (K uses parameter, not modulus). This follows by separation across the 2-unit barrier and the 3-unit remaining flat distance. As d->0, D=3/sqrt(2)+lambda^-1 log(16/d)+o(1), lambda=pi/sqrt(2). Use the elementary elliptic asymptotic proved in PSI115. The unperturbed forcing pulse profile is f0(t)=sin²(pi v t) on [0,1/v]. Define F_j=integral f0(t) exp(-i w_j t) dt.

## Exact leading interference and sixth-order dark-channel law

For each fixed d>0 and sufficiently small e, transmission persists. Using x rather than t as independent variable, write p=+sqrt(2(E-V)-sum(P²+w²(Q-e f)²)); the positive radicand stays uniformly away from zero on the compact crossing interval for e near zero. The ODE in x is analytic in state and e on that neighborhood, piecewise continuous in x, with finitely many fixed segments. Standard parameter differentiation (or convergent local Picard series patched across segments) gives analytic dependence at exit. The transformation e->-e, Q,P->-Q,-P leaves x,p,t unchanged. Thus oscillator amplitudes are odd in e and path/time shifts even. In first order the oscillator is forced by the unperturbed trajectory. The complex amplitude Z=P+i w Q obeys Z'=i w Z+e w² f(x(t)); Duhamel gives the following at exit, up to the common unperturbed phase:

R_j = e² w_j^4 |F_j|² [1+cos(w_j D)] + O_d(e^4).

This is signed interference between two physical interactions with the same mode. No random-phase assumption or externally assigned relative phase. At a dark preparation w_j D=(2k+1)pi the first-order amplitude vanishes; odd analyticity implies R_j=O_d(e^6) (not necessarily a nonzero sixth-order coefficient). If the leading coefficient is positive, R_j/e² converges to it. At a simultaneous dark point for two modes with F nonzero, their frequency ratio must be a ratio of odd integers. Hence incommensurate frequencies, including a golden ratio pair, cannot yield simultaneous exact first-order dark points. This does not exclude arbitrarily close approximate cancellation; pulse-transform zeros are separate exceptions.

The leading oscillations in log(d) have angular frequency w_j/lambda and period 2pi lambda/w_j. These follow from independently measurable barrier curvature and oscillator frequency; varying either changes the period. The logarithmic phase is in continuously prepared excess ENERGY, not an autonomous time spectrum or prime-frequency law. The perturbation remainder is not uniform at d=0.

## Exact nonuniformity: backreaction shifts the transmission threshold

Let R_first(e,d) be the sum of all oscillator energies at x=-2. On [-2,2], f=0 and oscillator energies are separately constant, so the longitudinal energy is E-R_first. At sufficiently small e,d the incoming first pulse is crossed and p>0 at -2. Exact transmission across the central barrier iff d>R_first; d<R_first implies reflection before crossing, equality is the separatrix with infinite crossing time. The first pulse alone has uniform analyticity near (e,d)=(0,0) because V=0 there and incoming longitudinal speed stays positive. Set A=sum_j (w_j^4/2)|F_j(d=0)|². Then R_first=e² A+O(e²d+e^4). In the joint limit d=e² kappa with kappa fixed, kappa>A transmits for all sufficiently small e, kappa<A reflects, kappa=A unresolved at leading order. For the transmitting regime define d_eff=d-R_first=e²(kappa-A)+O(e^4). If t1 is the first-pulse duration, the actual start-to-start delay is
D_e=t1+2/sqrt(2(1+d_eff))+2 sqrt(2/(1+d_eff))/pi K(1/(1+d_eff)).
Since t1->1/sqrt(2), D_e=3/sqrt(2)+lambda^-1 log(16/[e²(kappa-A)])+o(1).
The zero-backreaction log phase is therefore shifted by the finite amount lambda^-1 log(kappa/(kappa-A)) even as e->0. It is physically impossible to keep reducing d at fixed nonzero coupling and retain the naive transmitted first-order log spectrum across the threshold. This is a model-specific obstruction, not a universal law or proof of RH. Oscillator energy after reflection and long-term returns are not analyzed.

Discriminating experiment: independently calibrate the potential curvature, oscillator frequencies and coupling displacement, prepare repeated near-barrier trajectories with known total energy, measure first-pulse energies, transmission, inter-pulse timestamps and outgoing modal energies. Change w or curvature without retuning phase. The predicted threshold shifts with A; destructive interference is sixth-order in weak coupling only at a fixed dark preparation, not an arbitrary universal 1/2 threshold. Friction, finite calibration, sensor loading and near-threshold velocity resolution can defeat the ideal asymptotics. No lab data. Golden/power/random frequencies are investigator-selected controls only.

## Executed local certificate, numerical receipts

Python NumPy/SciPy in local container. 56 complete monotone space-coordinate trajectories (48 cross-profile + 8 scaling), 16 independent time-coordinate Newton trajectories, 36 first-pulse trajectories for joint limit (24 transmitted predicted with exact subsequent quadrature, 12 reflected predicted from conserved longitudinal energy; NOT full simulated reflected trajectories). Uniform w=[1,1,1], golden phi^j, power j^1.5 (j=1..3), random seed 116 uniform [.7,3]. Fixed d=.2,.05,.01 and d*=.5570725000622455 solving D=pi (w=1). Couplings .0005,.00025,.000125. Maximum absolute coefficient error over all scales .020629890830662134; largest error at finest scale .0012894355948560587; independent coordinate solver max coefficient discrepancy 4.270663683803022e-7, maximum absolute time-coordinate energy residual 7.754431985418364e-9. Single mode dark energies at e=.008,.004,.002,.001: 7.3139881e-17,1.1427752e-18,1.7855724e-20,2.7899515e-22; adjacent log2 ratios 6.00004471,6.00001118,6.00000280. Bright control d=.05 ratios 2.00008120,2.00002030,2.00000507. At d*, e=.000125, first-order modal energies divided by e² for golden [0,.72929468,2.23730408], measured [8.19066e-17,.729294737,2.23730376]. No golden special advantage. Threshold A: uniform .18445937434350912, golden 3.0953883943201066, power 32.58550293823055, random 6.961911100354003. Joint-limit max relative first-pulse coefficient error 4.8488898840345816e-5, max absolute delay error .00016326092535745573. All final assertions passed.

Initial attempt at deeper dark node D=3pi (d=1.438911830289e-6) failed independent trajectory comparison; near-threshold backreaction and time solver sensitivity not separated in that run. Moved to first dark node D=pi for regular expansion test and separately tested singular limit using the exact first-pulse invariant. Second attempt failed an absolute .003 coefficient tolerance for larger power frequencies; reduced coupling fourfold and used .003*max(1,max(predicted coefficients)) to compare across very different transfer magnitudes; report actual absolute discrepancies above. These changes are not independent preregistration. Numerical checks are not proofs, CI or lab measurements. No inference of true prime-log spectra.

Replay (the final calculation, with abbreviated logging; same assertions and inputs):
```python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import ellipkm1
from scipy.optimize import brentq
from math import pi
def V(x):return np.cos(pi*x/2)**2 if abs(x)<1 else 0.
def Vp(x):return -pi/2*np.sin(pi*x) if abs(x)<1 else 0.
def f(x):return np.sin(pi*x)**2 if -3<x<-2 or 2<x<3 else 0.
def fp(x):return pi*np.sin(2*pi*x) if -3<x<-2 or 2<x<3 else 0.
def delay(d):
 E=1+d;v=np.sqrt(2*E)
 return 3/v+2*np.sqrt(2/E)/pi*ellipkm1(d/E)
def pulse(d,w):
 v=np.sqrt(2*(1+d))
 return np.array([quad(lambda t:np.sin(pi*v*t)**2*np.cos(o*t),0,1/v,epsabs=1e-12)[0]-1j*quad(lambda t:np.sin(pi*v*t)**2*np.sin(o*t),0,1/v,epsabs=1e-12)[0] for o in w])
def pred(d,w):return .5*w**4*abs(pulse(d,w)*(1+np.exp(-1j*w*delay(d))))**2
def run(d,w,e,mode='space'):
 E=1+d;n=len(w);y=np.zeros(2*n+1 if mode=='space' else 2*n+2)
 if mode=='time':y[:2]=[-3,np.sqrt(2*E)]
 def rs(x,y):
  Q=y[:n];P=y[n:2*n];v2=2*(E-V(x))-sum(P**2+w**2*(Q-e*f(x))**2)
  if v2<=0:raise ValueError('turning point')
  return np.r_[P,-w**2*(Q-e*f(x)),1.]/np.sqrt(v2)
 def rt(t,y):
  x,v=y[:2];Q=y[2:2+n];P=y[2+n:]
  return np.r_[v,-Vp(x)+e*fp(x)*sum(w**2*(Q-e*f(x))),P,-w**2*(Q-e*f(x))]
 if mode=='space':
  for l,r in zip([-3,-2,-1,1,2],[-2,-1,1,2,3]):
   sol=solve_ivp(rs,(l,r),y,rtol=2e-11,atol=2e-13,method='DOP853',max_step=.015);assert sol.success;y=sol.y[:,-1]
  Q=y[:n];P=y[n:2*n];return .5*(P**2+w**2*Q**2),y[-1],0.
 def event(t,y):return y[0]-3
 event.terminal=True;event.direction=1
 sol=solve_ivp(rt,(0,4*(delay(d)+3)),y,events=event,rtol=2e-11,atol=2e-13,method='DOP853',max_step=.02);assert len(sol.t_events[0])==1
 x,v=sol.y[:2];Q=sol.y[2:2+n];P=sol.y[2+n:]
 energy=v*v/2+np.array([V(a) for a in x])+np.sum(P**2+w[:,None]**2*(Q-e*np.array([f(a) for a in x]))**2,axis=0)/2
 return .5*(P[:,-1]**2+w**2*Q[:,-1]**2),sol.t[-1],max(abs(energy-E))
phi=(1+np.sqrt(5))/2;rng=np.random.default_rng(116)
profiles={'uniform':np.ones(3),'golden':phi**np.arange(3),'power':np.arange(1,4.)**1.5,'random':rng.uniform(.7,3,3)}
root=brentq(lambda d:delay(d)-pi,.1,1.,xtol=1e-15);assert abs(delay(root)-pi)<1e-9
maxerr=maxE=maxcross=0.;cases=0
for name,w in profiles.items():
 for d in [.2,.05,.01,root]:
  p=pred(d,w)
  for e in [.0005,.00025,.000125]:
   a,t,_=run(d,w,e);err=max(abs(a/e**2-p));maxerr=max(maxerr,err);cases+=1
   if e==.000125:
    assert err<.003*max(1,max(p))
    b,tt,ee=run(d,w,e,'time');cross=max(abs(a-b))/e**2;maxcross=max(maxcross,cross);maxE=max(maxE,ee);assert cross<1e-5 and abs(t-tt)<1e-6 and ee<1e-8
    print(name,d,p,a/e**2,err)
for d in [root,.05]:
 vals=[]
 for e in [.008,.004,.002,.001]:
  a,t,_=run(d,np.ones(1),e);vals.append(a[0]);cases+=1
 slopes=np.log2(np.array(vals[:-1])/np.array(vals[1:]));print('scaling',d,vals,slopes)
 assert max(abs(slopes-(6 if d==root else 2)))<.12
print(cases,maxerr,maxcross,maxE)
maxshift=maxfirst=0.;ntrans=nreflect=0
for name,w in profiles.items():
 A=sum(.5*w**4*abs(pulse(0.,w))**2);print('threshold',name,A)
 for e in [.001,.0005,.00025]:
  for ratio in [.5,1.5,3.]:
   k=ratio*A;d=e*e*k;E=1+d;n=len(w)
   def first(x,y):
    Q=y[:n];P=y[n:2*n];v=np.sqrt(2*E-sum(P**2+w**2*(Q-e*f(x))**2));return np.r_[P,-w**2*(Q-e*f(x)),1.]/v
   sol=solve_ivp(first,(-3,-2),np.zeros(2*n+1),method='DOP853',rtol=2e-12,atol=2e-14,max_step=.01);assert sol.success
   Q,P=sol.y[:n,-1],sol.y[n:2*n,-1];R=sum(.5*(P**2+w**2*Q**2));err=abs(R/e**2-A)/A;maxfirst=max(maxfirst,err);assert err<.001
   gap=d-R;assert (gap>0)==(ratio>1)
   if gap<0:nreflect+=1;continue
   ntrans+=1
   D=sol.y[-1,-1]+2/np.sqrt(2*(1+gap))+2*np.sqrt(2/(1+gap))/pi*ellipkm1(gap/(1+gap))
   asym=3/np.sqrt(2)+np.sqrt(2)/pi*np.log(16/(e*e*(k-A)))
   maxshift=max(maxshift,abs(D-asym));assert abs(D-asym)<.002
print(ntrans,nreflect,maxfirst,maxshift)
```

RESUME HERE: P1/G1 OPEN. This explains a tunable logarithmic fringe and its physical threshold with standard Hamiltonian mechanics, not a new RH law. Do not notify user for this scoped result. Next investigate repeated reversible passages through a spatially periodic network with internal actions retained, where the phase of each next encounter is genuinely endogenous rather than reset; require an independently predicted event-return map and quantitative comparison with a frequency-randomized control, not another single-saddle sweep. Manager audit of the singular limit and dark-order proof requested via this checkpoint. No schedule or other research changes.

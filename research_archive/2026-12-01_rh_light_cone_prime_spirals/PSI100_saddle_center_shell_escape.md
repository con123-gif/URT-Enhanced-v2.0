# PSI100 — stable storage eliminates the fixed-energy escape cutoff and modulates the tail
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated linear local Hamiltonian and shell ensemble. P1/G1 open. Manager handoff; not a fundamental discovery notification.

Preflight: root AGENTS.md blob a45bff80, BOARD.md through M112 blob 3b48bd13, opening RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol ca67d897, continuity 61459cfd, SPIRAL_INTERACTIONS tail 63cdcb79, and exact PSI99 patch dddc716df281b962dd74e595f2aee75eeaf8ee6a read. M112 assigns this lane many-channel escape; I111 is a different near-saddle flux ensemble. PSI99 proves a finite shell cutoff for fully unstable separable channels. Here the physical-coordinate force matrix is dense reciprocal, has stable as well as unstable eigenvectors, and the detector measures total Euclidean displacement rather than individual coordinate crossing. Recovered prior Nov 30/Dec 1 arithmetic/golden-tunnel discussions and latest manager summary via conversation retrieval; no matching shell-tail result retrieved, historical search incomplete. No native Cathedral operator claimed. No old archives, gates, board, workflows, registry, or schedule changes. No current CI receipt read or claimed.

## Exact model and bounds
Unit-mass coordinates x,p in R^d, H=(|p|²-x^T K x)/2, K real symmetric with positive eigenvalues lambda_i² (i=1..r) and negative eigenvalues -omega_j² (j=1..m), d=r+m. Equations x'=p, p'=Kx conserve H exactly. Dense orthogonal rotations of K create reciprocal coordinate couplings, but normal-mode actions remain independent: there is no nonlinear redistribution between normal modes. This is a local model up to first exit of |x|=R; a smooth confining continuation can be added outside without changing that observable. Dimensional units lambda,omega inverse time, p velocity, R length, H energy per unit mass. No prime frequencies or zeta inputs. Start x=0 and p isotropic on |p|=P>0, fixed H=P²/2; not the full microcanonical ensemble. Write u_i unstable and v_j stable initial velocities. Let a_i(t)=sinh(lambda_i t)/lambda_i and b_j(t)=sin(omega_j t)/omega_j. The detector norm squared is sum_i u_i² a_i² + sum_j v_j² b_j². First exit D=inf{t>=0: |x(t)|>=R}. Assume P/omega_min<R.

For r=d, all a_i increase, |x(t)|>=P sinh(lambda_min t)/lambda_min; hence D<=asinh(lambda_min R/P)/lambda_min. For r=0, |x(t)|<=P/omega_min<R forever. For 0<r<d, u=0 never escapes, while any u!=0 eventually escapes. For any finite t, the event sum_i a_i(t)² u_i² < R²-P²/omega_min² is sufficient for survival (monotone unstable terms, bounded stable terms), and sum_i a_i(t)²u_i²<R² is necessary. Projection of an isotropic d-dimensional sphere onto r coordinates has density f(u)=f0(1-|u|²/P²)^(m/2-1), f0=Gamma(d/2)/(Gamma(m/2) pi^(r/2) P^r) for |u|<P, by normalized Gaussian or sphere slicing. For large t, both comparison ellipsoids shrink to zero, so their probabilities are asymptotic to f0 V_r (radius²)^(r/2)/prod a_i(t), where V_r=pi^(r/2)/Gamma(1+r/2). Consequently survival is positive for every finite t, almost surely eventually zero trajectory survival, and lim -log Pr(D>t)/t=sum_i lambda_i. The set of permanently confined directions has zero shell measure. This is a sharp counterexample to generalizing a finite cutoff from the independent, fully unstable PSI99 model to mixed-sign Hessians, not a falsification of RH-as-physics.

## Exact asymptotic phase modulation, common stable frequency
If all stable frequencies equal omega, set b=sin(omega t)/omega, N(t)=R²-P² b²>0, B_i(t)=a_i²-b²>0 for t>0 (sinh(lambda t)/lambda>t>=|sin(omega t)|/omega). Survival iff sum B_i(s)u_i²/N(s)<1 for every 0<=s<=t (boundary equality measure zero). If P²/[omega(R²-P²/omega²)]<2 min lambda_i, then |N'/N| bounded by the left side; B_i'/B_i -> 2 lambda_i. Thus each ratio B_i/N increases eventually and diverges. Earlier bounded ratios on a compact interval eventually fall below endpoint ratios (extend continuously to zero). For all sufficiently late t the endpoint ellipsoid alone exactly determines survival, not just instantaneous occupancy. Its axes c_i=sqrt(N/B_i). Density tends uniformly to f0 on this shrinking ellipsoid, so
Pr(D>t) = f0 V_r prod(2 lambda_i) [R²-(P²/omega²)sin²(omega t)]^(r/2) exp(-t sum lambda_i) (1+o(1)).
This tail has nonconstant periodic prefactor even at fixed total energy, with peak-to-zero-phase ratio (1-P²/(omega² R²))^(r/2), period pi/omega, independent of coordinate rotation. Rate depends only on unstable curvatures; modulation is controlled by independent stable frequency and detector radius. These are dimensionally meaningful measurable predictions, not a logarithmic prime hierarchy. The survival is a decreasing probability (not a signed amplitude); the exponential rate and periodic prefactor are compatible by the derivative condition. For heterogeneous stable frequencies the bounds above still apply but no common-frequency prefactor asserted here. Golden, power-law and random controls show the same mechanism. No universal 1/2 exponent; arbitrary rate units and curvature choices enter.

## Executed local certificate
Python NumPy/SciPy, seed 10006, OPENBLAS_NUM_THREADS=1. Five mixed configurations, dense random orthogonal physical-coordinate rotations, common stable frequency per configuration. 150,000 importance and 150,000 direct sphere vectors per mixed configuration; 300,000 further all-unstable vectors, 1.8 million sampled vectors total. Direct survival through t=3 used 301 sampled instants, not continuous certification of every trajectory. Twenty late importance integrals (same vectors reused four times per configuration) and 30 physical-coordinate DOP853 trajectories with timestep control. All assertions passed. Max relative asymptotic discrepancy 1.4211e-14 at deliberately late times (roundoff regime; not a rare-event direct measurement); max ODE first-crossing discrepancy 1.6964e-13, max absolute H drift 1.5987e-14. Direct sampled path/endpoint survival discrepancy zero across five at t=3. Scaled survival at zero/peak phase: equal 16/12, golden 16/12.6942148760, power 156.767343538/90.1177025554, random 25.1004479780/21.3873639576, one unstable 2.16450722605/1.96766551659. Golden ratio of prefactors .79338842975, power .57484996889. Direct t=3 survival .0401466667,.0198133333,.0006066667,.0377733333,.1706666667 respectively. Fully unstable controls cutoff bounds 1.443635475 and 1.693288557; all-stable control maximum radius 1.111111111<R=2 (analytic bound only). For one unstable, reducing its initial velocity norm .4 to .004 increases measured exit 2.53281 to 7.93462; stable modes hold almost all initial energy. No full return trajectory or nonlinear energy-transfer experiment performed. The chosen detector is spherical and differs from PSI99 rectangular detector, so quantitative cutoff values are not direct matched comparison; the all-unstable controls here fix that difference. No laboratory validation, independent audit or novelty claim. Model parameters/seed/detector chosen for controls, not fitted to arithmetic.

Executed replay:
~~~python
import numpy as np
from scipy.special import gamma
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(10006)
phi=(1+np.sqrt(5))/2
P=1.; R=2.
sets=[('equal',np.array([1.,1.]),1.,4),('golden',np.array([1/phi,phi]),1.1,4),('power',np.sqrt(np.arange(1,4.)),.9,5),('random',rng.uniform(.6,1.7,2),1.3,5),('one',np.array([.85]),1.2,2)]
maxratio=maxpath=maxenergy=maxdirect=0.; nmc=150000; count=0; odecount=0
for name,lam,w,d in sets:
 r=len(lam); m=d-r; assert m>0 and P/w<R
 Q,_=np.linalg.qr(rng.normal(size=(d,d))); K=(Q*np.r_[lam**2,-np.full(m,w*w)])@Q.T
 assert np.max(abs(K-np.diag(np.diag(K))))>1e-4
 a=lambda t: np.sinh(np.asarray(t)[...,None]*lam)/lam
 b=lambda t: np.sin(w*np.asarray(t))/w
 N=lambda t:R*R-P*P*b(t)**2
 D=lambda t:a(t)**2-b(t)[...,None]**2
 c=lambda t: np.sqrt(N(t)[...,None]/D(t))
 f0=gamma(d/2)/(gamma(m/2)*(np.pi**(r/2))*P**r); V= np.pi**(r/2)/gamma(r/2+1)
 z=rng.normal(size=(nmc,r));z/=np.linalg.norm(z,axis=1)[:,None];z*=rng.random(nmc)[:,None]**(1/r)
 p=rng.normal(size=(nmc,d));p*=P/np.linalg.norm(p,axis=1)[:,None];u=p[:,:r]
 times=np.linspace(0,3,301);mx=np.zeros(nmc)
 for t in times:
  mx=np.maximum(mx,np.sum(u*u*D(t),axis=1)+P*P*b(t)**2)
 direct=np.mean(mx<R*R); endpoint=np.mean(np.sum(u*u*D(3),axis=1)+P*P*b(3)**2<R*R);maxdirect=max(maxdirect,abs(direct-endpoint))
 for t in [12*np.pi/w,12.5*np.pi/w,13*np.pi/w,13.5*np.pi/w]:
  axes=c(t); assert np.max(axes)<P
  grid=np.linspace(.001,t,2001); assert np.all(c(grid)>=axes*(1-1e-12))
  y=z*axes; prob=f0*V*np.prod(axes)*np.mean((1-np.sum(y*y,axis=1)/P**2)**(m/2-1))
  pred=f0*V*np.prod(2*lam)*N(t)**(r/2)*np.exp(-sum(lam)*t)
  err=abs(prob/pred-1);maxratio=max(maxratio,err);assert err<1e-10
  print(name,'t',t,'scaled S',prob*np.exp(sum(lam)*t),'ratio',prob/pred)
  count+=1
 for eps in [.4,.04,.004]:
  pu=np.ones(r)*eps/np.sqrt(r); ps=np.ones(m)*np.sqrt(P*P-eps*eps)/np.sqrt(m); p0=Q@np.r_[pu,ps]
  norm2=lambda t: np.sum(pu*pu*a(t)**2)+np.sum(ps*ps)*b(t)**2
  grid=np.linspace(0,30,3001); ix=np.flatnonzero(norm2(grid)>=R*R)[0]; target=brentq(lambda t:norm2(t)-R*R,grid[ix-1],grid[ix])
  def ev(t,z):return np.dot(z[:d],z[:d])-R*R
  ev.terminal=True;ev.direction=1
  for step in [.08,.04]:
   sol=solve_ivp(lambda t,z:np.r_[z[d:],K@z[:d]],[0,target+.2],np.r_[np.zeros(d),p0],events=ev,rtol=2e-12,atol=2e-14,max_step=step,method='DOP853');assert sol.success and len(sol.t_events[0])==1
   e=np.abs(sol.t_events[0][0]-target);H=(np.sum(sol.y[d:]**2,axis=0)-np.einsum('it,ij,jt->t',sol.y[:d],K,sol.y[:d]))/2
   he=max(abs(H-P*P/2));maxpath=max(maxpath,e);maxenergy=max(maxenergy,he);assert e<2e-9 and he<2e-9;odecount+=1
  print(name,'eps',eps,'exit',target)
 print(name,'direct survival at 3',direct,endpoint,'prefactor peak/zero',((R*R-P*P/w**2)/R**2)**(r/2))
for lam in [np.ones(4),np.array([.6,1.,1.4,1.8])]:
 cutoff=np.arcsinh(R*min(lam)/P)/min(lam)
 p=rng.normal(size=(nmc,len(lam)));p/=np.linalg.norm(p,axis=1)[:,None];assert np.min(np.sum(p*p*(np.sinh(lam*cutoff)/lam)**2,axis=1))>=R*R-1e-12
 print('all unstable bound',cutoff)
print('all stable upper radius',P/.9)
print('MAX',maxratio,maxpath,maxenergy,maxdirect,'asymptotic evaluations',count,'ODE',odecount)
~~~

RESUME HERE: P1/G1 open. Manager should audit exact first-exit ellipsoid and projection density, distinguish normal-mode separation from reciprocal nonlinear exchange. Next attempt: genuinely nonlinear interaction transferring energy out of initially stable modes (e.g. quartic coupling with invariant center manifold or forced symmetry breaking); test whether the long-dwell tail is determined by transverse instability rather than by curvature alone. Avoid duplicate scalar saddle Floquet tests in SPIRAL_INTERACTIONS; use multiple stable/unstable modes and actual energy exchange. No fundamental RH evidence, no notification or schedule change.

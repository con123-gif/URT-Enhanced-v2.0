# PSI112 — orientation of the preparation flux changes the measured escape exponent
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model formula and transform theorem; P1/G1 OPEN. Manager handoff; no fundamental discovery notification.

Preflight: root AGENTS.md; RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd opening portions; BOARD 264186f3 through M125, SPIRAL_INTERACTIONS and SCATTERING tails. Native CI summary dd3d77d1 reports PASS 23:08Z for 2495d92, not this result. Recovered conversation search identified PSI99/100 and I111 (different saddle-crossing flux result, not independently reread this cycle). Exact PSI99 patch dddc716df281b962dd74e595f2aee75eeaf8ee6a and PSI100 patch ef5771dbf4eac941b06b8645689e8b80e7c3e589 fetched. PSI99 compares box and fixed kinetic-energy shell preparations with independent saddle coordinates; PSI100 has mixed-sign Hessian, stable storage and a periodic prefactor. PSI111 598f03c04f66f8b2ebb59b93a8fc345b47d68dfc has variable LC geometry. New here: a directional flux-biased, fixed-total-energy preparation with a stable reservoir not included in escape detector; pure unstable coupled-coordinate dynamics, exact late ellipsoid integral, directional tail discontinuity and real-only poles of the residence-time response. Historical retrieval incomplete; no universal novelty claim. M125 retains many-channel escape lane. No native Cathedral operator or protected gate changes.

## Model and measurement
Unit masses, H=(|p|²-x^T K x)/2 + (v²+w² y²)/2, K=Q diag(lambda_i²) Q^T positive definite, Q orthogonal and w>0. Autonomous x'=p, p'=Kx, y'=v, v'=-w²y; H conserved. A dense K gives reciprocal physical-coordinate forces, though eigenmode energies and reservoir energy are separately conserved. Detector measures |x|=R only. Ideal local quadratic saddle valid up to detector; no claim about indefinite trajectories outside. Physical lambda,w have inverse-time units, x,R length, p velocity and H energy per unit mass. Total initial energy P²/2 with x=0. For conditional reservoir phase-space density at that energy, integrating delta((|p|²+v²+w² y²-P²)/2) over y,v gives constant 2pi/w for |p|<P. Thus uniform velocity ball is the conditional position-slice marginal. Introduce a directional preparation port with unit normal n in normal-mode coordinates, taking positive crossing flux (n dot u)_+, u=Q^T p. This is a reset at the saddle center with a specified flux-weighted velocity distribution, or the limiting narrow-aperture crossing law conditional on all tangential positions zero; NOT an unrestricted stationary microcanonical passage process. Compare uniform conditional sampling with flux weighting and rotate port while retaining H and detector. No prime delays, amplitudes, golden frequencies, or RH premise.

Let a_i(t)=R lambda_i/sinh(lambda_i t). Since |x(t)|²=sum u_i²(sinh(lambda_i t)/lambda_i)² strictly increases for nonzero u, survival up to t iff sum (u_i/a_i)²<1. When max a_i<=P, this ellipsoid lies inside ball. Changing variables u=diag(a) z in numerator of the normalized flux integral, rotational invariance gives integral_{|z|<1}(n dot diag(a) z)_+ dz=C_d ||diag(a)n|| with C_d=integral_{|z|<1}(z_1)_+ dz>0. Denominator C_d P^(d+1). EXACT:
S_n(t)=Pr(D>t)= [prod a_i(t)] sqrt(sum n_i² a_i(t)²)/P^(d+1).
Uniform conditional sampling instead gives prod a_i/P^d. No approximation or assumption about independent momenta in the flux result. Thus late rate gamma_n=sum lambda_i+lambda_*, lambda_* = min{lambda_i:n_i !=0}. Prefactor = prod(2R lambda_i)*(2R lambda_*) sqrt(sum_{lambda_i=lambda_*} n_i²)/P^(d+1). Uniform rate sum lambda_i. Rotate port without changing physical force or total energy; if smallest eigenvalue is simple, any nonzero component on that eigendirection fixes its asymptotic rate, but setting it exactly zero changes the rate discontinuously. Finite-time probabilities remain continuous in n. If only two components n_s=eps,n_f=sqrt(1-eps²) have distinct lambda_s<lambda_f, their contributions to the squared flux factor become equal at t_cross solving eps lambda_s/sinh(lambda_s t)=sqrt(1-eps²)lambda_f/sinh(lambda_f t). As eps approaches 0, t_cross=[log(lambda_f sqrt(1-eps²)/(lambda_s eps))]/(lambda_f-lambda_s)+o(1). This follows by the large-time sinh asymptotic and strict monotonicity of sinh(lambda_f t)/sinh(lambda_s t) (z coth z strictly increasing). For sufficiently small eps the unique positive crossing exists. This is a physical selection/measurement distinction: observed late rate can depend discontinuously on which slow direction the preparation excites, while finite observation time smooths that discontinuity. No intrinsic rate 1/2.

## Actual exit-response transform
Single-trigger residence-time survival S_n, not an equilibrium stationary correlation or a field scattering matrix. Its causal Laplace transform has a meromorphic continuation with only possible real negative poles. Proof: for each a_i=2R lambda_i exp(-lambda_i t)/(1-exp(-2lambda_i t)), take t>=T sufficiently late. Factor exp(-lambda_* t) from square root and its positive constant prefactor. Remaining square-root argument is 1+B(t) with B an absolutely convergent series of real decaying exponentials, generated by 2lambda_i and positive gaps 2(lambda_j-lambda_*) among visible modes. The terms at lambda_* have been grouped into the leading constant; zero gaps are omitted. Their coefficients are finite and the sum of absolute weighted coefficients at T can be made <1 by increasing T. Binomial expansion then converges absolutely in the weighted series norm (multiplication via convolution). Product with the geometric expansions of all a_i has same property. Hence S_n(t)=sum_{nu in G} c_nu exp(-(gamma_n+nu)t), where G is the additive semigroup generated by these finitely many strictly positive real numbers; G locally finite, includes 0 and coefficient c_0>0. Equal exponents are grouped. Sum |c_nu| exp(-nu T)<infinity. Laplace integral over [0,T] entire; tail continues as sum c_nu exp(-(s+gamma_n+nu)T)/(s+gamma_n+nu), locally normally convergent off real discrete pole set by absolute weighted summability and denominators eventually uniformly bounded below on compact sets. Leading pole at -gamma_n is genuine; other listed locations may cancel. Exit-time probability measure transform is 1-s Laplace(S_n)(s) for Re s>=0 by integration by parts (no atom at zero or infinity); its continuation also has only possible real negative poles. No nonreal resonance pairs arise in this ensemble response despite coupled physical coordinates, unlike prepared periodic stable-mode modulation PSI100. This does not exclude nonreal poles of other observables, nonlinear interacting saddle systems, or genuine quantum wave scattering. No arithmetic inference.

Physical test: use calibrated mechanical or electrical saddle analog, prepare equal total energy with one stable storage oscillator, select positive directional momentum flux via narrow injection aperture (or generate explicitly the stated distribution), record first radial crossing and estimate survival and exit-time transform across repeated resets. Rotate port from fastest toward slowest eigenvector; resolve crossover delay versus log of independently measured angular alignment. Uniform preparation is a negative control, power-law and random curvature profiles distinguish arithmetic claims. Exact linearized model; true nonlinear couplings, finite aperture, measurement noise, reservoir exchange and radiation can change result. No independent laboratory or audit validation, no stationary spectral lines claimed.

## Executed local certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, seed 11206. Four curvature sets: ordinary, golden, square-root index power, random four-channel. 300,000 ball samples each, reused for three flux directions and three time windows (1.2 million unique vectors, 36 weighted direct survival comparisons); 12 independent physical-coordinate DOP853 trajectories; 12 late finite-difference rates, four crossover roots, four complex transform quadratures vs absolutely convergent series (aligned two-mode case). All assertions passed. Max absolute direct survival discrepancy .0030546864112803718; max late rate error 2.5003731440875754e-7; max ODE event discrepancy 3.3306690738754696e-15, max absolute H drift 1.186550857568136e-15; max complex transform discrepancy 1.7661139779305928e-12. The ODE tests use prescribed velocities, not all random vectors; reservoir independent and omitted from integration since its energy is constant. The numerical rates are exact-formula evaluations, not rare-event Monte Carlo estimates. The quadratures use finite cutoff 250 and compare 30x30 terms; no rigorous numerical error enclosure. Pole theorem is analytic, not inferred from finite quadratures.
Rates slow/fast/mixed: ordinary 5/6.2/5; golden 3.85410196625/4.85410196625/3.85410196625; power 5.14626436994/5.87831517751/5.14626436994; random 6.20782630885/7.19750760011/6.20782630885. Crossover eps .01,.0001,.000001,.00000001: measured roots 4.60064598522,8.43885810906,12.27650107241,16.11414289652, asymptotic predictions 4.60117576280,8.43885924904,12.27650107486,16.11414289652. No golden-specific behavior. Model, cutoff, random seed, port directions and curvature profiles investigator-selected, not fitted constants. No CI registration or old gate changes.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
rng=np.random.default_rng(11206)
phi=(1+np.sqrt(5))/2
sets=[np.array([.8,1.4,2.]),np.array([1/phi,1.,phi]),np.sqrt(np.arange(1,4.)),np.sort(rng.uniform(.65,1.9,4))]
R=P=1.; maxmc=maxode=maxenergy=maxlate=0.; nmc=300000; cases=0; traj=0
for lam in sets:
 d=len(lam); Q,_=np.linalg.qr(rng.normal(size=(d,d))); K=(Q*lam**2)@Q.T
 axes=lambda t: R*lam/np.sinh(lam*t)
 portlist=[np.eye(d)[0],np.eye(d)[-1],np.ones(d)/np.sqrt(d)]
 p=rng.normal(size=(nmc,d));p/=np.linalg.norm(p,axis=1)[:,None];p*=P*rng.random(nmc)[:,None]**(1/d)
 for n in portlist:
  weight=np.maximum(p@n,0);total=weight.sum(); i=np.flatnonzero(n)[0];r=lam.sum()+lam[i]
  S=lambda t:np.prod(axes(t))*np.linalg.norm(axes(t)*n)/P**(d+1)
  t0=brentq(lambda t: max(axes(t))-P,.01,10)
  for t in [t0+.08,t0+.35,t0+.6]:
   direct=weight[np.sum((p/axes(t))**2,axis=1)<1].sum()/total; pred=S(t);er=abs(direct-pred);maxmc=max(maxmc,er);assert er<.004;cases+=1
  t=18/min(lam); measured=-np.log(S(t+.25)/S(t))/.25;er=abs(measured-r);maxlate=max(maxlate,er);assert er<1e-6
  print('lambda',lam,'port',n,'rate',r,'measured',measured)
 for j in range(3):
  u=rng.normal(size=d);u*=.3/np.linalg.norm(u);p0=Q@u
  target=brentq(lambda t:np.sum((u/axes(t))**2)-1,.001,20)
  def event(t,z):return np.linalg.norm(z[:d])-R
  event.terminal=True;event.direction=1
  sol=solve_ivp(lambda t,z:np.r_[z[d:],K@z[:d]],(0,target+.1),np.r_[np.zeros(d),p0],events=event,rtol=2e-12,atol=2e-14,method='DOP853',max_step=.05);assert sol.success and len(sol.t_events[0])==1
  er=abs(sol.t_events[0][0]-target);maxode=max(maxode,er);assert er<1e-9
  H=(np.sum(sol.y[d:]**2,axis=0)-np.einsum('it,ij,jt->t',sol.y[:d],K,sol.y[:d]))/2;he=max(abs(H-H[0]));maxenergy=max(maxenergy,he);assert he<1e-9;traj+=1
lam=np.array([.8,1.4,2.]);D=lam[-1]-lam[0]
for eps in [1e-2,1e-4,1e-6,1e-8]:
 n=np.array([eps,0,np.sqrt(1-eps**2)])
 pred=np.log(lam[-1]*n[-1]/(lam[0]*eps))/D
 t=brentq(lambda t:eps*lam[0]/np.sinh(lam[0]*t)-n[-1]*lam[-1]/np.sinh(lam[-1]*t),.01,100)
 print('cross',eps,pred,t,abs(t-pred));assert abs(t-pred)<.002
lam=np.array([.8,1.4]); t0=3.; rate=sum(lam)+lam[0]; pref=(2*lam[0])**2*(2*lam[1]); maxtrans=0.
for s in [0j,.3+2j,-1+3j,-2.8+.7j]:
 def f(t):return np.exp(-s*t)*(lam[0]/np.sinh(lam[0]*t))**2*lam[1]/np.sinh(lam[1]*t) if t<250 else 0j
 direct=quad(lambda t:f(t).real,t0,250,epsabs=1e-12)[0]+1j*quad(lambda t:f(t).imag,t0,250,epsabs=1e-12)[0]
 j,k=np.meshgrid(np.arange(30),np.arange(30),indexing='ij');a=s+rate+2*j*lam[0]+2*k*lam[1]; expansion=pref*np.sum((j+1)*np.exp(-a*t0)/a)
 err=abs(direct-expansion);maxtrans=max(maxtrans,err);assert err<1e-10
 print('transform',s,direct,expansion,err)
print('MAX',cases,traj,maxmc,maxlate,maxode,maxenergy,maxtrans)
~~~

Manager handoff: exact directional flux changes escape exponent and creates a logarithmically divergent crossover time without changing saddle or energy. The reset-conditioned residence transform has only possible real poles; it cannot generate zeta-like oscillatory lines by this particular mechanism. No broader falsification or new fundamental physical law. Independent audit requested. RESUME HERE: genuinely nonlinear reciprocal exchange between multiple unstable and stable modes (PSI100 unresolved follow-up); derive dependence of residence law on stable-mode phase or show when directional flux sensitivity survives. Avoid another fixed quadratic curvature sweep. Preserve prior research, schedules and all protected paths.
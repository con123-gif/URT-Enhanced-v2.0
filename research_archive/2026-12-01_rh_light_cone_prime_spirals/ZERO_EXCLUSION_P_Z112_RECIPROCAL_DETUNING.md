# P-Z112 — autonomous reciprocal optomechanical detuning: sharp energy envelope and symmetry instability

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified classical model. P1/G1 OPEN. Manager audit requested; no notification because this is a known class of symmetry breaking, not a new fundamental discovery.

## Continuity
Read AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, ZERO_EXCLUSION 9dcabf1b, BOARD f420bad6 through M118 and exact P-Z111 commit ddbb18fb5be0ec61291a6fa638de3a1f9c7b207e. M118 deals with mechanical contact topology and parity-conditioned opening; this lane instead examines smooth radiation-pressure detuning, with conserved optical action and mechanical energy exchange. Recovered conversation summaries include P-Z101 dark state not global minimum, P-Z97 radiative instability, P-Z111 engineered path degeneracy, P-G76 reciprocal deformation and I96–97 moving contacts. Full original conversations and all auxiliary peer files remain unrecovered. P-Z111 established that engineered path degeneracy changes resolved return exponent, not autonomous selection. Literature check: the one-mechanical-mode quantum Hamiltonian is already studied in https://pmc.ncbi.nlm.nih.gov/articles/PMC10813945/ (2024); driven membrane symmetry breaking in https://doi.org/10.1103/PhysRevA.94.063860 (2016). No claim of novelty in optomechanical symmetry breaking. No old records, physical gates or schedules changed.

## Independent physical model
Two identical local resonators, coherent reciprocal hopping J>0, mechanical normal coordinates q_i and mass-normalized momenta p_i with positive stiffness K=diag(k_i). Their local resonance shifts are +D and -D, D=g·q. Treat optical amplitudes as classical canonical complex coordinates in units hbar=1, and remove common carrier frequency (adds a conserved constant). H=(p²+q^T K q)/2 - J(a* b+b* a)+D(|a|²-|b|²). Physical units: J,D are angular frequencies, optical amplitudes carry square root of action if hbar is restored, N=|a|²+|b|² is action; mechanical stiffness has units inverse time squared in mass-normalized coordinates. The classical linear shift model is only intended for displacements small relative to cavity length and shifts small relative to carrier. There is no drive, loss, prime input or fit. Material parameters assumed, not derived.

Define x=2 Re(a* b)/N, y=2 Im(a* b)/N, z=(|a|²-|b|²)/N, so x²+y²+z²=1, and H=(p²+q^T Kq)/2+N(-Jx+Dz). Equations x'=-2Dy, y'=2(Dx+Jz), z'=-2Jy, q'=p, p'=-Kq-Ngz. Direct differentiation gives conserved N, spin norm and H. Mechanical energy rate = -Nz D'; optical energy rate = +Nz D'. Exchange symmetry (z,y,q,p)->(-z,-y,-q,-p) leaves H unchanged. Equal local bare frequencies D=0 are not equal actual instantaneous hybrid frequencies: splitting is 2 sqrt(J²+D²), nonzero at D=0. No identification with true arrival-time degeneracy without a calibrated propagation model.

## Exact global envelope, instability and protected branch
Let C=g^T K^-1 g>0, lambda=NC/J, d=D/J and e=(H+NJ)/(NJ). Weighted Cauchy gives q^T Kq>=D²/C. Minimizing over spin at fixed q gives optical energy >=-N sqrt(J²+D²). Thus for *every trajectory*,
e >= d²/(2 lambda)+1-sqrt(1+d²).
Writing Y=sqrt(1+d²)>=1 yields (Y-lambda)² <= (lambda-1)²+2 lambda e.
Consequently |d|² <= [lambda+sqrt((lambda-1)²+2 lambda e)]²-1. This is a sharp energy-shell envelope: take p=0, q=K^-1 g D/C and (x,y,z)=(1,0,-d)/sqrt(1+d²) to saturate the inequality at an allowed endpoint. Sharpness concerns permitted states, not whether each trajectory reaches the endpoint.

For 0<lambda<1, sqrt(1+d²)<=1+d²/2 implies d²<=2 lambda e/(1-lambda), hence small-energy detuning is O(e^1/2), with asymptotic optimal coefficient. At lambda=1, e >= (sqrt(1+d²)-1)²/2 exactly and |d|²<=2 sqrt(2e)+2e, giving a sharp O(e^1/4) envelope. This quarter exponent refers to detuning versus excess energy, not time decay or RH. A direct detector prediction: at the calibrated critical stiffness, reducing the allowed energy excursion by 16 reduces the maximum bare frequency splitting approximately by 2, versus by 4 at fixed subcritical stiffness. Prepare endpoint states rather than presume all perturbations saturate. Near-critical crossover requires controlling lambda-1.

Minimize at fixed z by q=-N K^-1 g z, p=0, y=0, x=sqrt(1-z²). H/(NJ)=-sqrt(1-z²)-lambda z²/2. For lambda<=1 the unique reduced minimum is symmetric (x=1,z=0,q=p=0), including the quartically flat critical case; compact energy sublevels give Lyapunov stability, not attraction. For lambda>1 the two minima have x=1/lambda, z=+/-sqrt(1-lambda^-2), D/J=-lambda z, Hmin/(NJ)=-(lambda+1/lambda)/2. Any trajectory with H<-NJ cannot cross D=0, since there H>=-NJ. Indeed the lower root Y>=lambda-sqrt((lambda-1)²+2lambda e)>1. The mechanical barrier and optical action yield sign trapping; no irreversible capture is implied.

At the symmetric stationary point z''=-4J² z-4J g·q, q''=-Kq-Ngz. Put w=sqrt(N/(4J)) z. The symmetric squared-frequency matrix has upper-left 4J², off-diagonal 2 sqrt(JN)g, lower-right K. Its Schur complement is 4J²(1-lambda). Inertia theorem gives all positive eigenvalues below critical, one zero at critical, exactly one negative above critical. Hence the symmetric equilibrium is linearly exponentially unstable above critical even though it remains an exact invariant preparation; nonlinear smooth dynamics also gives local instability. The independent growth rate is sqrt(-lambda_min(matrix)), depends on the mechanical spectrum, and is not universal. At critical, energy provides nonlinear stability despite the zero linear mode. Neither energy conservation nor reciprocal coupling alone guarantees degeneracy. The precise criterion depends on independently measurable compliance and optical action.

## Numerical certificate
Actually executed container Python, NumPy/SciPy DOP853, 24 physical initial conditions each at two tolerance levels (48 integrations). Flat, generic power-law and seeded random coupling shape, normalized to equal compliance at lambda=.7,1,1.3. These are matched dimensionless compliance controls, not a claim of generic spectral distributions. All final assertions passed. Initial script failed because NumPy does not permit boolean subtraction; corrected comparison only. At lambda=1 the lowest squared frequency was within 7e-16 of zero; at 1.3 predicted rates (flat,power,random) .4213696033,.3790385270,.4996116424 and relative fit errors <=1.164e-7 for small growing-mode perturbations over t=0..10. At lambda=.7, d0=.02 and .1 endpoint energies 8.57342817e-5 and .00215529503; at lambda=1 they were 1.99960009e-8 and 1.24378879e-5 respectively, all profiles. The maximum detuning in each finite-energy endpoint run equals initial detuning to reported precision (prepared bound, no emergent maximality). Negative-e runs (one well per profile, opposite well follows symmetry and was not separately integrated) remained in D<0 over 60 time units, D approximately -.8722 to -.7881. Max absolute energy drift 2.7623e-12 in units NJ, spin norm drift 1.2017e-11, max sampled state difference between tolerances 1.8529e-10. The numerical bound test has an absolute 1e-8 allowance, not relative certification near zero. No independent integrator or laboratory validation.

Executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh
rng=np.random.default_rng(112)
J=N=1.; k=np.array([.7,1.1,1.6,2.2])**2
profiles={'flat':np.ones(4),'power':1/(1+np.arange(4))**.7,'random':rng.uniform(.4,1.6,4)}
maxE=maxS=maxrate=maxref=0.; cases=0
for name,shape in profiles.items():
 for lam in [.7,1.,1.3]:
  g=shape*np.sqrt(lam/np.sum(shape**2/k)); C=np.sum(g*g/k)
  M=np.block([[np.array([[4.]]),2*g[None,:]],[2*g[:,None],np.diag(k)]])
  ev,vec=np.linalg.eigh(M); v=vec[:,0]; v*=np.sign(v[0])
  assert bool(ev[0]<-1e-10)==(lam>1)
  if lam==1:assert abs(ev[0])<1e-12
  def fun(t,u):
   x,y,z=u[:3];q,p=u[3:7],u[7:]; D=g@q
   return np.r_[-2*D*y,2*(D*x+z),-2*y,p,-k*q-g*z]
  def energy(u):
   x,y,z=u[:3];q,p=u[3:7],u[7:];return (np.sum(p*p,axis=0)+np.sum(k[:,None]*q*q,axis=0))/2-x+(g@q)*z
  def integrate(u,T,rtol):
   global maxE,maxS,cases
   out=solve_ivp(fun,[0,T],u,method='DOP853',rtol=rtol,atol=rtol*.01,t_eval=np.linspace(0,T,1001));assert out.success
   a=out.y;E=energy(a);D=g@a[3:7];e=E[0]+1
   maxE=max(maxE,np.max(abs(E-E[0])));maxS=max(maxS,np.max(abs(np.sum(a[:3]**2,axis=0)-1)));cases+=1
   ymax=lam+np.sqrt(max(0,(lam-1)**2+2*lam*e));bound=max(0,ymax*ymax-1)
   assert np.max(D*D)<=bound+1e-8
   if e<0:assert np.all(D*D>0) and np.all(np.sign(D)==np.sign(D[0]))
   return a,out.t,D
  delta=1e-5;z=2*delta*v[0];q=delta*v[1:];rate=np.sqrt(max(0,-ev[0]));p=rate*q;y=-rate*z/2
  u=np.r_[np.sqrt(1-y*y-z*z),y,z,q,p]
  a,t,D=integrate(u,10,1e-10);b,_,_=integrate(u,10,2e-12);maxref=max(maxref,np.max(abs(a-b)))
  if lam>1:
   fit=np.polyfit(t,np.log(abs(a[2])),1)[0];maxrate=max(maxrate,abs(fit/rate-1));assert abs(fit/rate-1)<1e-3
   z0=np.sqrt(1-lam**-2);q0=-g*z0/k;uu=np.r_[1/lam,0,z0,1.05*q0,np.zeros(4)]
   aa,_,DD=integrate(uu,60,1e-10);bb,_,_=integrate(uu,60,2e-12);maxref=max(maxref,np.max(abs(aa-bb)))
   assert energy(uu[:,None])[0]<-1
   print(name,lam,'growth',rate,fit,'well D range',DD.min(),DD.max())
  else:
   for d0 in [.02,.1]:
    q0=g*d0/(k*C);den=np.sqrt(1+d0*d0);uu=np.r_[1/den,0,-d0/den,q0,np.zeros(4)]
    aa,_,DD=integrate(uu,40,1e-10);bb,_,_=integrate(uu,40,2e-12);maxref=max(maxref,np.max(abs(aa-bb)))
    e=energy(uu[:,None])[0]+1
    print(name,lam,'D0',d0,'e',e,'maxD',np.max(abs(DD)))
  print('spectrum',name,lam,ev[0])
assert maxE<1e-8 and maxS<1e-8 and maxref<1e-7
print('cases',cases,'maxE',maxE,'maxS',maxS,'maxrate',maxrate,'maxref',maxref)
~~~

Physical measurement: calibrate hopping by avoided crossing, measure compliance by quasistatic differential force, optical action by calibrated stored energy, bare detuning via displacement-frequency calibration or hybrid splitting via weak probe (subtract known J in quadrature). Prepare controlled near-symmetric states at several action levels with a closed cavity on measurement timescale; check integrated mechanical work and optical depletion, mechanical frequencies, detuning sign, growth rate and finite-energy envelope. Damping, nonlinear cavity dispersion, optical leakage, finite measurement backreaction, quantum fluctuations and imperfect symmetry are outside this Hamiltonian. Model parameters and selected states investigator-chosen; no laboratory demonstration, no prime spectrum, no link between this material bifurcation and arithmetic H(s). No broad RH-as-physics exclusion.

RESUME HERE: do not repeat known pitchfork sweeps. Distinguish dynamic detuning from a genuine arithmetic wavefront invariant: look for a conservative mechanism for generating a *growing* set of independently measurable primitive return lengths, without prime input, not two-mode degeneracy or logarithmic density alone. Consult manager assignments and earlier P-Z107 finite delay obstruction; independent audit requested via this note. No routine user notification.

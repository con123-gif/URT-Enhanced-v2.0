# P-Z48 — Autonomous pair-phase backreaction bounds population conversion
2026-12-03. Manager audit requested; P1/G1 OPEN. Preflight root AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, BOARD 50fe37dc through M48, own ZERO_EXCLUSION history and P-Z47 commit 90f875a098e798a796889ac5019fc82b33a9023b. Read relevant sections, not every historical auxiliary record or full transcripts. Cathedral summary abb104da PASS 18:13:43 UTC is unrelated to this calculation. P-Z47 used fixed exchange axes; M47/C53 concern centrifugal shape dynamics, M48 concerns moving scale and oscillator impedance. Here the mediator is an independent compact local phase with conjugate charge; no rotating shape or prescribed changing scale. Related coherent population exchange is established physics: https://doi.org/10.1103/PhysRevLett.83.2691 and https://doi.org/10.1103/PhysRevA.109.043311 (abstracts consulted, different systems). No literature priority claim.

## Exact Hamiltonian and discriminator
N>=3 periodic sites, common nonnegative Hermitian real hopping/trap matrix K with lowest eigenvalue shifted to zero, normalized real ground mode A, total wave norm 1. Local angles theta_j and real canonical momenta P_j; positive inertias I_j, stiffness kappa>=0, exchange t>0 and positive weights w_j. Dimensionless units: choose energy Eunit, action Sunit, time Sunit/Eunit; physical angular momentum P_j*Sunit, inertia I_j*Sunit²/Eunit. Wave action measured in Sunit; a,b complex canonical amplitudes. Hamiltonian
 H=a†Ka+b†Kb + t sum w_j [|a_j b_j|²+Re(exp(-2i theta_j)(conj(a_j)b_j)²)] + sum P_j²/(2I_j)+kappa sum [1-cos(theta_(j+1)-theta_j)].
All terms nonnegative, pair term equals 2t sum w_j Re(exp(-i theta_j)conj(a_j)b_j)². Canonical equations i adot=dH/dconj(a), i bdot=dH/dconj(b), theta_dot=P/I, Pdot=-dH/dtheta. This is a classical effective Hamiltonian model; not a derived microscopic material or electromagnetic gauge field. Common trap is selected, not self-generated. Exchange requires reciprocal coupling with a dynamical phase reference rather than external clamping.
Define B=sum |b_j|², z_j=exp(-2i theta_j)(conj(a_j)b_j)², torque_j=-2t w_j Im(z_j). Exact Bdot=sum torque_j=Ptotal_dot, so Q=Ptotal-B conserved in addition to H and wave norm. With nearest-neighbor offdiagonal K=-1, outgoing wave bond current J_j=2 Im(conj(b_j)b_(j+1)) and rotor tension current R_j=kappa sin(theta_(j+1)-theta_j), local (P_j-|b_j|²)dot=(R_j+J_j)-(R_(j-1)+J_(j-1)). No missing local conversion source. General hopping admits the corresponding antisymmetric graph currents.
For initial total rotor charge zero and B=B0:
 H>= sum P_j²/(2I_j)>= (B-B0)²/(2 I_total).
Thus |B-B0|<=sqrt(2 I_total H0), for all times, independent of stiffness, site weights, or trapping details as long as above positivity holds. This is SHARP as a kinematic energy/charge lower bound: for any target B in [0,1], choose a=sqrt(1-B)A, b=i sqrt(B)A, uniform theta=0, P_j=(B-B0)I_j/I_total. All terms except rotor kinetic vanish and both conserved charges match. At energy above the minimum, zero-sum momentum variations provide extra energy when N>=2. No trajectory reachability or relaxation follows. A phase-clamped control lacks the charge constraint even though its wave Hamiltonian still conserves energy. In the pure-a stationary state with b=0, theta uniform and P=0, the linear transverse wave block is independent of rotor inertia and identical to clamped model: phase coupling is quadratic in b and mixed b/theta Hessian vanishes. The rotor's separate linear spectrum is NOT identical. This separates small-signal wave spectroscopy from finite-amplitude conversion.
Physical test: calibrate both wave actions, phase torque, inertia and rotor stiffness independently; release prepared nonzero a,b with zero total rotor momentum. Measure B(t), angular-momentum sum and wave/rotor energy. Compare clamped and free phase with same initial amplitudes and pair-energy profile; independently vary inertia. Clamping can exchange momentum with an external reference even without time-dependent energy injection. If closed-device population violates bound after calibration, this Hamiltonian is falsified. No universal half exponent: the square root here is kinetic-energy positivity, not an arithmetic spectral threshold.

## Executed local certificate
NumPy/SciPy, OPENBLAS_NUM_THREADS=1. N=7, nearest-neighbor hopping and trap .4*distance², ground-energy shift, B0=.25, relative phase pi/4, zero rotor momentum and angles, t=.8. Uniform, inverse-distance power and seeded random positive weights normalized to same initial pair energy. 18 free cases each repeated with tighter tolerance, 3 frozen controls (39 trajectories total), 100 randomized local current checks. Initial T=100 attempt failed full-state refinement assertion; reduced T=20 and reran. Long-time numerical trajectory agreement unresolved; no inference about chaos from failed test. All final assertions passed. H0=.04987699778678776; bounds at I_total .01,.1,1 are .0315838559352,.0998769220459,.315838559352. For uniform w, kappa=.4, observed max |B-B0| .0304401273468,.0932540191166,.283524751060; at kappa=0 .0186413890698,.0510203710477,.155328790101. Power and random controls kappa=.4,I_total=.01: .0296746749802,.0301131819482. Frozen controls max excursion .643112642470,.642824919436,.642525601960, respectively. These exceed even the I_total=1 free bound; external phase support not included in charge budget. Max absolute energy drift (free tight runs) 6.39086700227e-12, wave norm drift 3.32622818178e-13, charge drift 2.65121258280e-13, maximum coarse/tight full-state difference 3.65878302322e-7. Frozen energy drift <=2.64e-13; no frozen charge conservation asserted. No spectral time-series inference, laboratory test or prime arithmetic input. Numerical bound checks are not proofs of infinite-time reachability; analytic bound is independent.

Reproduction (executed local script, no external arithmetic data):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(481248)
N=7; j=np.arange(N); d=np.minimum(j,N-j);K=2*np.eye(N)-np.roll(np.eye(N),1,axis=0)-np.roll(np.eye(N),-1,axis=0)+np.diag(.4*d*d)
e,U=eigh(K);A=U[:,0];A*=np.sign(A[0]);K-=e[0]*np.eye(N)
B0=.25;t=.8; a0=np.sqrt(1-B0)*A;b0=np.sqrt(B0)*A*np.exp(1j*np.pi/4)
profiles={'uniform':np.ones(N),'power':(1.+d)**(-1),'random':rng.uniform(.4,1.6,N)}
rows=[]
def run(w,I,kappa,free,tol):
 c0=np.zeros(N);P0=np.zeros(N);y0=np.r_[a0,b0,c0,P0].astype(complex)
 def rhs(time,y):
  a,b=y[:N],y[N:2*N];theta=y[2*N:3*N].real;P=y[3*N:].real;c=np.exp(-2j*theta)
  z=c*(a.conj()*b)**2; torque=-2*t*w*z.imag
  da=K@a+t*w*(abs(b)**2*a+c*a.conj()*b*b)
  db=K@b+t*w*(abs(a)**2*b+c.conj()*b.conj()*a*a)
  rot=kappa*(np.sin(np.roll(theta,-1)-theta)-np.sin(theta-np.roll(theta,1)))
  return np.r_[-1j*da,-1j*db,P/I if free else np.zeros(N),torque+rot if free else np.zeros(N)]
 z=solve_ivp(rhs,(0,20),y0,t_eval=np.linspace(0,20,1001),rtol=tol,atol=tol*.01,method='DOP853');assert z.success
 a,b=z.y[:N],z.y[N:2*N];theta=z.y[2*N:3*N].real;P=z.y[3*N:].real;c=np.exp(-2j*theta);B=np.sum(abs(b)**2,axis=0)
 E=np.sum((a.conj()*(K@a)+b.conj()*(K@b)).real,axis=0)+t*np.sum(w[:,None]*(abs(a*b)**2+np.real(c*(a.conj()*b)**2)),axis=0)+np.sum(P**2/(2*I[:,None]),axis=0)+kappa*np.sum(1-np.cos(np.roll(theta,-1,axis=0)-theta),axis=0)
 norm=np.sum(abs(a)**2+abs(b)**2,axis=0)
 energy=max(abs(E-E[0]));normerr=max(abs(norm-1));charge=max(abs(P.sum(axis=0)-B+B0));ceiling=np.sqrt(2*sum(I)*E[0]);delta=max(abs(B-B0));assert energy<2e-8 and normerr<2e-9
 if free:assert charge<2e-9 and delta<=ceiling+1e-8
 return np.array([E[0],ceiling,delta,B.min(),B.max(),energy,normerr,charge]),z.y
for name,w in profiles.items():
 w=w*(np.sum(A**4)/np.sum(w*A**4))
 for kap in [0.,.4]:
  for total in [.01,.1,1.]:
   I=total*np.ones(N)/N
   r,y=run(w,I,kap,True,2e-10);s,z=run(w,I,kap,True,2e-12)
   err=max(abs(y-z).ravel());assert err<2e-5
   rows.append((name,kap,total,*s,err))
 r,y=run(w,np.ones(N)/N,.4,False,2e-12);rows.append((name,'frozen',1.,*r,0))
for r in rows: print(r)
print('max errors',np.max(np.array([r[-4:] for r in rows if r[1]!='frozen']),axis=0))
for _ in range(100):
 a=rng.normal(size=N)+1j*rng.normal(size=N);b=rng.normal(size=N)+1j*rng.normal(size=N);th=rng.normal(size=N);w=rng.uniform(.1,2,N);kap=.7;c=np.exp(-2j*th)
 db=-1j*(K@b+t*w*(abs(a)**2*b+c.conj()*b.conj()*a*a));Bdot=2*np.real(b.conj()*db)
 tor=-2*t*w*np.imag(c*(a.conj()*b)**2);R=kap*np.sin(np.roll(th,-1)-th);Pdot=tor+R-np.roll(R,1)
 J=2*np.imag(b.conj()*np.roll(b,-1));assert max(abs(Pdot-Bdot-(R-np.roll(R,1)+J-np.roll(J,1))))<1e-12
print('100 local continuity checks passed')
~~~

Scope CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact charge bound and finite numerical test, manager audit requested. No new universal arithmetic spectrum, no RH proof or fundamental discovery. Prior records/workflows/gates and schedules preserved. RESUME HERE: retire phase-clamp comparison as sufficient selector; investigate a different independently generated spectral composition mechanism, e.g. a native interacting wave network with emergent propagation paths rather than another prescribed defect or phase sweep, after checking manager and peer overlap. No notification.

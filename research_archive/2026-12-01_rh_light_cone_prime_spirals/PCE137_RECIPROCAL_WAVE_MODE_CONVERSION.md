# PCE137 — reciprocal wave/geometry coupling: fourth-order bound-mode conversion

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped signed-energy identity and executed finite-grid experiment). P1/G1 OPEN. Manager audit requested via this lane-owned note; no routine notification.

Preflight: AGENTS.md, docs/RESEARCH_STATE.md opening, research log/protocol openings, CONTINUITY_PROTOCOL.md, CONE_ENERGY.md opening, BOARD.md M143 (blob 400043ea), PCE135/136 full notes, SCATTERING.md opening and MANUSCRIPT.md I137–141 tail (720a2c5b). I137–141 concern reciprocal discrete hopping and Floquet release/pinning; here distinct real second-order wave with initially empty bound projection and material coordinate at rest. PCE136 commit d77ce556fa50e4e0e71bdc3383094df02b950598 directly resumed. Native CI summary 2026-12-07 17:47:26 UTC run 47878407201 PASS for b89f3ea, not this certificate. Historical conversations, all auxiliary records and old registry not exhaustively recovered. No old project, shared board, protected workflow or schedule changed.

## Model and exact signed-energy law

In units x=X/ell, tau=ct_phys/ell, adopt PCE136's L=-d²/dx²+1-2b² sech²(bx), b=.8 in the experiment, normalized bound e=sqrt(b/2) sech(bx), lambda=1-b². A dimensionless material displacement q with scaled inertia 1 changes local wave stiffness by g tanh(q) f(x), real bounded |f|<=1. This is a reciprocal material model (not claimed to be the exact moving-wall Webster equation). Its energy is

H = (||u_t||²+<u,Lu>)/2 + (p²+Omega² q²)/2 + (g/2)tanh(q)<u,fu>.

The Hamilton equations are u_tt=-Lu-g tanh(q)fu, q_tt=-Omega²q-(g/2)sech²(q)<u,fu>. H is conserved by differentiation and integration by parts (finite interval Dirichlet or smooth finite-energy full-line solution). For |g|<lambda and Omega>0 the energy is coercive. In the discrete analogue require |g|<lambda_discrete. Thus conversion does not require energy injection or an unstable negative stiffness. The separate mechanical energy changes at rate -(g/2)p sech²(q)<u,fu>. Define z=<e,u> and E_b=(z_t²+lambda z²)/2 using the unperturbed eigenfunction, not the instantaneous perturbed eigenmode. Exact signed balance:

z_tt+lambda z=-g tanh(q)<e,fu>,   dE_b/dt=-g tanh(q) z_t <e,fu>.

Initial u=0, z_t=0, q=p=0. If f is even and u_t odd then parity and uniqueness give z=0 forever even though q can oscillate. This is a strict selection rule; positive total energy does not force occupation. For general input the sign of the flux depends on phases. The nonlinear model is conservative but no claim of generic long-time attractor or permanent capture.

## Finite-time weak coupling prediction

The symmetry g->-g, q->-q, u->u makes u even in g and q odd. On any fixed finite time window with smooth initial data, bounded f, coercivity and smooth equations, parameter differentiation (or iterated Duhamel with locally bounded nonlinear derivatives in the energy space) gives q=g Q+O_T(g³), u=U+O_T(g²), z=g² Z+O_T(g⁴) in energy norm, where

U_tt+LU=0, Q_tt+Omega² Q=-<U,fU>/2, Z_tt+lambda Z=-Q<e,fU>,

with Q and Z and their first derivatives initially zero. In particular E_b(T)=g⁴ (Z_t(T)²+lambda Z(T)²)/2+O_T(g⁶). The same expansion rigorously holds for each fixed finite-dimensional discretization by smooth ODE dependence. No uniform-in-time or uniform-grid remainder bound claimed. The coefficient can vanish by parity or interference. This is a falsifiable weak-coupling scaling prediction: double the calibrated weak coupling at fixed initial wave energy, geometry, material inertia and frequency; a nonzero leading coefficient predicts 16-fold increase in projected energy, not fourfold. Mechanical energy is O(g²). No prime labels, RH modes or golden ratio enter. Frequency response is through the ordinary oscillator Green function sin(Omega t)/Omega and therefore depends on independent material frequency. Physical frequencies are (c/ell)Omega and (c/ell)sqrt(lambda); the Hamiltonian has a common physical energy unit, and g is dimensionless squared-frequency modulation. The experiment measures the baseline projection, not late total energy or irreversible capture. A laboratory implementation would need a calibrated reciprocal stiffness element and finite-time modal tomography.

## Execution

Container NumPy/SciPy /tmp/pce137.py, OPENBLAS_NUM_THREADS=1, exit 0. L=40 fixed Dirichlet half-length, b=.8, three (dx,dt) pairs (.08,.02),(.04,.01),(.04,.005), T=36. Twelve preparations per grid: 36 nonlinear trajectories and 36 separate triangular Born-reference integrations, three baseline eigensolves. Velocity Verlet, energy and projection monitored every 25 steps and final step. Initial velocity is compact cosine-fourth-power packet centered -9 with carrier 1.5, subtract baseline bound projection exactly and normalize energy to 1; the subtraction introduces small noncompact tails. Odd reflected control has same energy. Profiles equal discrete L2 norm then common rescaling to |f|<=1. Power law and seeded even Gaussian mixture controls; one seed. All scales and grids investigator-selected, no fitting. Field boundaries are finite; no domain refinement. T chosen shorter than direct round-trip to the boundary for the main localized pulse, but no exact infinite-line numerical error bound.

Fine grid dt=.005 results: label / baseline projected E_b(T) / independent leading prediction / geometry energy:
off 9.3844331e-30 / 0 / 0
g=.02 2.5579267147e-12 / 2.5579124267e-12 / 2.1518145589e-7
g=.04 4.0927513306e-11 / 4.0926598827e-11 / 8.6075107341e-7
g=.08 6.5488421977e-10 / 6.5482558124e-10 / 3.4434089702e-6
g=.16 1.0480991041e-8 / 1.0477209300e-8 / 1.3780154189e-5
Omega=.4 1.1195745119e-8 / 1.1216677443e-8 / 1.7103968060e-5
Omega=1.2 3.1890195004e-11 / 3.1910635814e-11 / 3.6580369176e-7
Omega=1.6 1.2702924031e-11 / 1.2703752954e-11 / 6.3584741571e-8
Omega=2 1.0664190658e-12 / 1.0665371705e-12 / 2.7467781840e-7
power 8.3397761401e-10 / 8.3391354277e-10 / 3.1631496672e-6
random 2.8650970985e-10 / 2.8649144058e-10 / 1.2776632745e-6
odd 9.1238042380e-30 / 4.0607253228e-37 / 3.4757688955e-6.

Default Omega=.8, detuning/profile controls g=.08. All programmed assertions passed. Fine eigenvalue .3599745098279348. Max absolute total energy error .0002693713, .00007020645, .00001834669 across successive refinements. Max time-only refinement absolute bound-energy difference 1.0167354945e-12; combined space/time 1.0927608128e-10. Global energy drift exceeds the tiny modal signal, so global conservation is NOT a precision certificate for conversion. Direct projection, uncoupled/parity controls, independent weak-coupling calculation and refinement support finite-grid evidence. No independent replay, fresh CI, laboratory validation, infinite-time trapping or physical RH identification. This demonstrates ordinary reciprocal nonlinear conversion and a phase/parity obstruction, not a novel fundamental law. No user notification warranted.

## Executed replay

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(137); coeff=rng.uniform(-1,1,4)
cases=[('off',.8,0.,'sech',False),*[(f'g{g}',.8,g,'sech',False) for g in [.02,.04,.08,.16]],*[(f'w{w}',w,.08,'sech',False) for w in [.4,1.2,1.6,2.]],('power',.8,.08,'power',False),('random',.8,.08,'random',False),('odd',.8,.08,'sech',True)]
def run(dx,dt):
 L=40; T=36; x=np.linspace(-L,L,round(2*L/dx)+1)[1:-1]; n=len(x); b=.8
 diag=2/dx**2+1-2*b*b/np.cosh(b*x)**2; off=-1/dx**2
 ev,vec=eigh_tridiagonal(diag,np.full(n-1,off),select='i',select_range=(0,0)); lam=ev[0]; e=vec[:,0]/np.sqrt(dx); e*=np.sign(e[n//2])
 def op(u):
  z=diag[:,None]*u;z[1:]+=off*u[:-1];z[:-1]+=off*u[1:];return z
 profiles={'sech':1/np.cosh(b*x)**2,'power':(1+x*x)**-2,'random':sum(c*(np.exp(-(x-z)**2/2)+np.exp(-(x+z)**2/2)) for c,z in zip(coeff,[0.,1.,2.,3.]))}
 target=np.sqrt(dx*np.sum(profiles['sech']**2));profiles={k:v*target/np.sqrt(dx*np.sum(v*v)) for k,v in profiles.items()}; sc=max(np.max(abs(v)) for v in profiles.values());profiles={k:v/sc for k,v in profiles.items()}
 F=np.stack([profiles[c[3]] for c in cases],axis=1); om=np.array([c[1] for c in cases]); g=np.array([c[2] for c in cases])
 def bump(z):return np.where(abs(z)<1,np.cos(np.pi*z/2)**4,0.)
 v0=bump((x+9)/3)*np.cos(1.5*(x+9)); odd=v0-v0[::-1]
 v=np.stack([odd if c[4] else v0 for c in cases],axis=1);v-=e[:,None]*(dx*e@v);v*=np.sqrt(2/(dx*np.sum(v*v,axis=0)))
 assert np.max(abs(dx*e@v))<1e-13
 u=np.zeros_like(v); q=np.zeros(len(cases));p=q.copy()
 u0=u.copy(); vv=v.copy(); q1=q.copy(); p1=q.copy(); z2=q.copy(); vz2=q.copy()
 def acc(u,q):
  return -op(u)-F*u*(g*np.tanh(q)), -om**2*q-.5*g*(1-np.tanh(q)**2)*dx*np.sum(F*u*u,axis=0)
 def a0(u,q1,z2):return -op(u),-om**2*q1-.5*dx*np.sum(F*u*u,axis=0),-lam*z2-q1*(dx*e@(F*u))
 def energies(u,v,q,p):
  z=dx*e@u;zd=dx*e@v
  return .5*dx*np.sum(v*v+u*op(u),axis=0)+.5*(p*p+om**2*q*q)+.5*g*np.tanh(q)*dx*np.sum(F*u*u,axis=0),.5*(zd*zd+lam*z*z)
 a,aq=acc(u,q);b0,bq,bz=a0(u0,q1,z2); maxerr=0.;maxeb=np.zeros(len(cases))
 for i in range(round(T/dt)):
  v+=.5*dt*a;p+=.5*dt*aq;u+=dt*v;q+=dt*p;a,aq=acc(u,q);v+=.5*dt*a;p+=.5*dt*aq
  vv+=.5*dt*b0;p1+=.5*dt*bq;vz2+=.5*dt*bz;u0+=dt*vv;q1+=dt*p1;z2+=dt*vz2;b0,bq,bz=a0(u0,q1,z2);vv+=.5*dt*b0;p1+=.5*dt*bq;vz2+=.5*dt*bz
  if i%25==0 or i==round(T/dt)-1:
   E,Eb=energies(u,v,q,p);maxerr=max(maxerr,np.max(abs(E-1)));maxeb=np.maximum(maxeb,Eb)
 E,Eb=energies(u,v,q,p);pred=.5*(vz2*vz2+lam*z2*z2)*g**4; geom=.5*(p*p+om**2*q*q)
 print('grid',dx,dt,'lambda',lam,'max energy error',maxerr,'profile norm',target/sc,flush=True)
 for j,c in enumerate(cases): print(c[0], 'bound',Eb[j], 'Born',pred[j], 'geom',geom[j], 'peak bound',maxeb[j],flush=True)
 assert maxerr<.002 and Eb[0]<1e-22 and Eb[-1]<1e-22
 assert abs(Eb[1]/pred[1]-1)<.03
 return Eb,pred,geom
r0=run(.08,.02);r1=run(.04,.01);r2=run(.04,.005)
print('time refinement abs bound',np.max(abs(r1[0]-r2[0])),'space/time',np.max(abs(r0[0]-r1[0])))
assert np.max(abs(r1[0]-r2[0]))<2e-6
print('PASS')
~~~

RESUME HERE: do not repeat weak capture sweeps. Derive whether quadratic reciprocal backreaction can radiate an initially isolated bound oscillation through harmonic thresholds and identify parity-forbidden versus allowed outgoing frequencies with a phase-sensitive flux measurement. Check integration overlap before proceeding (its current work is first-order discrete Floquet dark radiation, not autonomous second-order real wave harmonics); if redundant pivot to another genuinely distinct physical invariant. Manager to audit parity and finite-time expansion, not promote to arithmetic identification.

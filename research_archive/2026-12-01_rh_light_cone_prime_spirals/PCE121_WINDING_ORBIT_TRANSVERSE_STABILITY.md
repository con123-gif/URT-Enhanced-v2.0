# PCE121 — transverse instability of autonomous winding-energy orbits
2026-12-07. Numerical evidence in scoped finite Hamiltonian; PHYSICAL IDENTIFICATION PENDING; G1/P1 OPEN. Manager audit requested. Resume PCE120_GAUGE_ENERGY_WINDING_CURRENT.md at 6cec8047bb4648ba84df03eb353fa40bd22e84ac: exact prepared rotating wave orbit, zero mean torque but nonzero winding energy flux for matched periods and nontrivial lag. New question is robustness, not rediscovery of the winding flux. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD opening, CONE_ENERGY 66f5f61a, PCE120 full note read. Folder AGENTS absent. Latest unrelated orchestrator PASS run 47722223468 on 590e576 precedes this experiment. Historical conversation excerpts not fully reconciled; no literature novelty claim. User's independent project overrides old queue; no old files/gates/workflows/schedules changed.

## Exact tangent dynamics
Same Hamiltonian and orientation as PCE120: a_dot=i A a, z_e=g_e exp(i theta_e), A_uv=z_e, A_vu=z_e*, theta_dot=P/I, Pdot=-2 Im(a_u* z_e a_v). Uniform rotating solution a_v=exp(i integral lambda dt), lambda=2 sum_d g_d cos(theta_d), normalized rotor energy E>2, theta_d''=-2 sin(theta_d) for I_d/g_d=1. Use rotating frame b=a exp(-i integral lambda dt), so b=1 on reference. Perturb b by c, theta by q, P by r. Exact linearization:
 c_dot=i(A-lambda I)c+i deltaA 1,
 deltaA_uv=i z_e q_e, deltaA_vu=-i z_e* q_e,
 q_dot=r/I,
 r_dot=-2 Im[z_e(conj(c_u)+c_v+i q_e)].
Real c=(x,y). Linearized local Gauss charge 2x+B r is constant, where B has -1 at source, +1 at destination. Consequently Q M(t)=0 and Q F(t)=Q, where M is the real tangent matrix and F its fundamental matrix. Every Floquet eigenvector with multiplier unequal to 1 is in ker Q. Static gauge transformations give fixed tangent vectors (c=i chi, q=chi_u-chi_v, r=0), hence multiplier 1; growing modes are not pure static gauge artifacts. The real M has trace zero, yielding det F=1 by Liouville; positivity/conservation do not constrain each multiplier to the unit circle.

Matched periods yield a periodic tangent matrix in the rotating frame; F(T) eigenvalues test relative-periodic orbit stability. Translation-invariant uniform perturbation subspace has dimension six (real and imaginary wave and two directional rotor coordinates and momenta); its orthogonal complement is invariant by lattice translation symmetry. Explicit projection onto this transverse subspace isolates spatial instabilities. A detuned coefficient matrix is not T-periodic; its finite-time propagator eigenvalues and singular norms are not Floquet multipliers or infinite-time Lyapunov exponents.

## Executed experiment
Local NumPy/SciPy, /tmp/pce121.py, OPENBLAS_NUM_THREADS=1, exit 0. 36 primary matched 3x3 periodic lattice fundamental-matrix integrations (54 real dimensions), 4 two-period detuning controls, 4 tighter-tolerance repeats; 44 finite-difference Jacobian comparisons and Gauss identities; nonlinear control (one base and three perturbed trajectories). Material profiles uniform [1,1], directional power [1,2^-0.7], seeded random [1.10625265,0.83832198] (random directional coefficients, NOT spatial disorder); energies 2.2,3,6; lag/T 0,1/8,1/4,1/2. In all 36 matched cases spectral radius of spatial transverse monodromy exceeded 1, range 2.48597084 to 90.9388219, growth rate range 0.4911686 to 1.251498 in normalized time. These are numerical, not interval-certified, and do not cover every parameter or size. Uniform E=3, lag/T=1/8: transverse multiplier magnitude 19.73717339696, complex multiplier -15.83033676+11.78797912i; rate 1.04459983409. Tight tolerance repeat reproduces magnitude. This is the same winding state as PCE120 with nonzero current. Unit determinant discrepancy in log form about 1.5e-8 maximum in primary sweep, finite difference discrepancy <7e-11, charge and spatial leakage <2e-13 across executed runs. At 1/8 lag, real part of normalized unstable eigenvector has charge tangency residual 3.33e-16. Nonlinear one-period amplification for perturbations 1e-4,1e-5,1e-6: 19.73729489,19.73718540,19.73717461; relative error vs tangent .000502732,.0000502685,.00000502694. Nonlinear initial charge is equal only to first order (O(eps^2) deviation); no exact fixed-charge nonlinear projection was used. Linear instability is within fixed-charge tangent space. Time unit S_ref/J_ref as in PCE120.
Two-period controls for period ratios 1,1.01,1.1,sqrt(2), maximum singular amplification 485.18,483.85,338.94,246.24. Not an asymptotic claim. No forced driving, prime coefficients, measured data, golden geometry or fitted parameters. Geometry, profiles, energies, lags, numerical tolerances and perturbation direction investigator-selected. The physical prediction is spatial perturbation growth on prepared periodic energy-current orbit, not that winding flux necessarily decays to zero after nonlinear saturation. A spatially resolved wave intensity or bond momentum measurement can discriminate true instability from pure gauge changes; linear unstable modes cannot be static gauge vectors. A phase-calibrated measurement of growth before nonlinear saturation can be compared to one-period propagator. Laboratory implementation, longer-time flux, exact stability boundary, thermodynamic limit, independent audit and fresh CI remain open. No RH-specific discovery; retire this prepared orbit as a robust candidate in tested cases, not the whole mechanism class.

## Executed replay (Python)
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.linalg import eigvals
rng=np.random.default_rng(121)
L=3;n=L*L;sites=np.arange(n).reshape(L,L);u=np.tile(sites.ravel(),2);v=np.r_[np.roll(sites,-1,axis=1).ravel(),np.roll(sites,-1,axis=0).ravel()];m=2*n;N=2*n+2*m;idx=np.arange(m);d=np.repeat(np.arange(2),n)
B=np.zeros((n,m));B[u,idx]=-1;B[v,idx]=1
Q=np.zeros((n,N));Q[:,:n]=2*np.eye(n);Q[:,2*n+m:]=B
def pend(E):
 T=quad(lambda x:1/np.sqrt(2*(E+2*np.cos(x))),0,2*np.pi,epsabs=1e-11)[0]
 s=solve_ivp(lambda t,y:[y[1],-2*np.sin(y[0])],(0,T),[0,np.sqrt(2*(E+2))],dense_output=True,rtol=2e-12,atol=2e-14,method='DOP853');assert s.success
 return T,lambda t:s.sol(np.remainder(t,T))
def experiment(gs,E,lag,ratio=1.,cycles=1,rtol=2e-9):
 T,phi=pend(E);g=gs[d];I=g*np.array([1.,ratio**2])[d]
 def base(t):
  x=phi(t);y=phi(t/ratio+lag*T);theta=np.array([x[0],y[0]])[d];p=I*np.array([x[1],y[1]/ratio])[d];return theta,p
 def jac(t):
  theta,p=base(t);z=g*np.exp(1j*theta);A=np.zeros((n,n),complex);A[u,v]=z;A[v,u]=z.conj();lam=A[0].sum().real;W=A-lam*np.eye(n);M=np.zeros((N,N));M[:n,:n]=-W.imag;M[:n,n:2*n]=-W.real;M[n:2*n,:n]=W.real;M[n:2*n,n:2*n]=-W.imag
  C=np.zeros((n,m),complex);C[u,idx]=-z;C[v,idx]=z.conj();M[:n,2*n:2*n+m]=C.real;M[n:2*n,2*n:2*n+m]=C.imag
  M[2*n:2*n+m,2*n+m:]=np.diag(1/I);M[2*n+m+idx,u]=-2*z.imag;M[2*n+m+idx,v]=-2*z.imag;M[2*n+m+idx,n+u]=2*z.real;M[2*n+m+idx,n+v]=-2*z.real;M[2*n+m+idx,2*n+idx]=-2*z.real
  assert np.max(abs(Q@M))<1e-12
  return M
 def full(t,y):
  b=y[:n]+1j*y[n:2*n];theta=y[2*n:2*n+m];p=y[2*n+m:];z=g*np.exp(1j*theta);a0,p0=base(t);z0=g*np.exp(1j*a0);lam=2*(z0[0].real+z0[n].real);S=np.zeros(n,complex);np.add.at(S,u,z*b[v]);np.add.at(S,v,z.conj()*b[u]);db=1j*(S-lam*b);J=-2*np.imag(b[u].conj()*z*b[v]);return np.r_[db.real,db.imag,p/I,J]
 t0=.23*T;theta,p=base(t0);y0=np.r_[np.ones(n),np.zeros(n),theta,p];w=rng.normal(size=N);w/=np.linalg.norm(w);h=1e-5;err=np.max(abs((full(t0,y0+h*w)-full(t0,y0-h*w))/(2*h)-jac(t0)@w));assert err<2e-8
 s=solve_ivp(lambda t,f:(jac(t)@f.reshape(N,N)).ravel(),(0,cycles*T),np.eye(N).ravel(),method='DOP853',rtol=rtol,atol=rtol*.01);assert s.success
 F=s.y[:,-1].reshape(N,N);ev=eigvals(F);qerr=np.max(abs(Q@F-Q));sgn,ld=np.linalg.slogdet(F);rad=max(abs(ev));growth=np.log(rad)/cycles/T;sv=np.linalg.svd(F,compute_uv=False)[0];assert qerr<1e-6
 U=np.zeros((N,6));U[:n,0]=1/np.sqrt(n);U[n:2*n,1]=1/np.sqrt(n)
 for j in range(2):
  U[2*n+j*n:2*n+(j+1)*n,2+j]=1/np.sqrt(n);U[2*n+m+j*n:2*n+m+(j+1)*n,4+j]=1/np.sqrt(n)
 from scipy.linalg import null_space
 V=null_space(U.T);Ftr=V.T@F@V;trans=max(abs(eigvals(Ftr)));leak=np.max(abs(U.T@F@V));assert leak<1e-6
 if ratio==1 and cycles==1 and lag==.125 and E==3 and np.all(gs==1) and rtol==2e-11:
  vals,vecs=np.linalg.eig(F);j=np.argmax(abs(vals));w=vecs[:,j].real;w/=np.linalg.norm(w);assert np.max(abs(Q@w))<1e-8
  a0,p0=base(0);y0=np.r_[np.ones(n),np.zeros(n),a0,p0];base_end=solve_ivp(full,(0,T),y0,rtol=2e-12,atol=2e-14,method='DOP853').y[:,-1]
  target=F@w
  print('nonlinear eigenvalue',vals[j], 'linear amplification',np.linalg.norm(target), 'charge tangency',np.max(abs(Q@w)))
  for eps in [1e-4,1e-5,1e-6]:
   plus=solve_ivp(full,(0,T),y0+eps*w,rtol=2e-12,atol=2e-14,method='DOP853');assert plus.success
   delta=(plus.y[:,-1]-base_end)/eps;rel=np.linalg.norm(delta-target)/np.linalg.norm(target);print('nonlinear',eps,np.linalg.norm(delta),rel);assert rel<.003
 return rad,trans,growth,sv,err,qerr,ld,leak
if __name__=='__main__':
 profiles={'uniform':np.ones(2),'power':np.array([1.,2**(-.7)]),'random':rng.uniform(.6,1.4,2)}
 print('profiles',profiles)
 for name,g in profiles.items():
  for E in [2.2,3.,6.]:
   for lag in [0.,.125,.25,.5]:
    r=experiment(g,E,lag);print(name,E,lag,*['%.9g'%x for x in r],flush=True)
 for ratio in [1.,1.01,1.1,np.sqrt(2)]:
  r=experiment(np.ones(2),3.,.125,ratio,cycles=2);print('detune finite horizon',ratio,r,flush=True)
 for lag in [0.,.125,.25,.5]:
  r=experiment(np.ones(2),3.,lag,rtol=2e-11);print('refinement',lag,r,flush=True)
~~~
Only an explanatory comment and blank lines omitted. All programmed assertions passed; observed multiplier radii were inspected from output rather than certified by interval arithmetic. No historical result was modified.

RESUME HERE: PCE120 exact winding orbit is a valid counterexample to universal energy neutrality but numerically spatially unstable across this finite sweep. Do not spend more runs on the same prepared resonance unless a genuinely different mechanism is identified. Next test a scale-free prediction from autonomous interacting dynamics, e.g. gauge-invariant resonance statistics under homogeneous initial conditions and compare with matched random-phase controls; specify an observable not implied by a prescribed hierarchy. No notification warranted; manager audit requested via this file.

# P-Z46 — Localized internal soft mode from reciprocal pair exchange
2026-12-03. Manager audit requested. P1/G1 OPEN. Preflight root AGENTS (8db0201d), state/log/protocol/continuity first sections (f6d32134/4124ec61/ca67d897/61459cfd), BOARD through P-M46, P-Z45 full note at 14419a1a8004b0a4d246bb89943729186016e38d. P-Z45 is extended spin-strain instability, P-M46 rotor orientation; here no strain, rotor, sign wall, externally imposed trap or prepared frequency. Follow manager's localized frequency lane. Full peer auxiliary files, historical transcripts and separate CI not recovered this run. Related established physics: coupled DNLS four-wave mixing and localized modes (https://doi.org/10.1016/j.cam.2011.01.034), spin-mixing solitons (https://doi.org/10.1103/dnr9-14nd, published 2026-09-15); abstracts inspected, no priority claim. No old gates, workflows, board or schedules changed.

## Native Hamiltonian and exact internal stability threshold

Periodic N-site ring, dimensionless units with hopping J=1 (physical energy unit J, time hbar/J); a,b complex classical wave amplitudes normalized to sum n_j=1, n_j=|a_j|²+|b_j|². K discrete positive Laplacian. Autonomous Hamiltonian:
E=a†Ka+b†Kb−g/2 sum n_j²+sum w_j[delta |a_j*b_j|²+eta Re((conj(a_j)b_j)²)].
g>0 focusing, w_j>0, delta,eta>0. Equations i a_t=∂E/∂conj(a), i b_t=∂E/∂conj(b); common phase symmetry gives exact norm conservation and autonomous Hamiltonian gives energy conservation. The on-site pair exchange contributes Bdot=−2 eta sum w_j Im((conj(a_j)b_j)²) to B=sum|b_j|², with opposite transfer in a; hopping contributions cancel in the summed ledger. No external drive. Let A real positive normalized stationary scalar solution (K−g diag(A²))A=mu A. Then a=e^(−i mu t) A,b=0 is exact self-localized preparation, not a claim that arbitrary noise forms it. Define L=K−g diag(A²)−mu I, D=diag(w A²). L>=0 with simple null A: positivity of A and connected nearest-neighbor hopping imply that A is the simple ground eigenvector (Perron-Frobenius after a scalar shift). Equivalently its quadratic form is sum over edges A_j A_k |v_j/A_j−v_k/A_k|². Scalar root solve below samples this branch; no claim it is the global nonlinear energy minimizer.
In co-rotating frame b=x+iy, independent transverse linear dynamics xdot=M y, ydot=−P x, M=L+(delta−eta)D, P=L+(delta+eta)D>0. Squared frequencies are eigenvalues of symmetric P^(1/2) M P^(1/2), by similarity to PM. Inertia therefore equals that of M. For eta<delta all strictly positive, eta=delta exactly one zero squared frequency, eta>delta at least one negative squared frequency (test A in M). This is transverse stability only; scalar density stability is not established here. Exact zero mode is x=0,y=A, and a generalized vector x=−P^(-1)A,y=0 evolves linearly along it. Thus zero squared frequency need not mean bounded dynamics for arbitrary perturbations. At matched delta=eta the FULL nonlinear family a=e^(−i mu t)A cos(theta), b=i e^(−i mu t)A sin(theta) is stationary in the rotating frame: pair terms vanish on substitution; energy anisotropy is 2delta w Re(conj(a)b)^2, invariant under global rotations about spin x. No arithmetic amplitudes or frequency were input. This neutral family is not an attracting selector.

For delta=t d, eta=t e, t→0+, fixed d>e>0, the unique small squared frequency satisfies lambda=t²(d²−e²)c²+O(t³), c=A^T D A=sum w A^4. Proof: PM=L²+t(P1 L+L M1)+t²P1 M1 with P1=(d+e)D,M1=(d−e)D. Simple zero of L² gives analytic eigenvector y=A+t y1+O(t²), eigenvalue t lambda1+t²lambda2+... . Multiplication by A^T gives lambda1=0; first-order equation gives L y1=−(I−AA^T)M1 A. Second-order projection then yields lambda2=A^T P1 (L y1+M1 A)=(d²−e²)c². Hence the measured oscillation frequency is linear in weak interaction and proportional to weighted inverse participation, not fixed by a universal number.

Independent spatial-control falsifier: if density anisotropy uses w_d and pair exchange uses w_e, both positive, replace M=L+delta D_d−eta D_e. Critical eta_c=min_{v!=0}(v^T(L+delta D_d)v)/(v^T D_e v), exact by inertia; positive P throughout. In particular eta_c<=delta (sum w_d A^4)/(sum w_e A^4), not universal eta/delta=1. Thus the exact matched threshold follows from matching the constitutive channels rather than localization alone. No logarithmic or prime spectrum, and no relation to RH critical line inferred.

## Executed receipt
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. N=41,81, g=4, initial root seed exp(−distance), normalized. Uniform, inverse-distance power law, and seeded random positive w. 36 matched spectral calculations (18 sign/zero and 18 asymptotic checks), 4 unmatched thresholds each checked at three coupling values, 18 finite-angle stationary residual checks, 18 full Hamiltonian trajectories (3 profiles × 3 regimes × 2 tolerances). All assertions passed. Scalar mu=−1.95708625380979, IPR=.719466809942949, max A²=.841838562424557, next L eigenvalue 1.9632381/1.9586266 at N41/81. N41 uniform/power/random lowest squared frequencies at eta=.05: .003856874920/.003796951154/.003742376677; eta=.10: absolute residual <=3.42e−14; eta=.15: −.006430328074/−.006330516560/−.006239352105. At t=.01,.001,.0001 relative deviation from asymptotic coefficient <=.000707,.000071,.000008 respectively across both sizes. Unmatched eta_c (N41 power/random) .1007550436511/.1015258830733; N81 .1007550436511/.1016104862119. N-dependent random profile is independently seeded, not a fixed realization embedded in larger ring. Finite-angle residual <=1e−10 by assertion (last 5.36e−13). DOP853 trajectories seeded in respective linear eigenmode, amplitude 1e−6; times min(20,3/sqrt(abs(lambda))) or 20 at zero. Measured projected growth/oscillation vs linear prediction max scaled deviation 3.696274e−6, energy absolute drift 1.665335e−15, total norm drift 1.065815e−14. At zero numerical eigenvalue slightly negative, initialization inadvertently includes tiny generalized-mode admixture sqrt(max(0,−lambda)); measured ~3.7e−6 drift is consistent with that and does not indicate physical growth. Exact rotated family tested separately. Prepared tiny eigenmode tests linearization, not spontaneous formation, long-time saturation or full stability. No laboratory validation or interval enclosure.

Reproduction (equivalent compact form of the two executed local scripts):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import root
from scipy.integrate import solve_ivp
def setup(N):
 I=np.eye(N);K=2*I-np.roll(I,1,axis=0)-np.roll(I,-1,axis=0)
 d=np.minimum(np.arange(N),N-np.arange(N));a=np.exp(-d);a/=np.linalg.norm(a)
 def fun(z):
  A=z[:-1];mu=z[-1];return np.r_[K@A-4*A**3-mu*A,A@A-1]
 sol=root(fun,np.r_[a,a@K@a-4*np.sum(a**4)],tol=1e-11)
 assert sol.success and np.linalg.norm(fun(sol.x))<1e-10
 A=sol.x[:-1];mu=sol.x[-1];L=K-np.diag(4*A*A+mu)
 ev=eigh(L,eigvals_only=True);assert abs(ev[0])<1e-10 and ev[1]>.1
 return K,A,mu,L,d
def profiles(d):
 return [np.ones(len(d)),(1+d)**(-1.),np.random.default_rng(4612).uniform(.5,1.5,len(d))]
def modes(L,A,w,delta,eta):
 D=np.diag(w*A*A);P=L+(delta+eta)*D;M=L+(delta-eta)*D
 e,U=eigh(P);assert e[0]>0
 S=(U*np.sqrt(e))@U.T;Si=(U/np.sqrt(e))@U.T
 z,V=eigh(S@M@S);return z,S,Si,V
def rhs(K,mu,w,delta,eta,a,b):
 n=abs(a)**2+abs(b)**2
 return np.r_[K@a-(4*n+mu)*a+w*(delta*abs(b)**2*a+eta*np.conj(a)*b*b),K@b-(4*n+mu)*b+w*(delta*abs(a)**2*b+eta*np.conj(b)*a*a)]
def run(N,j,delta,eta,tol):
 K,A,mu,L,d=setup(N);w=profiles(d)[j];z,S,Si,V=modes(L,A,w,delta,eta)
 lam=z[0];v=V[:,0];y=S@v;x=-(Si@v)*np.sqrt(max(0,-lam))
 b=1e-6*(x+1j*y)/np.linalg.norm(x+1j*y);a=A*np.sqrt(1-np.vdot(b,b).real)+0j
 def f(t,z):return -1j*rhs(K,mu,w,delta,eta,z[:N],z[N:])
 def en(a,b):
  return (np.vdot(a,K@a)+np.vdot(b,K@b)).real-2*np.sum((abs(a)**2+abs(b)**2)**2)+np.sum(w*(delta*abs(a*b)**2+eta*np.real((np.conj(a)*b)**2)))
 T=min(20.,3/np.sqrt(abs(lam))) if abs(lam)>1e-10 else 20.
 ts=np.linspace(0,T,151);sol=solve_ivp(f,(0,T),np.r_[a,b],t_eval=ts,rtol=tol,atol=tol*1e-2,method='DOP853');assert sol.success
 q=Si@sol.y[N:].imag;obs=v@q/(v@q[:,0])
 pred=np.exp(np.sqrt(-lam)*ts) if lam < -1e-10 else np.cos(np.sqrt(lam)*ts) if lam>1e-10 else np.ones(len(ts))
 err=np.max(abs(obs-pred))/max(abs(pred));E=en(a,b)
 drift=max(abs(en(z[:N],z[N:])-E) for z in sol.y.T);norm=max(abs(np.sum(abs(sol.y)**2,axis=0)-1))
 assert err<2e-5 and drift<1e-8 and norm<1e-8
 return lam,err,drift,norm,obs[-1]
for N in (41,81):
 K,A,mu,L,d=setup(N);W=profiles(d)
 print('ground',N,mu,np.sum(A**4),np.max(A*A),eigh(L,eigvals_only=True)[1])
 for j,w in enumerate(W):
  for eta in (.05,.1,.15):
   z,*_=modes(L,A,w,.1,eta);print('mode',N,j,eta,z[0])
   assert (z[0]>1e-5 if eta<.1 else z[0]<-1e-5 if eta>.1 else abs(z[0])<1e-10)
  for ep in (.01,.001,.0001):
   z,*_=modes(L,A,w,ep,.5*ep);pred=.75*ep**2*np.sum(w*A**4)**2
   print('asym',N,j,ep,z[0]/pred);assert abs(z[0]/pred-1)<.02
  for theta in (.1,.4,.7):
   a=A*np.cos(theta);b=1j*A*np.sin(theta)
   assert np.linalg.norm(rhs(K,mu,w,.1,.1,a,b))<1e-10
 for j in (1,2):
  H=L+np.diag(.1*A*A);V=np.diag(W[j]*A*A)
  e,Q=eigh(H);R=(Q/np.sqrt(e))@Q.T;tc=1/eigh(R@V@R,eigvals_only=True)[-1]
  approx=.1*np.sum(A**4)/np.sum(W[j]*A**4)
  test=[eigh(H-tc*f*V,eigvals_only=True)[0] for f in (.99,1,1.01)]
  assert test[0]>0 and abs(test[1])<1e-12 and test[2]<0 and tc<=approx+1e-12
  print('unmatched',N,j,tc,approx,test)
rows=[]
for j in range(3):
 for eta in (.05,.1,.15):
  a=run(41,j,.1,eta,1e-10);b=run(41,j,.1,eta,1e-12)
  print('trajectory',j,eta,a,b);rows.extend([a,b]);assert abs(a[-1]-b[-1])<1e-4
print('max errors',np.max(np.array(rows)[:,1:4],axis=0))
~~~
Physical prediction: calibrate hopping, nonlinear focusing, two anisotropic coupling coefficients and spatial profiles independently; prepare localized polarized wave, measure both quadratures of transverse field after small phase-controlled excitation. Compare onset of exponential growth with generalized Rayleigh quotient and stable frequency with IPR scaling. A single null mode alone cannot prove neutral dynamics because the conjugate quadrature can have secular shear. Physical realization of exactly matched pair/density coefficients and isolation not established; optical two-component lattice or effective spinor realization requires separate Hamiltonian calibration. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped threshold and perturbation theorem, no general RH falsification. RESUME: do not repeat matched soft-mode sweeps. A distinct next question is autonomous localization formation under reciprocal pair exchange from broadband preparations, with actual local norm flux and independent spectral readout, subject to manager's nonoverlap check. Manager audit requested here.

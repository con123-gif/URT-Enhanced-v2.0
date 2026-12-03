# PCE47 — autonomous delay redistribution with exchangeable wave action

2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite Hamiltonian envelope model only. P1/G1 OPEN. Manager handoff, no BOARD edit. Resume PCE46 commit 701ee2cedd7c39524f9ed51e7d760266f26f1981, exact patch retrieved. AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, BOARD 50fe37dc through M48, CONE_ENERGY 66f5f61a, SCATTERING 9a87e999, SPIRAL_INTERACTIONS 63cdcb79 checked (large records sampled, not exhaustive). M48 asks protected finite-loop observable or exclusion; this complements PCE46 by testing whether reciprocal length feedback can select echo delay ratios, rather than manager's globally expanding scale or scattering specialist's relative orientations. Earlier full transcripts, auxiliary files and latest separate Cathedral CI verdict not exhaustively retrieved. No CI acceptance or literature priority claim. No protected file, old research or schedule changed.

## Model, independently specified

N coupled single-mode cavities with positive tunable lengths l_i, fixed total length L, equal wave speed c0, mode coefficient b=pi*c0 (length/time), complex canonical amplitudes a_i (square root of action), uniform positive mechanical mass M, momenta p_i in the zero-sum length tangent space, fixed symmetric nonnegative connected coupling W, W_ii=0, W*1=1. g is a coupling frequency. Use the conservative envelope Hamiltonian
H=sum p_i^2/(2M)+sum b |a_i|^2/l_i - g a^* W a.
This is a model of reciprocal mode exchange and piston pressure, not a derived moving-boundary acoustic PDE. The coupling is assumed length-independent; amplitude action is exact within this canonical model, only an approximation for a general physical acoustic system. The constraints enforce ideal rigid total length and tangent momenta, not separately conserved local actions. Mechanical lengths are free coordinates, not prescribed. H has units energy, J=sum |a_i|^2 has units action. Equations i da/dt=(diag(b/l_i)-gW)a, dl/dt=p/M, dp_i/dt=b|a_i|^2/l_i^2 - (b/N)sum_j |a_j|^2/l_j^2. Consequently H,J,L and sum p=0 exactly conserved. Bare delay tau_i=l_i/c0. No primes, zeta, golden constants, or imposed logarithmic phases.

## Exact static elimination and selection threshold

Set r_i=|a_i|. By Cauchy-Schwarz,
sum b r_i^2/l_i >= b (sum r_i)^2/L,
equality exactly at l_i=L r_i/sum r for strictly positive r. If some r vanish this is an infimum with zero lengths at those sites, outside the positive-length domain. All phases can align to minimize -g a^*W a since g>0 and W nonnegative. Thus for every state H>=r^T B r, B=(b/L)11^T-gW, with equality for positive r, aligned phases and zero momentum at the corresponding lengths. Fix J>0. Let ell=L/N, w0=b/ell and lambda2>0 the smallest nonzero eigenvalue of I-W. B has eigenvalue w0-g on the uniform vector and -g(1-lambda) on each orthogonal Laplacian mode. Hence the uniform relative equilibrium a_i=sqrt(J/N) exp[-i(w0-g)t], l_i=ell,p_i=0 is the unique global energy minimum modulo phase when g lambda2>w0. On connected W, equality requires all phases equal, and strict spectral inequality requires uniform r. If g lambda2<w0, a real tangent perturbation with optimal lengths lowers energy, so the equilibrium is not a local minimum. At equality the reduced energy is flat along the critical subspace as long as amplitudes remain positive. Strict inequality yields nonlinear orbital Lyapunov stability locally on fixed J,L by the positive constrained Hessian (or compact local sublevel separation); no asymptotic capture in an isolated Hamiltonian model is implied.

For complete W_ij=1/(N-1), i!=j, reduced energy equals
[b/L-g/(N-1)](sum r)^2+gJ/(N-1).
If g<w0(N-1)/N the global infimum is the single occupied cavity with the other lengths tending to zero, not an interior ground state. At equality all positive phase-aligned preparations with lengths proportional to r have the same energy, including continuously variable delay ratios. Above threshold the ground state has all delays equal. Therefore this exact exchange/pressure law does NOT autonomously select a nontrivial geometric progression or golden additive collision. No claim about stable excited branches or other constitutive laws. A finite mechanical stop would modify the minimization near collapse; not modeled.

## Dynamical threshold, signed energy, and protected measurement

Linearize in the co-rotating frame a=exp[-i(w0-g)t](a0+u+iv), a0=sqrt(J/N). Restrict u,v,x=l-ell,p to the zero-sum tangent space (remove norm and global phase). For a Laplacian eigenvector with eigenvalue lambda>0, put h=g lambda, C=b a0/ell^2 and K=2b a0^2/ell^3. Exact linearized equations are
u'=h v, v'=-h u+C x, x'=p/M, p'=2C u-K x.
The second-order squared-frequency matrix is similar to the real symmetric matrix
[[h^2,-C sqrt(2h/M)],[-C sqrt(2h/M),K/M]].
Its determinant is (h K/M)(h-w0) because 2C^2/K=w0. Trace is positive. Hence h<w0 gives one growing and one decaying exponential mode even though the fixed-length wave dynamics is unitary, whereas h>w0 gives two nonzero real oscillation frequencies. Equality is a zero mode, no nonlinear claim beyond static flatness. The signed determinant (and the instability boundary) isolates the mechanical feedback independently of M and J, but absolute frequencies depend on both. The frozen wave spectrum is strictly positive at the uniform point when 0<g<w0 since eigenvalues of W lie in [-1,1]. For sparse long rings lambda2=1-cos(2pi/N) <=1 for N>=4, so uniform delay selection is impossible throughout that positive frozen-spectrum interval, even though uncoupled fixed-length wave propagation conserves norm. Complete graph lambda2=N/(N-1)>1 allows a positive interval of stable uniform configurations. This is an exact model-class contrast, not a universal physical law. Couplings in the stable interval are strong relative to bare carrier, so a weak-coupling rotating-wave derivation would not justify that regime for a real acoustic device; a calibrated envelope emulator is the appropriate first test.

## Executed checks and controls

Local Python/NumPy/SciPy; seed 471203. 128 static/linear cases: N=3,5,8,12; complete, ring, circular distance power law exponent .7, seeded symmetric random circulant weights; each normalized row sum 1, g=.45,.8,.95 and 1.1/lambda2 times w0, M=.4,2. Last g deliberately tests the analytic threshold and can exceed the positive frozen spectrum regime; it is not a physical positive-spectrum claim. Compared independently assembled full squared-frequency matrix with per-mode analytic symmetric blocks, full first-order growth rate, and direct optimal-length energy with reduced quadratic form. Maximum eigenvalue discrepancy 9.094947017729282e-13. At g=.95,w0=1, N=8 lambda2 complete 1.14285714 (stable), ring .29289322, power .91627756, random .91729872 (unstable). N=12 lambda2 complete 1.09090909 (stable), ring .13397460, power .80819051, random .90719553 (unstable). Random N=3 is structurally identical to complete after normalization; not independent disorder there.

12 full nonlinear integrations (six preparations, two masses), with fixed total length, actual reciprocal forces and conserved action. All g<w0. Perturbations chosen along the predicted unstable eigenmode or pure length displacement on the stable branch; tests are not unbiased capture trials. Initial perturbation 1e-5 in dimensionless canonical coordinates, stop at t=30 or four predicted e-folds. Stable complete N=5,g=.9 and N=8,g=.95 remained small (final modal norm ratios .36 to .99); unstable complete N=5,g=.65, ring N=5,g=.9, power/random N=8,g=.9 grew by ~54.595-54.598, consistent with exp(4). Maximum modal trajectory discrepancy normalized to peak linear norm 7.43453466e-5. Maximum absolute H drift 1.90436555e-11, J drift 5.44095879e-11, L drift 1.10134124e-13. All assertions passed. These small-amplitude simulations test local growth and reciprocity, not eventual localization, collapse or asymptotic capture. No interval certification or laboratory measurements.

Reproduction, executed with OPENBLAS_NUM_THREADS=1:
~~~python
import numpy as np
from scipy.linalg import eigh, null_space, expm
from scipy.integrate import solve_ivp
rng=np.random.default_rng(471203)
def graph(n,kind):
 d=np.minimum(np.arange(n),n-np.arange(n));w=np.zeros(n)
 if kind=='complete':w[1:]=1
 if kind=='ring':w[d==1]=1
 if kind=='power':w[1:]=d[1:]**(-.7)
 if kind=='random':
  for k in range(1,n//2+1):w[d==k]=rng.uniform(.1,2)
 return w[(np.arange(n)[:,None]-np.arange(n))%n]/w.sum()
errs=[]; cases=[]; count=0
for n in [3,5,8,12]:
 for kind in ['complete','ring','power','random']:
  W=graph(n,kind); Q=null_space(np.ones((1,n))); lam,V=eigh(Q.T@(np.eye(n)-W)@Q); a0=1/np.sqrt(n); b=1.; ell=1.; J=1.; K=2*b*a0*a0/ell**3;c=b*a0/ell**2
  for g in [.45,.8,.95,1.1/lam[0]]:
   for M in [.4,2.]:
    d=g*lam; D=Q.T@(g*(np.eye(n)-W))@Q
    z=np.zeros_like(D); I=np.eye(n-1)
    A=np.block([[z,D,z,z],[-D,z,c*I,z],[z,z,z,I/M],[2*c*I,z,-K*I,z]])
    pred=[]
    for h in d:
     vals=eigh([[h*h,-c*np.sqrt(2*h/M)],[-c*np.sqrt(2*h/M),K/M]],eigvals_only=True)
     pred.extend(vals)
    B=np.block([[D@D,-c*D],[-2*c*I/M,K*I/M]])
    err=np.max(abs(np.sort(np.linalg.eigvals(B).real)-np.sort(pred)));assert err<1e-11;errs.append(err)
    growth=max(np.linalg.eigvals(A).real); expected=np.sqrt(max(0,-min(pred)));assert abs(growth-expected)<1e-7
    amp=rng.uniform(.2,2,n);amp/=np.linalg.norm(amp);length=n*amp/amp.sum();direct=np.sum(amp**2/length)-g*amp@W@amp
    reduced=amp.sum()**2/n-g*amp@W@amp;assert abs(direct-reduced)<1e-13
    count+=1
   if g==.95:cases.append((n,kind,lam[0],g*lam[0]>1))
print('static/linear cases',count,'max error',max(errs));print('positive frozen uniform g=.95 cases',cases)
rows=[]
for n,kind,g in [(5,'complete',.9),(5,'complete',.65),(5,'ring',.9),(8,'power',.9),(8,'random',.9),(8,'complete',.95)]:
 W=graph(n,kind); Q=null_space(np.ones((1,n))); lam,V=eigh(Q.T@(np.eye(n)-W)@Q); v=Q@V[:,0]; a0=1/np.sqrt(n); c=a0; K=2*a0*a0; h=g*lam[0]
 for M in [.6,1.8]:
  D=np.array([[0,h,0,0],[-h,0,c,0],[0,0,0,1/M],[2*c,0,-K,0]])
  eig,U=np.linalg.eig(D); rate=max(eig.real); unstable=rate>1e-7
  if unstable:
   j=np.argmax(eig.real); mode=U[:,j].real; mode/=np.linalg.norm(mode)
  else: mode=np.array([0.,0.,1.,0.])
  eps=1e-5; u,vi,x,p=eps*mode; a=np.full(n,a0,complex)+(u+1j*vi)*v;a/=np.linalg.norm(a); l=np.ones(n)+x*v; pp=p*v
  def rhs(t,y):
   a=y[:n]+1j*y[n:2*n]; l=y[2*n:3*n];p=y[3*n:];da=-1j*(a/l-g*W@a);f=abs(a)**2/l**2;f-=f.mean();return np.r_[da.real,da.imag,p/M,f]
  T=min(30.,4/rate) if unstable else 30.
  y=np.r_[a.real,a.imag,l,pp];sol=solve_ivp(rhs,[0,T],y,rtol=1e-11,atol=1e-13,method='DOP853',t_eval=np.linspace(0,T,401));assert sol.success
  a=sol.y[:n]+1j*sol.y[n:2*n];l=sol.y[2*n:3*n];p=sol.y[3*n:]; E=np.sum(abs(a)**2/l+p*p/(2*M),axis=0)-g*np.sum((a.conj()*(W@a)).real,axis=0)
  de=max(abs(E-E[0]));dn=max(abs(np.sum(abs(a)**2,axis=0)-1));dl=max(abs(l.sum(axis=0)-n));assert max(de,dn,dl)<1e-8
  ar=a*np.exp(1j*(1-g)*sol.t); obs=np.stack([v@ar.real,v@ar.imag,v@(l-1),v@p])
  pred=np.stack([expm(D*t)@obs[:,0] for t in sol.t],axis=1);err=np.max(np.linalg.norm(obs-pred,axis=0))/np.max(np.linalg.norm(pred,axis=0));assert err<.015,(kind,err)
  rows.append((n,kind,g,M,rate,np.linalg.norm(obs[:,-1])/np.linalg.norm(obs[:,0]),err,de,dn,dl))
print('nonlinear rows');[print(row) for row in rows];print('max errors',np.max(np.array([r[-4:] for r in rows]),axis=0))
~~~

Physical measurement: build/calibrate a conservative coupled-mode emulator with movable frequency-setting elements, fixed sum of lengths and independent measurement of b,g,W,J,M. Prepare uniform mode occupation, perturb in measured Laplacian eigenvectors, record length and wave amplitude quadratures, compare product of the two squared normal frequencies (or signed exponential rate) against (h K/M)(h-w0). Vary M without changing g,W,b; threshold must remain unchanged. Compare complete and ring with same row sum, plus power/random couplings. Actual cavity coupling may depend on length and wave action may not be exactly conserved; those change the predicted Hessian. Mechanical stops, damping, finite mode spacing, mode hybridization, and calibration uncertainty are not modeled. Parameters investigator-selected, not fitted. No evidence of prime statistics or zeta modes. No claimed substantial fundamental physical discovery or decisive global falsification; no user notification. Manager independent audit requested.

RESUME HERE: this model gives uniformity or a redistribution instability, not a nontrivial arithmetic selector. Do not perform more parameter sweeps. Investigate a native positive-energy wave formulation with geometry-dependent coupling and exact reciprocal pressure, or derive an experimentally measurable sum rule excluding instability when the eliminated wave operator is a genuinely local acoustic continuum; avoid overlap with manager M48 local strain work. Prior evidence and schedules unchanged.

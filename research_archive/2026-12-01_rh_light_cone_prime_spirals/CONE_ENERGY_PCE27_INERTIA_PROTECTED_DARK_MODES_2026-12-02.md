# PCE27 — Inertia-protected dark modes and their nonlogarithmic density (2026-12-02)

Preflight: AGENTS 8db0201d, continuity 61459cfd, BOARD 8872d454 (P-M26), CONE_ENERGY.md stationary Hessian (66f5f61a), PCE26 d6a376cc, PCE22 c62a5e6c and PCE23 d9f7e761 inspected. The manager explicitly assigns inertia-invariant observable ratios/selection rules, not another gap sweep. This is a stationary small-signal selection theorem, distinct from PCE26's finite-amplitude frozen Bohr spectra. Recovered conversation summaries and separate archive comparison used; not every historical transcript or prior certificate replayed. Old Cathedral research state, log and protocol inspected but not modified; separate project only. No prior evidence, protected workflows, gates, peer files or schedules changed.

## Exact protected-subspace theorem

Use the PCE-HESSIAN finite connected graph model H=-2 sum_edges w Re(conj(a_u) exp(i theta_e) a_v)+sum_chords P_e²/(2I), with tree angles fixed at zero and independent chord angles. Positive weights, fixed action N=sum|a|²=n. Units: reference hopping energy J0, time hbar/J0, occupation unit fixed, reduced inertia in energy*time² units; physical frequency is reduced frequency times J0/hbar. No arithmetic or golden inputs. Let A be real positive weighted adjacency at zero flux, Lambda its largest eigenvalue and r>0 its Perron vector normalized r^T r=n. At a=r, theta=P=0 in the rotating frame, H+Lambda N has a minimum. On r-perp (global phase and action removed), m=Lambda Id-A restricted, m>0. With canonical wave q=sqrt(2) Im(delta a), p=-sqrt(2) Re(delta a), projected mixed matrix c inherited from chord column C_u=-sqrt(2)w r_v, C_v=+sqrt(2)w r_u, D_ee=2w r_u r_v, the quadratic Hamiltonian is
H2=(p^T m p+q^T m q+2q^T c theta+theta^T D theta+P^T P/I)/2.
The positive squared-frequency matrix is L(I)=W K W, K=[[m,c],[c^T,D]], W=diag(sqrt(m),I^(-1/2)Id). K>0 follows from tree connectivity and the edge-square phase energy. This is a derived graph model, not a claim about spacetime.

Let R project onto rotor coordinates. Differentiate with respect to log I: L'=-(RL+LR)/2. For simple normalized eigenvector v with squared frequency lambda, lambda'=-lambda||Rv||². At degeneracy, first derivatives of local analytic eigenbranches are the eigenvalues of the restriction of L' to the eigenspace, namely -lambda times the compression of R. This follows by differentiating the eigenvalue equation and projecting onto that eigenspace (real symmetric analytic matrices admit local analytic eigenbranches). Thus any stationary positive branch must have a rotor-free eigenvector at that point; no cancellation between positive and negative participation. Writing v=(z,0) yields m² z=lambda z and c^T sqrt(m)z=0, equivalently m z=sqrt(lambda) z and c^T z=0. Conversely every such z gives the same exact eigenpair for ALL I>0. The multiplicity of an inertia-independent branch is the dimension of this common subspace; accidental crossings with bright modes may add instantaneous eigenvectors but not permanent protected branches. This characterizes exact invariance of absolute frequency, NOT every possible invariant frequency ratio between two moving bright branches.

Because C^T q=0 is precisely q_u/r_u=q_v/r_v on every dynamic chord, a protected mode does not drive linear rotor torque. With p,q initially in that eigenspace and rotors initially at rest, linear motion remains pure wave. Conversely an external linear torque source acting only on rotor coordinates has zero projection into that subspace in mass-normalized normal coordinates; a rotor-only sensor/actuator misses these eigenfrequencies. Finite amplitude may violate this linear selection rule. This is a concrete falsifiable distinction between the spectrum of the positive Hamiltonian and the spectrum of a specific local observable.

## Exactly solvable geometry, not imposed frequency grid

Take full rooted binary tree depth L, each parent-child hopping w_l>0 depending only on child depth l, and a positive chord g_l joining the two siblings of every parent. Symmetry and Perron uniqueness give r constant on each shell. Therefore dark wave eigenvectors must have equal values on each sibling pair. In fact every adjacency eigenvector satisfying this is shell-constant: root and level 1 are constant; if levels l-1,l constant, the eigenvalue equation at each level-l vertex fixes the sum of its two children from the common parent, vertex and sibling values. Its children must be equal by the chord constraint, so level l+1 is also constant. Induct. Conversely shell-constant modes lie in invariant radial space and satisfy C^T q=0. In orthonormal shell basis e_l=2^(-l/2)1_depth_l, A_rad has diagonal (0,g_1,...,g_L), adjacent entries sqrt(2) w_l, no others. Positive offdiagonals imply simple eigenvalues beta_0<...<beta_L by the tridiagonal recurrence, and beta_L=Lambda. Exactly L nonzero inertia-protected frequencies occur, omega_j=beta_L-beta_j (j=0..L-1); the omitted beta_L corresponds to global phase/action. Thus L protected modes in a graph with 2^(L+1)-1 sites, not a prime-generated ladder.

Constant weights w_l=w, g_l=g: t=sqrt(2)w. A_rad is the constant Jacobi Toeplitz chain g Id+t nearest-neighbor adjacency minus g times the root projection. Rank-one interlacing makes its empirical eigenvalue CDF differ from the Toeplitz CDF by at most 1/(L+1). Toeplitz eigenvalues g+2t cos(k pi/(L+2)), k=1..L+1. Largest radial eigenvalue tends to g+2t by Rayleigh bounds from the principal subchain and the unperturbed Toeplitz chain. Therefore empirical protected frequencies divided by 4t converge weakly to the arcsine distribution on [0,1], CDF (2/pi) asin(sqrt(x)). The isolated root may create an outlier outside the bulk, which does not affect this weak limit. The spectrum is bounded in physical units for fixed couplings; this is an ordinary band density, not an unbounded logarithmic/arithmetic hierarchy. This limit is of the protected subset, not the full bright spectrum.

Even a ratio within the exactly protected subset is not coupling-invariant in general. At L=2 the radial matrix is [[0,t,0],[t,g,t],[0,t,g]]. As g tends to zero from above its eigenvalues tend to (-sqrt(2)t,0,sqrt(2)t), so ratio of largest to smallest protected frequency tends to 2. As g/t tends to infinity, Weyl bounds and the Schur complement of the root show beta_2=g+t+O(t²/g), beta_1=g-t+O(t²/g), beta_0=O(t²/g). The ratio is then asymptotic to g/(2t), unbounded. The g=0 endpoint itself has no active chords and is not used for the protected count. Thus exact inertia protection is not sufficient for a universal frequency ratio under independent material variations. No assertion that every possible protected ratio or nonlinear law is impossible.

## Executed certificate and controls

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 25 finite geometry instances (five depths L=2..6, five families: uniform sibling, depth-power-law sibling w_l,g_l proportional to l^-1/2, randomly rewired chord endpoints, independently perturbed tree/chord weights, ordinary path with triangles). For each, computed dark nullspaces within all adjacency eigenspaces and 3 positive full mixed eigensystems at I=.1,1,10. Seven additional L=2 coupling tests, also three full eigensystems each: total 96 mixed eigensystems. Four independent large radial tridiagonal calculations. Numerical grouping tolerance 1e-9, near-zero constraint norm threshold 1e-9; absence of dark modes in finite controls is numerical to that threshold, not a theorem for all random/path graphs. All radial counts, eigenvector residual and frequency-matching assertions passed. Largest direct mixed eigenvector residual 2.1254836603529865e-11 across all tests (unnormalized absolute squared-frequency residual); not a CI or laboratory receipt. Unused variables in code have no associated test.

Counts across L=2,3,4,5,6: uniform and power sibling exactly 2,3,4,5,6; rewire, random-weight sibling and path zero each at the numerical thresholds. L=6 uniform protected frequencies [0.468039,1.158374,1.953214,2.718821,3.332166,3.710970]; depth-power control [0.596278,0.962727,1.395974,1.825000,2.163416,2.619320]. L=2 t=1 ratios for g=.001,.1,.5,1,2,10,100 respectively 1.9996465093,1.9654132252,1.8538807173,1.8019377358,1.9641326989,5.5938763164,50.5093751366. Arcsine empirical CDF maximum distances at L=32,128,512,2048 respectively .0526985322,.0143729622,.0037488705,.0009568724. No fit, zeta comparison, nonlinear time dynamics, external material measurements or claims of literature novelty. Power-law and random controls use independent prescribed couplings, not matched total hopping energy. All are local finite-model comparisons.

Reproduction as executed:
~~~python
import numpy as np
from scipy.linalg import eigh, null_space

def model(L,kind,g=.5,seed=19):
 n=2**(L+1)-1;c=np.arange(1,n);p=(c-1)//2;u=c[::2];v=c[1::2];lev=np.floor(np.log2(np.arange(1,n+1))).astype(int);w=np.full(n-1,1/np.sqrt(2));z=np.full(len(u),g)
 if kind=='rewire':v=np.random.default_rng(seed+L).permutation(v)
 if kind=='random':
  rng=np.random.default_rng(seed+L);w*=rng.uniform(.7,1.3,len(w));z*=rng.uniform(.7,1.3,len(z))
 if kind=='power':w*=lev[c]**(-.5);z*=lev[u]**(-.5)
 if kind=='path':p=np.arange(n-1);u=np.arange(0,n-2,2);v=u+2
 A=np.zeros((n,n));np.add.at(A,(p,c),w);np.add.at(A,(c,p),w);np.add.at(A,(u,v),z);np.add.at(A,(v,u),z)
 a,U=eigh(A);r=U[:,-1];r*=np.sign(r.sum());r*=np.sqrt(n);M=a[-1]*np.eye(n)-A
 C=np.zeros((n,len(u)));C[u,np.arange(len(u))]=-np.sqrt(2)*z*r[v];C[v,np.arange(len(u))]=np.sqrt(2)*z*r[u];D=np.diag(2*z*r[u]*r[v]);Q=null_space(r[None,:]);m=Q.T@M@Q;cc=Q.T@C
 ds=[];dark=[];i=0
 while i<n-1:
  j=i+1
  while j<n-1 and abs(a[j]-a[i])<1e-9:j+=1
  V=U[:,i:j];Z=null_space(C.T@V,rcond=1e-9) if np.linalg.norm(C.T@V)>1e-9 else np.eye(j-i)
  for vec in (V@Z).T:ds.append(a[-1]-a[i]);dark.append(vec)
  i=j
 ds=np.sort(ds);dark=np.array(dark).reshape(-1,n);rad=np.column_stack([(lev==l)/np.sqrt(2**l) for l in range(L+1)])
 if kind in ('flat','power'):
  B=rad.T@A@rad;assert np.linalg.norm(A@rad-rad@B)<1e-10
  b=eigh(B,eigvals_only=True);ref=np.sort(b[-1]-b[:-1]);assert len(ds)==L and np.max(abs(ds-ref))<1e-10
  assert np.linalg.norm(dark-dark@rad@rad.T)<1e-8
 H=np.block([[m,cc],[cc.T,D]]);lam,V=eigh(m);root=(V*np.sqrt(lam))@V.T
 maxerr=0.; minbright=1.
 for I in (.1,1.,10.):
  W=np.zeros_like(H);W[:n-1,:n-1]=root;W[n-1:,n-1:]=np.eye(len(u))/np.sqrt(I);f,Z=eigh(W@H@W);assert f[0]>0
  for q in dark:
   x=np.r_[Q.T@q,np.zeros(len(u))];val=q@M@q;err=np.linalg.norm(W@H@W@x-val**2*x);maxerr=max(maxerr,err);assert err<1e-8
  if len(ds): assert max(min(abs(np.sqrt(f)-d)) for d in ds)<1e-8
 return ds,maxerr
if __name__=='__main__':
 worst=0
 for L in (2,3,4,5,6):
  for kind in ('flat','power','rewire','random','path'):
   d,e=model(L,kind);worst=max(worst,e);print(L,kind,len(d),np.round(d,6),e)
 for g in (.001,.1,.5,1,2,10,100):
  d,e=model(2,'flat',g);print('ratio',g,d[-1]/d[0]);worst=max(worst,e)
 from scipy.linalg import eigh_tridiagonal
 for L in (32,128,512,2048):
  diag=np.full(L+1,.5);diag[0]=0;b=eigh_tridiagonal(diag,np.ones(L),eigvals_only=True);d=np.sort(b[-1]-b[:-1])/4
  F=2/np.pi*np.arcsin(np.sqrt(np.clip(d,0,1)));ks=max(np.max(abs(F-np.arange(1,L+1)/L)),np.max(abs(F-np.arange(L)/L)));print('cdf',L,ks)
 print('worst',worst)
~~~

## Manager handoff

A calibrated oscillator network with independently measured hopping strengths, chord inertias and prepared small perturbations around its symmetric minimum should exhibit identical L shell-mode resonances across inertia settings in a shell-resolved wave sensor, with zero corresponding linear response to a rotor-only torque drive. Perturb sibling symmetry (or rewire) and repeat; exact decoupling is no longer guaranteed. Independently vary g/w and compare protected frequency ratios to the derived radial Jacobi matrix, not a fitted logarithmic grid. This is a model-specific experimental prediction; noise, dissipation, nonlinearity and calibration errors not modeled. No evidence here for an arithmetic-specific law or universal critical half-exponent. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linear model theorem, local certificate executed; independent manager audit pending. P1 OPEN. No substantial fundamental discovery notification. Retire this particular symmetry-protected tree ladder as a selector of universal logarithmic frequencies. A separate next task, only if manager agrees or a defensible independent mechanism exists, is to determine whether exact dark-mode selection survives nonlinear reciprocal feedback via an invariant manifold, and whether there is a measurable leakage timescale under independently calibrated symmetry breaking; do not repeat inertia sweeps or generic static gaps. All prior records preserved.

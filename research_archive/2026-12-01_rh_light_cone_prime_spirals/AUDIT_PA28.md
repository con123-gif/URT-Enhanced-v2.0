# PA28 — 2026-12-02 — finite-rate flux equilibration cannot rescue an annealed shape instability

Manager handoff: BOARD.md 6449b529e14332ea37837fe8952a6ee5653eec78, P-M28 and explicit Independent Audit assignment; PA27 blob 2e5cafa13404aaf5380623cf18e8b6e2242d053f; OBLIGATIONS.md 2c85ea5b046432ec43e9ae28a69da1d859c8d4a6 (I28), MANUSCRIPT b30e776f6fcba4f8aba7b8e0129417205f48db69, AUDIT e667c91f; root AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd inspected. Project subdirectory AGENTS absent (404). Current explicit corrections and prior PA27 conversation recovered; full older November discussions and unrelated Cathedral queue not retrieved. Distinct new audit is finite-rate reciprocal bath/shape dynamics, not manager's forthcoming vacuum calculation. No prime frequencies, zeta amplitudes or target fit. Status is scoped internal mathematics, not laboratory or literature novelty.

## Independent M28 and I28 audit

Compact U(1) harmonic quantization: the two handle Wilson angles are periodic modulo 2pi if large gauge transformations along both handles are admitted, and their conjugate momenta in the periodic wavefunction sector are integer multiples of hbar. On the punctured torus those gauge windings may be chosen trivial in a small disk about the puncture; the peripheral loop is homologically trivial. This assumes the trivial magnetic bundle/sector, no background charge or theta-angle shifting electric momenta, no boundary holonomy constraints removing large gauge transformations, and standard periodic quantization. It is not mandatory for a noncompact gauge group or arbitrary boundary conditions. With calibrated E0, PA27 gives E=E0 q, q=y m²+(n-x m)²/y. No source-free process transfers between the integer electric sectors; a thermal contact must be added. Frozen versus annealed is a physical protocol distinction, not an ambiguity of differentiation.

Independent sign check: at the hex point, sixfold orbit symmetry gives <q'>=0 and <(q')²>=<q²>/2 for traceless strain S with S²=I. Thus F''/E0=<q>-b<q²>/2. At b>=pi, b q_min=2b/sqrt(3)>2, so all nonzero sector contributions to this expression are strictly negative. For a determinant-one matrix L, L^-T=J L J^-1 for the integral quarter-turn J; by Gaussian Poisson summation Z(b,L)=(pi/b)Z(pi²/b,L). This holds along all area-preserving strain paths and transfers the strict sign of -partial² log Z to lower b. The prefactor in F is 1/b, not 1/(pi²/b), but positive, so sign is invariant. The one-dimensional m=0 subsector proves cusp free-energy runaway by Poisson lower bound. Accepted M28 in the stated harmonic model; no claim of full photon/vacuum or material dynamics. The new finite-rate argument below establishes a stronger conclusion for a specified class of baths, not all conceivable environments.

I28 independent analytic review: a source supported epsilon inside a ball at distance d from the wall cannot reach the wall before d-epsilon; the boundary-induced difference has zero initial data and needs another d-epsilon to return to the receiver. Homogeneous local Dirichlet or covariant Neumann boundaries and hyperbolic principal symbol give this finite propagation, unaffected by the constant -1/4 shift in the auxiliary wave. The shifted low-mode cosh is a spectral filter, not the physical time dynamics or physical negative energy. Thus strict D>C suffices for receiver U up to cusp depth C/2. Smoothness of the filtered kernel permits diagonal restriction; all low modes and local overlaps required. Relative complete cusp cancellation uses M26's trivial peripheral character. Finite wall discrete eigenvalues need not equal the continuum eigenvalues. Dirichlet heat domination applies through positivity/killed diffusion and unitary phase domination; no Neumann counterpart assumed. I27 quantitative constants not independently re-audited here, and I28 flat simulations not independently replayed. Accept scoped causal kernel identity, not a hardware bandwidth or spatial quadrature claim.

## NEW: finite positive relaxation rates yield a real growing shape mode

Let x denote a small area-preserving scalar strain, not the conformal real coordinate of M28. Constrain other shape directions mechanically for this scalar measurement, or use the multidirectional extension below. Energies in E0 units, time in an independently calibrated t0 unit; dimensionless inertia M=I/(E0 t0²)>0, damping d=Gamma/(E0 t0)>=0, material spring k>=0. q_i(x)=q_i+f_i x+q_i x²/2+O(x³) for the specified exponential strain. Let p_i^eq(x)=exp(-b q_i(x))/Z(x), b=E0/(k_B temperature). At x=0, p=p^eq, mean f_i zero by symmetry. Set K_f=sum p_i q_i + k, g_i=sqrt(p_i)(f_i-mean f), K_a=K_f-b||g||². The mechanical generalized force is minus the mean energy derivative and material spring force, NOT a separately inserted annealed potential. Frozen stiffness K_f positive. M28 at k=0 gives K_a negative.

Add a differentiable charge-changing, finite-state, irreducible, reversible continuous-time Markov thermal contact with column generator W(x), W(x)p^eq(x)=0, detailed balance at each x. This is an extra bath model, not source-free Maxwell. Let P=diag(p), A=-P^-1/2 W(0) P^1/2, symmetric positive semidefinite with kernel sqrt(p); restrict w=P^-1/2 delta p to its orthogonal complement. Differentiate stationarity W'p=-W p_eq'; p_eq'=-b P^1/2 g. Then the exact linearization is

 M x_ddot+d x_dot+K_f x+g^T w=0,
 w_dot=-A(w+b g x).

For an exp(s t) mode with real s>0, eliminate w=-b A(sI+A)^-1 g x. If lambda_j>0 are the bath relaxation eigenvalues and c_j=|<v_j,g>|², the dispersion function is

 D(s)=M s²+d s+K_f-b sum_j c_j lambda_j/(s+lambda_j).

D(0)=K_a<0 and D(+infinity)=+infinity. D'(s)=2Ms+d+b sum c_j lambda_j/(s+lambda_j)²>0 for s>=0 because K_a<0 implies nonzero coupled force variance. Exactly one positive real root s*. No oscillatory exponentially growing eigenmode: for Re(s)>0 the imaginary part of D(s) is Im(s) times [2M Re(s)+d+b sum c_j lambda_j/|s+lambda_j|²], strictly positive factor. Pure bath modes have nonpositive eigenvalues. Thus any finite nonzero equilibration rate yields a linear instability even when frozen response is restoring. This excludes rescue by simply slowing a passive ergodic bath. An exactly disconnected/frozen bath is singular: only force variance in the relaxing subspace participates, so K_a must be replaced by K_f-b||Proj_(ker A)^perp g||². A positive additional k greater than -K_a at k=0 rescues linear stability, and it is a separate material contribution.

Scaling the bath by r>0, the positive growth rate s*(r) is strictly increasing (D decreases in r at fixed s>0). It is bounded above by the positive root of M s²+d s+K_a=0, approached as r->infinity. For finite positive unscaled relaxation eigenvalues, setting s=r u gives the slow-bath limit u_0>0 defined uniquely by K_f=b sum c_j lambda_j/(u_0+lambda_j), so s*/r->u_0. For an all-sector reset bath with rate r, u_0=-K_a/K_f exactly. Thus long-lived apparent mechanical stiffness can mask a slow instability; finite observation time is a physical discriminator. The characteristic time diverges when r->0. There is no universal exponent set by arithmetic or curvature.

The existence/uniqueness proof extends to a reversible self-adjoint nonnegative relaxation generator on a countable sector space if the equilibrium distribution is normalized, the force variance finite, differentiation/linearization justified in the weighted Hilbert space, and g has no component in its kernel. Replace the sum by the spectral measure of g; the limit at zero follows dominated convergence even if there is no spectral gap. A general quantum bath, memory kernel, coherent transition dynamics or nonreversible reservoir is not covered. For multidimensional shape with positive definite inertia, nonnegative damping and K_a having a negative direction, use the symmetric matrix version D(s)=M s²+d s+K_f-b G^T A(sI+A)^-1 G. Its lowest eigenvalue is negative at zero, positive at large s, so a real unstable mode exists; the scalar uniqueness statement is not transferred to several directions.

Thermodynamic consistency of the finite-state model: define dimensionless total isothermal free energy
 L=M x_dot²/2+k x²/2+sum p_i q_i(x)+(1/b)sum p_i log p_i.
Along the reciprocal mechanical equation and Markov dynamics with instantaneous detailed balance,
 L_dot=-d x_dot²-(1/(2b))sum_(i,j) (J_ij-J_ji) log(J_ij/J_ji)<=0,
 where J_ij=W_ij p_j (off-diagonal). Derive by cancellation of the shape work and the detailed balance equality W_ij p_j^eq=W_ji p_i^eq. This is free-energy dissipation into an isothermal contact, not a closed conservative field; actual heat supplied to system is sum q_i p_dot_i, and mechanical damping heat must be included in bath bookkeeping. The Hessian of L, restricted to normalized perturbations, is K_f x²/2+x g^T w+||w||²/(2b)+M x_dot²/2. Its completed square proves linear energy stability if K_a>0 (strict asymptotic decay needs damping/coupling). No bath microscopic Hamiltonian assumed or fabricated.

## Executed numerical audit

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pa28.py. Three separately specified detailed-balance kinetic mechanisms: all-sector reset, nearest-neighbor heat-bath flux jumps along triangular lattice axes, and those local jumps with seeded random symmetric rate multipliers. Finite shell invariant under hex symmetry m²+mn+n²<=37. Eight b/direction combinations, 4 rates per mechanism = 96 growth-root versus full nonsymmetric Jacobian eigensystems, and 96 additional restoring material spring controls. Power-law rate controls: ten r=10^(+/-p), p=1..5, verifying slow and fast limits. Compared shell 37 versus 55; max K_a discrepancy 5.4489746e-13. Initial smaller shell 19 versus 37 failed the requested 1e-7 convergence tolerance at b=.8; increased cutoff and reran all assertions successfully. This is finite truncation refinement, not a uniform tail bound on kinetic eigenvalues. At b=pi, K_f=.15915494309189535, K_a=-.13080611026723396; M=1.3,d=.17. Rates r=.02,.2,2,20 yield:
 reset: .01576286108,.10387650626,.22203111385,.25414085880
 local: .03630981452,.15925897800,.24196781395,.25670300169
 random: .03378669036,.15070152539,.23788693099,.25615223355
 Maximum growth root vs full eigenvalue discrepancy 4.52793185e-14. Reset slow limit s/r=.82187903012; measured at r=1e-5 .82186303560. Fast limit .25849071981; measured at r=1e5 .25848982973. All final assertions executed and passed. Rates, damping and inertia are arbitrary independently controlled dimensionless examples, not fitted physical constants. No lab, full Maxwell-photon PDE, bath Hamiltonian or CI execution.

Reproduction (executed):
~~~python
import numpy as np
from scipy.linalg import eigh, eigvals
from scipy.optimize import brentq
from scipy.special import expit
rng=np.random.default_rng(20261202)
def model(b,N,angle,kind):
 k=np.array([(m,n) for m in range(-2*N,2*N+1) for n in range(-2*N,2*N+1) if m*m+m*n+n*n<=N]); y=np.sqrt(3)/2
 L=np.array([[np.sqrt(y),0],[.5/np.sqrt(y),1/np.sqrt(y)]])
 v=k@L.T; q=(v*v).sum(1)
 S=np.array([[np.cos(2*angle),np.sin(2*angle)],[np.sin(2*angle),-np.cos(2*angle)]])
 qp=np.einsum('ij,jk,ik->i',v,S,v); p=np.exp(-b*q);p/=p.sum();f=np.sqrt(p)*(qp-p@qp);K=p@q;K0=K-b*(f@f)
 assert abs(p@qp)<1e-12 and K0<0
 if kind=='reset': A=np.eye(len(p))-np.outer(np.sqrt(p),np.sqrt(p))
 else:
  A=np.zeros((len(p),len(p)));lookup={tuple(a):i for i,a in enumerate(k)}
  for i,a in enumerate(k):
   for e in [(1,0),(0,1),(1,-1)]:
    j=lookup.get(tuple(a+e))
    if j is None:continue
    w=1. if kind=='local' else rng.uniform(.2,2.)
    x=b*(q[j]-q[i]); u=w*expit(-x);z=w*expit(x)
    A[i,i]+=u;A[j,j]+=z;A[i,j]=A[j,i]=-np.sqrt(u*z)
 assert np.linalg.norm(A@np.sqrt(p))<1e-12
 lam,V=eigh(A);assert abs(lam[0])<1e-12 and lam[1]>0;w=(V[:,1:].T@f)**2;lam=lam[1:];assert abs(w.sum()-f@f)<1e-12
 return K,K0,A,f,lam,w
def root(K,A,f,lam,w,b,M,d,r,extra=0):
 def fun(s):return M*s*s+d*s+K+extra-b*np.dot(w,r*lam/(s+r*lam))
 assert fun(0)<0
 fast=2*(-fun(0))/(d+np.sqrt(d*d-4*M*fun(0)))
 s=brentq(fun,0,fast*1.001,xtol=1e-15);assert abs(fun(s))<1e-11 and s<fast
 return s,fast
maxerr=0.;count=0; maxkdiff=0.
for b in [.8,1.5,np.pi,5.]:
 for a in [0.,.41]:
  K,K0,A,f,lam,w=model(b,37,a,'reset');K2,K02,*_=model(b,55,a,'reset');maxkdiff=max(maxkdiff,abs(K0-K02));assert abs(K0-K02)<1e-7
  for kind in ['reset','local','random']:
   K,K0,A,f,lam,w=model(b,37,a,kind)
   for r in [.02,.2,2.,20.]:
    M,d=1.3,.17;s,fast=root(K,A,f,lam,w,b,M,d,r)
    n=len(f);J=np.zeros((n+2,n+2));J[0,1]=1;J[1,0]=-K/M;J[1,1]=-d/M;J[1,2:]=-f/M;J[2:,0]=-b*r*A@f;J[2:,2:]=-r*A
    ev=eigvals(J);mx=ev.real.max();assert abs(mx-s)<1e-10;assert sum(ev.real>1e-9)==1
    maxerr=max(maxerr,abs(mx-s));count+=1
    J[1,0]-=(-K0+.1)/M;ev=eigvals(J);assert ev.real.max()<1e-9
   if a==0 and b==np.pi:print(kind,'K frozen/static',K,K0,'roots',[root(K,A,f,lam,w,b,1.3,.17,r)[0] for r in [.02,.2,2.,20.]])
print('eigensystem comparisons',count,'max growth discrepancy',maxerr,'max cutoff K0 difference',maxkdiff)
K,K0,A,f,lam,w=model(np.pi,37,.0,'reset');M,d=1.3,.17
u=-K0/K
for pwr in [1,2,3,4,5]:
 r=10.**(-pwr);s,fast=root(K,A,f,lam,w,np.pi,M,d,r);print('slow',r,s/r,u);assert abs(s/r-u)<10*r
for pwr in [1,2,3,4,5]:
 r=10.**pwr;s,fast=root(K,A,f,lam,w,np.pi,M,d,r);assert abs(s-fast)<2/r
print('fast',s,fast,'slow limit',u)
print('all assertions passed')
~~~

Physical test: independently calibrate E0, temperature, mechanical inertia and friction; measure the charge-sector relaxation spectrum at fixed geometry and the frozen force variance before measuring small free strain evolution at the symmetric point. Change charge-transition rate without changing equilibrium probabilities; compare frozen control, finite reversible contact, and independently added restoring spring. Predict real slow exponential departure at every nonzero rate if K_a<0, with rate derived from measured susceptibility rather than a fit to the shape trajectory. Flat conformal control yields the same harmonic flux physics. An actual charged bath, geometry actuator, environmental heat exchange and material stiffness must be realized and characterized. No arithmetic-specific observable is identified.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-rate theorem and audited M28 sign/I28 causal identity. No autonomous prime emergence, no fundamental RH physical-law discovery, no broad hypothesis falsification; P1 OPEN. Manager handoff: accept scoped M28 and I28, do not infer that slowing thermal contact produces genuine stability, distinguish measured frozen stiffness from long-time response. Next audit manager's actual next vacuum calculation when available, especially local UV counterterms and matched geometry subtraction; no repeat flux sweep. No old evidence, manager board, workflows, gates or schedules altered. No substantial fundamental discovery notification.

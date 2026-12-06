# PSI95 — thermal elastic strain screens the many-channel leakage hierarchy
2026-12-06. THEOREM (specified model, leading pole susceptibility) / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Independent audit requested. Continuation of PSI94, commit 2e844566f8397885708d1d97988c07cc65a9d0e9 (exact patch read), PSI93, and manager board M106 (many-channel escape distribution handoff). Read AGENTS.md, opening relevant excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, SPIRAL_INTERACTIONS, current board tail; latest Cathedral summary 2026-12-06 04:57:40 UTC reports PASS on 8bedbf9, not a verification of this result. Recovered conversation excerpts on signed prime spiral cancellation, golden tunnel controls and earlier elastic-wave logarithmic susceptibility; no original historical scripts recovered from conversations. No claim of mathematical priority. Separate RH project only; no alteration of native gates, workflows, queue, board or schedules.

## Independent physical preparation and exact signed response
Reuse PSI94 equal segments with s>=2, h=2, j0=1, b=1/2, m=2s, n=m-1, root A with offdiagonal 1/2, dark D_j=sqrt(2/m) sin(pi*j/2), independent identical semi-infinite radiation leads at even j. For the specified frozen onsite detunings and root stiffness 3I+eps(A+eta V), lead stiffness 3I minus nearest-neighbor adjacency and link -sqrt(eps delta), take eps=.3 and delta=.2 in the certificate. Positivity for sufficiently small eta follows from the root Schur-complement norm bound of PSI94. Total harmonic Hamiltonian is conserved after preparation.

Prepare the detunings using an auxiliary *local physical elastic chain*: displacement vector f=(f_1,...,f_{s-1}), fixed f_0=f_s=0, gradient Gf with (Gf)_j=f_j-f_{j-1} for j=1,...,s. Auxiliary energy is sum of kinetic energies plus (J/2)||Gf||²+(kappa/2)||f||², J>0, kappa>=0. Canonical classical equilibrium at temperature T_aux gives f Gaussian with covariance k_B T_aux (J G^T G+kappa I)^(-1). This follows directly by completing squares in the Boltzmann density. The auxiliary Hamiltonian is positive with fixed ends. Quasistatic strain-to-onsite-frequency transduction d_j=(Gf)_j is the chosen physical coupling: use dimensionless f measured in a reference displacement unit, dimensionless strain per lattice spacing absorbed in eta, and J,kappa energies in this unit. Set k_B T_aux=J=1 in homogeneous controls. Snapshot/freeze before launching the main oscillation, rather than asserting a simultaneously coupled thermal bath. No fitted parameters, prime, golden or zeta frequencies are inputs to the homogeneous law.

PSI94's exact first-order relation is x=-B^+d/sqrt(s), B=b times path incidence with known column signs. Because sum_j d_j=0, cumulative sums telescope. With S diagonal of those orientation signs, x=-Sf/(b sqrt(s)) exactly. Thus the actual physical strain correlations remove one inverse gradient in the radiation response; the signed radiation covariance is
Q_x = k_B T_aux/(b² s) S (J L+kappa I)^(-1) S,
L=G^T G (Dirichlet tridiagonal 2,-1,-1).
Independent leads still do not imply independent leakage. The analytic pole obeys -Im y=delta*(-Im g(y))||Pq||²; at small eta, its imaginary part is eta² delta*(-Im g(0))||x||²+O(eta³) for each fixed f,s, where g(y)=(eps*y-i sqrt(4-eps² y²))/2. This coefficient, not unrestricted survival, is the observable. To convert to physical pole energy decay rate multiply by sqrt(k0/mass)*eps/sqrt(3) as in PSI94. Positive stiffness holds pointwise for sufficiently small eta; Gaussian f is unbounded, so not uniformly at fixed eta.

## Screening crossover and thermodynamic distinction
Write r=kappa/J. Diagonalize L: ell_k=4 sin²(pi*k/(2s)), k=1,...,s-1. Then Z=J b²||x||²/(k_B T_aux s) has the law sum_k chi²_1/[s²(r+ell_k)]. Its Laplace transform at u>=0 is product_k (1+2u/[s²(r+ell_k)])^(-1/2), for independent standard Gaussian mode coordinates. For r=0 this is exactly PSI94's normalized bridge law; ordinary *unpinned elastic thermal strains* therefore preserve it even though the detunings sum to zero. For r>0 fixed the covariance eigenvalues flatten at the low-k end, with bounded inverse stiffness; the normalized Z tends to zero. The nontrivial extensive normalization Y=s Z has mean (1/s)sum_k 1/(r+ell_k) -> 1/sqrt(r(r+4)), by Riemann sum and substitution t=tan(theta/2) in integral_0^pi dtheta/(pi*(r+2-2cos theta)). Var(Y)=2/s² sum_k (r+ell_k)^(-2)<=2/(s r²). Thus Y concentrates in mean square, and E exp(-uY) tends to exp(-u/sqrt(r(r+4))) at fixed u. This is a genuine loss of the broad stretched-exponential rate distribution in the ordered limit, not a loss of Hamiltonian conservation. Correlation length in lattice spacings is 1/[2 asinh(sqrt(r)/2)], from the discrete Green-function recurrence.

Critical crossover: take r=a²/s² at fixed a>=0, then Z converges in distribution via its Laplace transform to sum of independent chi²_1/(a²+pi² k²), k>=1. Domination follows from s² ell_k>=4k²; the infinite log product converges uniformly on compact u. With Euler's sinh product the exact limiting transform is
L_a(u)=[(sinh(a)/a)/(sinh(sqrt(a²+2u))/sqrt(a²+2u))]^(1/2),
interpreting sinh(a)/a=1 at a=0. No arithmetic input. For any fixed finite a, large u has stretched-exponential exponent sqrt(u), but a fixed nonzero physical pinning as s grows is NOT this finite-a regime. Distinguish the eta->0, size->infinity and pole-envelope limits; no uniform pole separation or full time-domain tail is established. For arbitrary positive bond stiffnesses J_j the exact Q_x remains valid with J L replaced by G^T diag(J_j) G; golden, power and random stiffness controls need not diagonalize in the sine basis.

## Physical discriminant
Build equal-length elastic segments with a separately measurable auxiliary chain whose endpoints are clamped. Calibrate J, grounding kappa and strain-to-frequency shift eta independently. Prepare a reproducible thermal strain snapshot (or sample the actual displacement field and program calibrated tuning elements); excite the dark mode and measure signed nodal displacements and radiative linewidth. Compare ungrounded versus grounded cases and vary s at fixed r, then repeat at r=a²/s². The distribution and normalized scale are predicted above without fitting. Controls: heterogeneous bond stiffnesses from golden binary, smooth quadratic and seeded random profiles, all positive; independent onsite Gaussian case in PSI94; exact cumulative cancellation for common-mode detunings in PSI94. The present experiment is a numerical model of frozen strain, not a laboratory observation, not active feedback, and not a reciprocal dynamical interaction between the auxiliary and radiating systems. No prime frequency hierarchy is produced. The inverse-square eigenvalues are static covariance, not wave frequencies. Conventional elastic screening explains the effect; no fundamental RH-specific law is established or ruled out broadly.

## Executed numerical receipt
Local container Python/NumPy/SciPy (seed 9501): 60 continued resonance calculations, 600,000 Gaussian equilibrium snapshots in 15 configurations (s=4,8,16; unpinned, pinned, golden, quadratic, random). Max relative first-order node derivative error .0006706968570381814; max imaginary leakage identity discrepancy 1.0111672860040944e-16; max relative covariance Frobenius discrepancy .016640202595179596; max absolute empirical Laplace discrepancy .0017913278394773302. All assertions passed. For r=.3, s=16,64,256,1024,4096, mean Y=.7690168509942683,.852592379193841,.873486274542678,.8787097483798875,.8800156168391898; variances .1526106822747743,.04633025338524063,.012093665384855769,.0030553602236230433,.0007658365482438293. At u=10, s=4096, a=0,1,3,10, finite transforms .31966046679596705,.33193654409869094,.4060435889016294,.6494400676994254 versus limits .3196604074665212,.3319364802340137,.40604349358470204,.6494397656564868. No independent audit or laboratory validation.

Replay (executed in container with OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.linalg import eig
rng=np.random.default_rng(9501)
phi=(1+np.sqrt(5))/2
mx=0.; ident=0.; count=0; cov_err=0.; lap_err=0.; samples=0; table=[]
for s in [4,8,16]:
 h=2;m=s*h;n=m-1;nodes=np.arange(h,m,h)-1
 A=np.diag(np.full(n-1,.5),1)+np.diag(np.full(n-1,.5),-1)
 D=np.sqrt(2/m)*np.sin(np.pi/2*np.arange(1,m)); U=np.zeros((n,s))
 for j in range(s): U[2*j,j]=np.sqrt(s)*D[2*j]
 B=U.T@A[:,nodes]; C=-np.linalg.pinv(B)/np.sqrt(s); b=.5
 G=np.diff(np.vstack([np.zeros((1,s-1)),np.eye(s-1),np.zeros((1,s-1))]),axis=0)
 signs=np.sign(np.diag(B[:-1,:])); R=-np.diag(signs)/(b*np.sqrt(s))
 assert np.max(abs(C@G-R))<1e-12
 L=G.T@G; k=np.arange(1,s); lam=4*np.sin(np.pi*k/(2*s))**2
 for name,J,r in [('unpinned',np.ones(s),0.),('pinned',np.ones(s),.3),('gold',1+.3*(np.floor((np.arange(s)+1)/phi)-np.floor(np.arange(s)/phi)),.3),('power',1+(np.arange(s)/s)**2,.3),('random',1+rng.random(s),.3)]:
  K=G.T@(J[:,None]*G)+r*np.eye(s-1); Q=np.linalg.inv(K)
  if name in ('unpinned','pinned'): assert np.max(abs(np.linalg.eigvalsh(Q)[::-1]-1/(r+lam)))<1e-10
  X=rng.normal(size=(40000,s-1))@np.linalg.cholesky(Q).T; Y=X@G.T@C.T; Z=b*b*np.sum(Y*Y,axis=1)/s
  cov_err=max(cov_err,np.linalg.norm(Y.T@Y/len(Y)-R@Q@R.T)/np.linalg.norm(R@Q@R.T)); samples+=len(X)
  for u in [1.,10.,100.]:
   exact=np.exp(-.5*np.log1p(2*u*np.linalg.eigvalsh(Q)/s**2).sum()); empirical=np.mean(np.exp(-u*Z));lap_err=max(lap_err,abs(exact-empirical))
  for f in X[:2]:
   d=G@f; v=np.zeros(n);v[::2]=d;pred=C@d
   for eta in [1e-4,1e-5]:
    y=0j; eps=.3;delta=.2
    for _ in range(100):
     g=(eps*y-1j*np.sqrt(4-(eps*y)**2))/2
     H=A+eta*np.diag(v)+delta*g*np.diag(np.isin(np.arange(n),nodes)); ev,W=eig(H); i=np.argmax(abs(D@W)); yn=ev[i]; q=W[:,i]
     if abs(yn-y)<2e-14: break
     y=yn
    else: raise AssertionError('iteration')
    assert np.linalg.norm(H@q-yn*q)<1e-11
    q=q*np.exp(-1j*np.angle(D@q)); g=(eps*yn-1j*np.sqrt(4-(eps*yn)**2))/2
    err=np.linalg.norm(q[nodes]/eta-pred)/max(np.linalg.norm(pred),1e-12)
    mx=max(mx,err); ident=max(ident,abs(-yn.imag-delta*(-g.imag)*np.sum(abs(q[nodes])**2)));count+=1
    assert err<.035
for s in [16,64,256,1024,4096]:
 k=np.arange(1,s); lam=4*np.sin(np.pi*k/(2*s))**2
 for a in [0.,1.,3.,10.]:
  u=10.; r=a*a/s**2; val=np.exp(-.5*np.log1p(2*u/(s*s*(r+lam))).sum()); z=np.sqrt(a*a+2*u); lim=np.sqrt((np.sinh(a)/a if a else 1)/(np.sinh(z)/z)); table.append((s,a,val,lim))
  if s==4096: assert abs(val-lim)<.001
 r=.3; mu=np.sum(1/(r+lam))/s; var=2*np.sum(1/(r+lam)**2)/s**2
 if s==4096: assert abs(mu-1/np.sqrt(r*(r+4)))<.001 and var<.003
 print('pinned',s,mu,var)
assert cov_err<.04 and lap_err<.008 and ident<1e-11
print('poles',count,'max relative derivative error',mx,'identity',ident,'samples',samples,'cov error',cov_err,'laplace error',lap_err)
print('crossover',table)
~~~

RESUME HERE: manager M106 handoff partially addressed for leading resonance rate distribution, not integrated escape. Next replace frozen detuning with a reciprocal dynamic elastic field, derive the independent temporal strain spectrum and measure energy exchange/sidebands versus quasistatic prediction, controlling bath energy and bandwidth. Do not import the static covariance as an eigenfrequency law. No user notification warranted. Previous work preserved.

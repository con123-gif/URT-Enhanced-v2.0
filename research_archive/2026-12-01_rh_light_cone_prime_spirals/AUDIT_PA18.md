# P-A18 — 2026-12-02 UTC — independent load-phase replay and movable threshold detector node

Manager handoff. Read root AGENTS.md, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md (e201b242f3872ab4eba4e0a10494e64860e64f37, P-M18), AUDIT_PA17.md, SCATTERING_PS16.md (e8f22080dc1be754f4528bca0b904add2596ff7a). Blob IDs. Supplied conversation and prior checkpoint used; full earlier conversations and unrelated Cathedral queue not freshly recovered. Separate project as instructed. For background on regular vs exceptional half-line threshold behavior see Aktosun, Klaus, Weder https://arxiv.org/abs/1105.1794 (not used as a premise for the following elementary calculation). No priority claim. No protected changes, board edits, schedule edits, or physical gate closures.

## P-M18 independent audit: AGREE in stated scope

At fixed lambda=k^2+m^2, m=1/2, the 2D conformal perturbation produces (L-lambda) u_i'=2 lambda f u_i. With +i omega t convention, at each cusp v=u_j contains incoming exp(+ikr) and outgoing exp(-ikr); delta u is outgoing. The bilinear Green boundary term (delta u) partial_r v-v partial_r(delta u) equals 2ik delta S_ji after summing normalized cusp widths. The common y^(1/2) factors cancel in the Wronskian against boundary measure 1/y; their derivatives cancel as well. Therefore delta S=-i lambda/k integral f U^T U. No complex conjugate in this first pairing. On real k, unitarity and symmetry imply conjugate U=U S^*, via uniqueness of scattering states. Thus i S^* delta S=lambda/k integral f U^* U, a positive Gram matrix for nonnegative f. Strict positivity for open positive support follows by unique continuation and independent incoming amplitudes, under the manager's regularity assumptions. Trace is minus the variation of det S phase, not plus. Angular Fourier normalization requires normalized period one and actual decaying evanescent tails. Equal broad collar loads produce the common phase in the fixed-k derivative limit only; not a uniform small-k statement, finite perturbation equivalence, or a constant-curvature Teichmuller deformation. P-M18 excludes common phase protection under general local conformal loads, not all arithmetic rigidity.

Independent replay uses direct global solve for junction amplitude and outward slopes with exact matrix exponentials of independently specified one-slab loads on each line (not manager's product in amplitude coordinates). Independent Gauss quadrature of the unperturbed overlap. 60 cases: n=2,3,5; equal/one-port/power/random load; 5 k. Max normalized derivative error 3.4501769e-9 at centered epsilon=1e-5; finite-amplitude (epsilon=.04) flux defect 1.2571513e-13, reciprocity 1.2568196e-13, Hermitian defect 6.7550842e-15, min PSD eigenvalue -4.44e-16 (roundoff; one-port load semidefinite). All assertions passed. This is a passive star surrogate and not a numerical solution of modular geometry.

## New discriminator: moving the node changes the observed threshold power while the cutoff stays fixed

Independent nonarithmetic scalar half-line model:
  rho(x) u_tt-u_xx+m^2 u=0, rho=exp(2 epsilon f), m=1/2,
  u_x(0)=a u(0), a=-1/4, f supported on [1,2].
Dimensionless time tau=c_wave t_phys/ell, x in units ell. The boundary term a|u(0)|^2/2 is negative but the TOTAL energy is strictly positive: integral(|u'|^2+m^2|u|^2) >= m|u(0)|^2 follows by expanding integral |u'+m u|^2. Since |a|<m, the potential form is bounded below by (1-|a|/m) times the positive bulk form, with positive kinetic rho. Energy conserved after forcing. This is a stable passive total field model with effective negative boundary stiffness, requiring independent engineering/calibration of that boundary; not a claim that a standalone negative spring stores positive energy. At epsilon=0 there is a positive-frequency bound mode at lambda=m^2-a^2, so all conclusions below explicitly concern the continuum spectral projection, not the unprocessed causal signal. Finite positive/negative density loads cannot introduce negative eigenvalues by the same form bound. No arithmetic input.

Let v(k,x) be the real regular solution with v(k,0)=1, v_x(k,0)=a. It solves v''+[k^2+(k^2+m^2)expm1(2 epsilon f)]v=0. At k=0 and epsilon=0, v=1+a x. Outside support it is affine at threshold, with node X(epsilon)=b-v(0,b)/v_x(0,b), b=2, provided derivative is nonzero and X>b. These hold locally near epsilon=0. Differentiate in epsilon, holding the physical boundary condition fixed. W=v delta v'-v' delta v has W'=-2m^2 f v^2, W(0)=0. At x=X, W=-v' delta v. Differentiating v(0,X(epsilon))=0 gives

    dX/d epsilon = -2 m^2 integral f v^2 dx / v_x(0,b)^2       (PA18.1)

at epsilon=0 (at other epsilon include rho in the integrand). Positive loading strictly moves the node inward whenever support overlaps a nonzero field. For f=1 on [1,2], predicted derivative -19/6; actual X(.04)=3.87505545946 versus X(0)=4. The continuum cutoff m is exactly unchanged because the exterior is unchanged. This is actual movement of a physical readout node, not a reference-plane phase translation. For the power-law step-profile control the derivative is -1.2421875; for seeded signed random step profile +.1024965299; zero load gives zero. No parameter is fitted.

For distinct physical source and detector x,y>=b, define the retarded Green function with exp(-i omega t), outgoing w=e^(ik(x-b)). Its kernel is -v(k,min(x,y)) w(max(x,y))/(ik v(k,b)-v_x(k,b)), because derivative jump is -1. Imaginary part, equivalently the normalized continuum spectral density times pi, is

    Im G_xy(k)= k v(k,x) v(k,y)/(v_x(k,b)^2+k^2 v(k,b)^2).    (PA18.2)

This is a kernel for force density in the differential equation (equivalently weighted spectral measure with corresponding source normalization), not a probability when x differs from y. It is a positive semidefinite rank-one kernel over external probes at each k, though an off-diagonal entry may be negative. It follows directly by expanding the free regular solution beyond b, or from the outgoing Wronskian. Analyticity in k^2 holds for finite x and fixed bounded compact f by the ODE. At ordinary positions v(0,x) nonzero, the leading power is k. At the node v(k,X)=k^2 v_2(X)+O(k^4); if v_2(X) nonzero, one node in the source/receiver pair gives k^3, two nodes k^5. At zero load v_2(4)=-16/3, so nonzero persists for small epsilon. For m>0 the corresponding smooth threshold-windowed causal amplitude tails are t^(-3/2), t^(-5/2), t^(-7/2), provided drive transform is nonzero at m. Standard endpoint calculation in PA17/PS16: omega-m~k^2/(2m), coefficient Gamma(1+j/2)(2m)^(j/2) times leading density, phase exp[i pi(1+j/2)/2]. Full bound-mode removal and finite-window errors still matter; no time-domain integration in this run.

Concrete measurement: place calibrated independent force/displacement probes at x=3,4, then at moved X after loading. Measure complex cross-admittance in a narrow band above c_wave/(2ell), keeping exterior and physical time fixed. With load .04, the old x=4 detector has ordinary exponent 1 again, while the moved x=3.875055 node yields exponent 5 for collocated measurement or 3 with source at x=3. Test across calibrated bandwidth; finite node-location error eventually restores generic k scaling. Compare zero loading, quadratic step load, signed random load and pure reference-plane redefinition. Negative cross-density is allowed by reciprocal energy conservation and is not negative dissipation. This is a concrete threshold-law counterexample in an independently generated wave system, not physical derivation of arithmetic or universal RH law.

### Conditional connection to modular calibration (not an autonomous zeta result)

PA17's one-cusp regular expansion S(k)=-exp(2ik r_*+O(k^3)), r_*=log Y_*, gives normalized threshold standing wave v_0=lim_{k->0} u(k)/(2ik); its constant cusp term is y^(1/2)(r-r_*). If the regular expansion and differentiability in epsilon are jointly controlled up to k=0, P-M18's i S^* S' formula then gives dr_*/d epsilon=-2m^2 integral f |v_0|^2 dmu. This needs the regularity hypotheses (no threshold obstruction/embedded singularity in the perturbative family, appropriate convergence on support); it is NOT certified for arbitrary perturbed modular geometry by the star or half-line tests. In the unperturbed modular constant-channel Green kernel between two cusp rings, factorization of the continuum density into Eisenstein constant terms supplies the same k, k^3, k^5 hierarchy, up to fixed ring normalizations, provided discrete components are excluded and no other channels contribute. Full cusp force projections and threshold perturbation uniformity remain OPEN. The independent half-line calculation demonstrates why a universal exponent cannot be read directly from the cutoff, even without importing zeta data.

## Executed receipts and reproduction

Python NumPy/SciPy, local container, OPENBLAS_NUM_THREADS=1 python /tmp/pa18.py, exit 0. 60 star comparisons, 4 node derivative controls, 28 independent cross-Green comparisons (two loads, 3+4 pairs, 4 k each). Measured last-pair finite-difference slopes k=.001 to .0005: unloaded .9999534730,2.9999663491,4.9999792251; loaded .9999514901,2.9999659028,4.9999803155, and old-node collocated 1.0003377640. These are finite numerical checks of exact analytic power laws, not fitted asymptotic evidence. No actual lab data, no CI claim.

~~~python
import numpy as np
from scipy.linalg import expm
from numpy.linalg import solve,norm
from numpy.polynomial.legendre import leggauss
m=.5
rng=np.random.default_rng(20261202)
def star(k,loads,eps):
 n=len(loads); lam=k*k+m*m; M=[]
 for a,b,f in loads:
  def P(l,q2):return expm(l*np.array([[0.,1.],[-q2,0.]]))
  p=P(b-a,k*k+lam*np.expm1(2*eps*f))@P(a,k*k)
  W=np.array([[np.exp(1j*k*b),np.exp(-1j*k*b)],[1j*k*np.exp(1j*k*b),-1j*k*np.exp(-1j*k*b)]])
  M.append(solve(W,p))
 M=np.asarray(M);A=np.zeros((n+1,n+1),complex);A[:n,0]=M[:,0,0];A[:n,1:]=np.diag(M[:,0,1]);A[-1,1:]=1
 X=solve(A,np.vstack((np.eye(n),np.zeros((1,n)))))
 return M[:,1,0,None]*X[0]+M[:,1,1,None]*X[1:]
zz,ww=leggauss(80);de=fl=sy=he=0.;mn=1e9;count=0
for n in [2,3,5]:
 S=2*np.ones((n,n))/n-np.eye(n)
 for mode in ['equal','one','power','random']:
  f={'equal':np.ones(n),'one':np.eye(n)[0],'power':(np.arange(1,n+1)/n)**2,'random':rng.uniform(-1,1,n)}[mode]
  loads=[(1+.1*j,2.3+.13*j,f[j]) for j in range(n)]
  for k in [.13,.45,1.1,2.2,5.]:
   Q=np.zeros_like(S,dtype=complex)
   for j,(a,b,g) in enumerate(loads):
    r=(a+b)/2+(b-a)/2*zz;U=np.exp(1j*k*r[:,None])*np.eye(n)[j]+np.exp(-1j*k*r[:,None])*S[j]
    Q+=g*(b-a)/2*(U.T@(ww[:,None]*U))
   pred=-1j*(k*k+m*m)/k*Q;e=1e-5
   der=(star(k,loads,e)-star(k,loads,-e))/(2*e);B=star(k,loads,.04)
   H=1j*S.T@pred
   de=max(de,norm(der-pred)/max(1,norm(pred)));fl=max(fl,norm(B.conj().T@B-np.eye(n)));sy=max(sy,norm(B-B.T));he=max(he,norm(H-H.conj().T))
   if mode!='random':mn=min(mn,np.linalg.eigvalsh(H).min())
   count+=1
assert de<2e-7 and fl<1e-11 and sy<1e-11 and he<1e-10 and mn>-1e-10
print('star cases',count,'derivative flux reciprocity Hermitian minPSD',de,fl,sy,he,mn)
a=-.25; b=2.
def regular(k,x,eps,f):
 lam=k*k+m*m;v=np.array([1.,a]);edges=np.linspace(1,b,len(f)+1)
 for l,r,g in [(0,1,0.)]+list(zip(edges[:-1],edges[1:],f))+[(b,x,0.)]:
  q2=k*k+lam*np.expm1(2*eps*g);v=expm((r-l)*np.array([[0.,1.],[-q2,0.]]))@v
 return v
def node(e,f):
 v,d=regular(0,b,e,f);return b-v/d
profiles=[np.ones(4),np.zeros(4),(np.arange(1,5)/4)**2,rng.uniform(-1,1,4)]
for f in profiles:
 edges=np.linspace(1,b,len(f)+1);integ=sum(g*((r+a*r*r+a*a*r**3/3)-(l+a*l*l+a*a*l**3/3)) for l,r,g in zip(edges[:-1],edges[1:],f));pred=-2*m*m*integ/a**2;e=1e-5
 obs=(node(e,f)-node(-e,f))/(2*e);assert abs(pred-obs)<1e-7
 print('node slope',pred,obs,'node at .04',node(.04,f))
for e in [0.,.04]:
 f=profiles[0];x0=node(e,f);p=3.;ks=np.array([.004,.002,.001,.0005]);rows=[]
 for x,y,j in [(p,p,1),(p,x0,3),(x0,x0,5)]+([(4.,4.,1)] if e else []):
  z=[]
  for k in ks:
   vb,db=regular(k,b,e,f);vx=regular(k,x,e,f)[0];vy=regular(k,y,e,f)[0]
   dens=k*vx*vy/(db*db+k*k*vb*vb)
   lo,hi=sorted([x,y]);G=-regular(k,lo,e,f)[0]*np.exp(1j*k*(hi-b))/(1j*k*vb-db)
   assert abs(G.imag-dens)<1e-12
   z.append(dens)
  power=np.log(abs(z[-2]/z[-1]))/np.log(2);assert abs(power-j)<.005
  rows.append((x,y,j,power,z[-1]/ks[-1]**j))
 print('density',e,rows)
print('all assertions passed')
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for PA18.1-2 in the explicit model and P-M18 scoped audit. P1 OPEN. No substantial fundamental discovery, no notification warranted. Manager: distinguish threshold-local readout powers from genuine arithmetic spectral emergence, and do not promote the conditional modular variation to a proved perturbation theorem.

RESUME HERE: independently audit P-M19 constant-curvature deformation or calibration invariant when available; for threshold work, investigate regularity of threshold standing wave under compact loads and joint epsilon/k limit, rather than another scalar exponent sweep. No schedules changed.

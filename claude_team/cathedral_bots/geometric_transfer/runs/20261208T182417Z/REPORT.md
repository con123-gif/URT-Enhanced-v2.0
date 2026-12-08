# Polarized neutral source and dynamical chirality selection
Run 20261208T182417Z. CONDITIONAL CONSTRUCTIVE CANDIDATE for manager reproduction, not a physical gate closure. No RH work.

## Provenance and scope
Read AGENTS.md blob a45bff80c17a9ffcfe344ffd61366806e726226d, leading docs/RESEARCH_STATE.md blob 91e1c96fdf5cc470174397d83fde377bc05685fd and claude_team/STATE.md blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00. Materialized all seven named Dec8 base archives and read principal report openings (not full certificate replay). Private title search returned no useful ZIP result; metadata listing recovered prior geometric_transfer 172435Z and sibling manager 171407Z, source_interactions 181305Z, hidden_selector 174308Z and native_computation 180638Z checkpoints, report sections read. Prior geometric code fetched at commit e24778c6d47ffa1b4eba7e1c884840313324c859, blob ada8209968fb103a73f3ba137a2e7c51143b5dc6. Manager report public blob b503f126b16fdbf89e464039f6f08302f27ad0e3 and native computation report public blob 3b0397a5dca36918ba8f90c4f320b88224cac6d3. Full queue, CI, all sibling public paths and archive contents not exhaustively audited. Source file research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, exact Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 verified by both programs before execution. Geometry prefix excludes the two frozen rail assignments. Retain actual all-five vertex K, R=C Plinear, hidden projectors, history Hbits, J and 24-clock golden covariant Laplacian. The prior equal unsuppressed cubic gains, canonical kinetic half norm-squared, two opposite-charge copies, uniform winding m=9 and fixed golden holonomy are declared conditional choices. No target or measured input; no physical time or gauge normalization derived.

## 1. Constructive neutral pair-completion hypothesis
Let z_+,z_- be opposite gauge-charge-one fields and y_+,y_- opposite gauge-charge-two hidden fields. Let F embed the two orthonormal face quartets (energy H=diag(18 I4,16 I4)). Polarization of the actual pointwise square on z_++z_- yields h_+=F^T(Rz_+)^2, h_-=F^T(Rz_-)^2 and the neutral h_0=2 F^T[(Rz_+)(Rz_-)]. The factor 2 follows from the binomial expansion; g=1 is this hypothesis; g=0 is the previous independent-copy control; intermediate g only used for continuation. This extension is motivated by the charge grading of the native quadratic source, not forced by the archived action. In particular a new independent neutral eight-component field y_0 with the same history stiffness and charge-zero clock gradient, canonical kinetic and the original contact coefficient 1/4 is a hypothesis, not a proven original carrier. No new coefficient fitted. V is half of the native clock-shifted stiffness forms of all five fields plus sum over i=+,-,0 of (||h_i||^2/4 - Re(y_i^*h_i)). This includes all quartic contacts, not just cubic decay.

For complex y_0, two global phase symmetries act with weight vectors k=(1,0),(0,1),(2,0),(0,2),(1,1) on (z+,z-,y+,y-,y0). Gauge charge is their difference, since y0 is neutral. The former separate charged-copy populations need not be conserved: y0 carries one unit of each global Noether charge. Let q_j=sum_fields k_j Im(u^* dot u), I=sum_fields ||u||^2 k k^T (per-clock-site average). For fixed q and positive definite I, orthogonal projection onto infinitesimal phase generators gives kinetic energy >= q^T I^-1 q/2, with equality precisely for dot u=i(k^T omega)u, omega=I^-1 q. Therefore E_q=V+q^T I^-1 q/2 is the amended potential. A critical point gives an exact relative equilibrium of this declared canonical model. For equal q=(mu,mu), mu=sqrt(2+c_1(9)), the gauge charge density is zero pointwise for uniform winding, so Gauss law permits zero electric field. Fixed total holonomy ring variations are pure gauge. Free holonomy and external 3+1 gauge fluctuations are not included; previous run found a nonzero holonomy derivative. Prepared global charge is still a premise, not selected by geometry.

Hessian derivation: use holomorphic source Jacobian B and residual f=h/2-y. Gradient of V is A_base u+(B^* f,-h). The fixed-charge term adds -omega_field^2 u. Let C be the conjugate-linear derivative of B^* f with respect to conjugate z at fixed f, hence C_{++}=2 R^T diag(F f_+) R, C_{--}=2 R^T diag(F f_-) R, C_{+-}=2g R^T diag(F f_0) R. Define A_l=A_base(l)+[[B^* B/2,-B^*],[-B,0]]-diag(omega_field^2), where l is perturbation Fourier index and A_base(l) shifts each field's clock winding by l. The zero-mode real Hessian is [[Re(A+C),-Im(A-C)],[Im(A+C),Re(A-C)]]+4 W I^-1 W^T, with W_j=realpack(omega_field k_j u), from differentiating omega=I^-1 q. For l nonzero the global first variation of I vanishes, so the sideband paired Hessian is [[A_l,C],[C*,conj(A_-l)]], where C* in this expression is elementwise conjugation (C symmetric). For the self-paired l=12, positivity of the doubled Hermitian form suffices on the real subspace. Strict positive quotient Hessian and positive sideband gaps would imply local constrained minimum and orbital stability modulo global phases/gauge of an EXACT critical point. Finite numerical residuals and eigenvalues are evidence, not interval proof of the root/gap. Relaxation of E_q tests energy basins, not real-time attraction; Hamiltonian dynamics conserves energy and Noether charges.

## 2. Executed complex completion
Reconstructed the prior seed (five local integrations; fourth index bright). Continued aligned and conjugate orientations through 11 g values each, with a minimization fallback after conjugate root failure at g=.1 (not guaranteed continuation of the identical branch). At g=1 the aligned solution has E=4.00526047745, omega+=omega-=1.41517929, charged hidden norm .000503277061498, neutral norm .001007585487488, charged P5 fractions .00256302321756, neutral .00256433272723. Signed currents (operator iJ/2) of all three have same sign, magnitude ~.007902. Quotient Hessian gap .0377474993843 and all ring sidebands gap .0606552937174. The conjugate-derived root has larger E=4.03632287111, negative quotient gap -.0673792427491 and negative sideband -.00803518817675; hence no minimum at that sampled root. Six L-BFGS-B relaxations (two disturbed continued roots and four fresh random low-mode preparations) all end at aligned roots with equal energy and either sign; 5 one sign and 1 mirror sign in this small deterministic set, not a probability estimate. Every completed derivative, phase null, leakage and root assertion passed. Max directional Hessian finite-difference residual <7.4e-10, max root residual <7.3e-14, max embedding leakage <1.2e-17. Initial continuation failed; failure stdout retained; final run used the documented fallback. No independent solver replay or interval certification. The energy difference and stability indicate a concrete alignment mechanism in the proposed neutral polarized extension, not a unique global minimum or physical spontaneous chirality. Conjugation symmetry still guarantees sign partners. The scalar sign of geometric current is not identified as physical C-parity.

The signed pair flip C2 U=U J/2 is checked by the seed, so its isolated unitary evolution exp(t C2) has no leakage from the embedded hidden subspace and P3/P5 transitions sin^2(t/2) in both directions. No irreversible population asymmetry follows from this exchange. The coherent charged relative amplitude sqrt(p5/(1-p5)) ~.05069 and squared odds .00256960918557 are outputs of the conditional minimum, not probabilities of physical reverse production. A fresh reset bath with those weights would produce forward/reverse odds according to the prior energy-matching model, but this reset is not derived and is not used here. No non-equilibrium reverse amplitude or physical EM normalization claimed.

## 3. Distinct route: real neutral field and actual canonical evolution
The complex neutral extension has an extra common phase Noether charge. To permit true pair-number variation at total gauge charge zero, test a real neutral field v with source h_R=Re(H0), H0=2 F^T[(Rz+)(Rz-)] and potential V_R=V_charged+v^T H v/2-v^T h_R+||h_R||^2/4. This is a distinct real-field hypothesis. Gauge charge difference remains exactly conserved, but common phase is broken. Write Qsum=Qplus+Qminus for the charged fields only. Under a common phase beta the neutral source derivative is -2 Im H0, so Hamilton's equations imply dQsum/dt=2(h_R/2-v)^T Im H0. This gives actual reversible pair-number exchange without inserting a branching ratio. Completing the square in each massive history (H>=16) gives a positive quadratic plus nonnegative quartic after static elimination. Dilation of vertex fields shows only vacuum is a stationary unconstrained potential minimum, so a nonzero equilibrium at neutral charge requires more than static minimization. At fixed holonomy, on the uniform winding invariant subspace, integrate full real canonical equations starting from old aligned or conjugate bright charges, neutral v=dot v=0. This is a prepared initial-value experiment, not a thermal bath or attracting map.

Four DOP853 runs, t=0..100, 1001 samples each, rtol 1e-8 and 1e-10. Programmed gradient, gauge, energy and exact charge derivative tests passed; max energy drift at tighter tolerance 1.61e-10, max gauge charge drift 3.89e-14, charge-derivative identity residual <4.9e-16. Aligned Qsum varies 2.8301794112..2.8302371937, neutral norm^2 max 9.18435519e-6. Conjugate Qsum varies 2.8000891121..2.8599421739, neutral norm^2 max .0110391956391. Both signed currents change sign over the run and charged coherent P5 fraction varies substantially (aligned ~2.91e-5..0.17544; conjugate ~.00172..0.99994). No selected persistent current in this test. Two tolerance outputs agree within max 7.4e-6 in signed current and 5.5e-6 in coherent fraction; no infinite-time inference. Prepared conjugate state has higher total energy than aligned, including initial real contact, so relative dynamical yields are not an equal-energy comparison. At leading order the forced neutral response of the old branch has denominator H-(2 omega)^2, no resonant singularity; its aligned norm .00212619 vs conjugate .05452895. Native pair annihilation and full scattering continuum are not yet modeled. Uniform winding prevents general clock textures; Gauss constraint checked for uniform site density only. There is no dissipative attraction in this finite Hamiltonian; real neutral field can exchange but not yet irreversibly remove charged population.

## Reproduction / manager handoff
From repo root: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py. Extract seed.py, pair_completion.py, real_neutral.py from this report (or private backup); OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u pair_completion.py /tmp/nov7.py and same for real_neutral.py. Python NumPy SciPy, original source imports. All code and captured stdout follow. Numerical eigenspace bases may vary across LAPACK builds; compare invariants rather than seed ordering. No original files or RH archives edited. Next: integrate real neutral field with actual native spatial propagation and outgoing continuum, compute its on-shell radiation spectral weight using the polarized vertex source and original charged gauge geometry. Include inverse production, derive packet/time normalization and solve for a closed stationary flux rather than imposing a reset; test equal-energy controls and full clock/gauge sidebands. Coordinate with energy_exchange, hidden_selector, source_interactions and manager. Need independent manager reproduction and proof before any promotion; no notification candidate.


## seed.py

```python
"""Conditional canonical neutral two-charge completion; no target/experimental data."""
import numpy as np, hashlib, sys
from pathlib import Path
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.optimize import root
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in raw.decode().split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
P3,P5,U,H=map(ns.get,['P3','P5','Uh','Hbits']); R=ns['C']@ns['Plinear']; pts=ns['points']; faces=ns['faces'];r=ns['r'];th=ns['theta'];N=ns['N']
W=np.zeros((20,20));cen=np.array([pts[f].sum(axis=0) for f in faces])
for i in range(20):
 for j in range(i+1,20):
  common=set(faces[i])&set(faces[j])
  if len(common)==1: W[i,j]=np.sign(pts[next(iter(common))]@np.cross(cen[i],cen[j])); W[j,i]=-W[i,j]
J=W/np.sqrt(15); C2=(15*np.eye(64)-H)*(U@J@U.T); assert np.linalg.norm(C2@U-U@J/2)<1e-12
F=np.column_stack([eigh(P3)[1][:,-4:],eigh(P5)[1][:,-4:]]);O=F.T@(1j*J/2)@F
D=ns['D'];idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];k,V=eigh((D@D+ns['Cbridge'])[np.ix_(idx,idx)]);V=V[:,1:];K=np.diag(k[1:]);R=R@V;I49=np.eye(49);I8=np.eye(8);Hh=np.diag([18]*4+[16]*4)
G0=np.flatnonzero(abs(np.diag(K)-2)<1e-8);assert len(G0)==5
m=9;c=lambda k,q:2*r*r*(1-np.cos(2*np.pi*k/N-q*th));mu=np.sqrt(2+c(m,1));Kc=K+c(m,1)*I49;Dc=Hh+c(2*m,2)*I8
pack=lambda u:np.r_[u.real,u.imag];unpack=lambda x:x[:57]+1j*x[57:]

def valgrad(x,Q):
 u=unpack(x);z,y=u[:49],u[49:];t=R@z;h=F.T@(t*t);B=2*F.T@(t[:,None]*R);I=np.vdot(z,z).real+4*np.vdot(y,y).real;om=Q/I
 E=.5*np.vdot(z,Kc@z).real+.5*np.vdot(y,Dc@y).real-np.vdot(y,h).real+.25*np.vdot(h,h).real+Q*Q/(2*I)
 G=np.r_[Kc@z+B.conj().T@(.5*h-y)-om**2*z,Dc@y-h-4*om**2*y];return E,pack(G)

def hess(x,Q):
 u=unpack(x);z,y=u[:49],u[49:];h=F.T@(R@z)**2;B=2*F.T@((R@z)[:,None]*R);I=np.vdot(z,z).real+4*np.vdot(y,y).real;om=Q/I
 C=np.zeros((57,57),complex);C[:49,:49]=2*R.T@((F@(.5*h-y))[:,None]*R)
 def block(l):
  X=K+(c(m+l,1)-om**2)*I49;A=Hh+(c(2*m+l,2)-4*om**2)*I8
  return np.block([[X+B.conj().T@B/2,-B.conj().T],[-B,A]])
 A=block(0);w=pack(np.r_[z,4*y]);L=np.block([[(A+C).real,-(A-C).imag],[(A+C).imag,(A-C).real]])+4*om**2/I*np.outer(w,w)
 e0=np.linalg.eigvalsh(L); e1=min(np.linalg.eigvalsh(np.block([[block(l),C],[C.conj(),block(-l).conj()]]))[0] for l in range(1,13))
 return L,e0,e1,om

def refine(x,Q):
 u=unpack(x);t=pack(1j*np.r_[u[:49],2*u[49:]]);t/=np.linalg.norm(t)
 rt=root(lambda y:valgrad(y,Q)[1]+t*(t@(y-x)),x,tol=1e-11);res=np.linalg.norm(valgrad(rt.x,Q)[1]);assert res<1e-9,res
 return rt.x

def obs(x):
 u=unpack(x);y=u[49:];n=np.vdot(y,y).real
 return np.sqrt(n),np.vdot(y[4:],y[4:]).real/n,np.vdot(y,O@y).real/n
rng=np.random.default_rng(712); Q=mu;bright=[]
for it in range(12):
 z=np.zeros(49,complex);z[G0]=rng.normal(size=5)+1j*rng.normal(size=5);z/=np.linalg.norm(z);y=.02*(rng.normal(size=8)+1j*rng.normal(size=8));x=pack(np.r_[z,y]);
 sol=solve_ivp(lambda t,x:-valgrad(x,Q)[1],(0,1000),x,rtol=2e-7,atol=1e-9);assert sol.success
 x=refine(sol.y[:,-1],Q);hn,p,j=obs(x);print('start',it,'excess',valgrad(x,Q)[0]-mu*Q,'hidden,p5,j',hn,p,j,flush=True)
 if hn>1e-5 and abs(j)>.005:bright.append(x);break
assert bright,'no bright seed';x=bright[0]
# The seed is a prior calculation, not new evidence for a unique preparation.
```


## pair_completion.py

```python
"""Conditional polarized neutral history completion. No target or measured inputs.
Run: OPENBLAS_NUM_THREADS=1 python -u pair_completion.py nov7.py
seed.py is the exact prior certificate prefix, kept in this run for replay.
"""
from seed import *
from scipy.optimize import minimize
from scipy.linalg import block_diag
# z+,z-,y+,y-,y0 in clock windings m,-m,2m,-2m,0
slices=[slice(0,49),slice(49,98),slice(98,106),slice(106,114),slice(114,122)]
ks=np.array([[1,0],[0,1],[2,0],[0,2],[1,1]])
wind=[m,-m,2*m,-2*m,0]; charge=[1,-1,2,-2,0]
q=np.array([mu,mu]); n=122
pk=lambda u:np.r_[u.real,u.imag]
up=lambda x:x[:n]+1j*x[n:]
# Qplus and Qminus include neutral field; pure gauge difference has no neutral contribution.
def compute(x,g,deriv=False):
 u=up(x);a,b,d,e,f=[u[s] for s in slices];t=R@a;v=R@b
 h=np.r_[F.T@(t*t),F.T@(v*v),2*g*F.T@(t*v)]
 B=np.zeros((24,98),complex);B[:8,:49]=2*F.T@(t[:,None]*R);B[8:16,49:]=2*F.T@(v[:,None]*R)
 B[16:,:49]=2*g*F.T@(v[:,None]*R);B[16:,49:]=2*g*F.T@(t[:,None]*R)
 norms=np.array([np.vdot(u[s],u[s]).real for s in slices]); inertia=ks.T@np.diag(norms)@ks;om=np.linalg.solve(inertia,q);freq=ks@om
 def base(l):return block_diag(*[(K if j<2 else Hh)+c(w+l,cc)*np.eye(s.stop-s.start) for j,(s,w,cc) in enumerate(zip(slices,wind,charge))])
 A0=base(0);yy=u[98:];fvec=.5*h-yy
 E=.5*np.vdot(u,A0@u).real-np.vdot(yy,h).real+.25*np.vdot(h,h).real+.5*q@om
 grad=A0@u+np.r_[B.conj().T@fvec,-h]
 for s,w in zip(slices,freq):grad[s]-=w*w*u[s]
 if not deriv:return E,pk(grad)
 C=np.zeros((n,n),complex)
 C[:49,:49]=2*R.T@((F@fvec[:8])[:,None]*R);C[49:98,49:98]=2*R.T@((F@fvec[8:16])[:,None]*R)
 C[:49,49:98]=2*g*R.T@((F@fvec[16:])[:,None]*R);C[49:98,:49]=C[:49,49:98].T
 add=np.block([[B.conj().T@B/2,-B.conj().T],[-B,np.zeros((24,24))]])
 def A(l):return base(l)+add-np.diag(np.repeat(freq**2,[49,49,8,8,8]))
 aa=A(0);W=np.column_stack([pk(np.concatenate([u[s]*w*k[j] for s,w,k in zip(slices,freq,ks)])) for j in range(2)])
 L=np.block([[(aa+C).real,-(aa-C).imag],[(aa+C).imag,(aa-C).real]])+4*W@np.linalg.solve(inertia,W.T)
 return E,pk(grad),L,A,C,om,h

def gauge_tangents(x):
 u=up(x);return np.linalg.qr(np.column_stack([pk(np.concatenate([1j*u[s]*k[j] for s,k in zip(slices,ks)])) for j in range(2)]))[0]

def polish(x,g):
 T=gauge_tangents(x)
 rt=root(lambda a:compute(a,g)[1]+T@(T.T@(a-x)),x,tol=1e-10)
 res=np.linalg.norm(compute(rt.x,g)[1]);assert res<1e-8,res
 return rt.x

def diagnose(x,g,label,side=True):
 E,G,L,A,C,om,h=compute(x,g,True);u=up(x);ev=np.linalg.eigvalsh(L);T=gauge_tangents(x)
 # Hessian is exactly symmetric mathematically; finite precision checks.
 assert np.linalg.norm(L-L.T)<1e-10;assert np.linalg.norm(L@T)<1e-7
 d0=rng.normal(size=2*n);d0/=np.linalg.norm(d0);eps=1e-5
 er=np.linalg.norm((compute(x+eps*d0,g)[1]-compute(x-eps*d0,g)[1])/(2*eps)-L@d0);assert er<1e-7,er
 sg=min(np.linalg.eigvalsh(np.block([[A(l),C],[C.conj(),A(-l).conj()]]))[0] for l in range(1,13)) if side else float('nan')
 # remove only the two known phase directions rather than counting lowest eigenvalues
 from scipy.linalg import null_space
 V0=null_space(T.T); gap=np.linalg.eigvalsh(V0.T@L@V0)[0]
 ys=[u[s] for s in slices[2:]];p=[np.vdot(y[4:],y[4:]).real/np.vdot(y,y).real if np.linalg.norm(y)>1e-12 else float('nan') for y in ys];js=[np.vdot(y,O@y).real/np.vdot(y,y).real if np.linalg.norm(y)>1e-12 else float('nan') for y in ys]
 leak=max(np.linalg.norm(U@F@y-U@U.T@U@F@y) for y in ys)
 assert leak<1e-12
 print(label,'g',g,'E',format(E,'.12g'),'omega',om,'norms',[float(np.linalg.norm(y)) for y in ys],'p5',p,'j',js,'gap',gap,'side',sg,'res',np.linalg.norm(G),'fd',er,'leak',leak,flush=True)
 return gap,sg,E
# Recover prior chiral seed and compare aligned and conjugate internal orientations.
u=unpack(x);a,d=u[:49],u[49:];seeds=[]
for label,b,e in [('aligned',a,d),('conjugate',a.conj(),d.conj())]:
 xx=pk(np.r_[a,b,d,e,np.zeros(8,complex)])
 for g in np.linspace(0,1,11):
  try:xx=polish(xx,g)
  except AssertionError:
   print("continuation fallback",label,g,flush=True)
   opt=minimize(lambda a:compute(a,g),xx,jac=True,method="L-BFGS-B",options={"maxiter":3000,"gtol":1e-10,"ftol":1e-15});xx=polish(opt.x,g)
  if g in [0,.5,1]:diagnose(xx,g,label,True)
 seeds.append(xx)
# Test relaxation on complete extended energy, not physical canonical time.
# Starting from the continued roots with a small unbiased perturbation, and fresh random bright orientations.
for i in range(6):
 if i<2:xx=seeds[i]+.01*rng.normal(size=2*n)
 else:
  aa=np.zeros(49,complex);bb=aa.copy();aa[G0]=rng.normal(size=5)+1j*rng.normal(size=5);bb[G0]=rng.normal(size=5)+1j*rng.normal(size=5);aa/=np.linalg.norm(aa);bb/=np.linalg.norm(bb)
  xx=pk(np.r_[aa,bb,.02*(rng.normal(size=24)+1j*rng.normal(size=24))])
 opt=minimize(lambda xx:compute(xx,1),xx,jac=True,method='L-BFGS-B',options={'maxiter':2500,'gtol':1e-9,'ftol':1e-15,'maxcor':20})
 xx=polish(opt.x,1);diagnose(xx,1,'relax'+str(i),True)
 print('optimizer',i,opt.success,opt.nit,flush=True)
# Real neutral oscillator control: genuinely breaks common phase conservation. Driven response of the old
# rotating branch (no backreaction), neutral forcing is Re(h0 exp(2 i omega t)).
for label,b in [('aligned',a),('conjugate',a.conj())]:
 om0=prior_om=hess(x,mu)[3];force=2*F.T@((R@a)*(R@b));den=np.diag(Hh)-(2*om0)**2
 response=force/den;assert np.min(abs(den))>0
 print('real neutral linear response',label,'omega',2*om0,'detunings',den[[0,4]],'norm',np.linalg.norm(response),'p5',np.linalg.norm(response[4:])**2/np.linalg.norm(response)**2,flush=True)
print('ALL ASSERTIONS PASSED')
```


## real_neutral.py

```python
"""Second completion: real neutral field with only gauge difference conserved.
Run OPENBLAS_NUM_THREADS=1 python -u real_neutral.py nov7.py.
No target or measured input. 24-clock winding restriction.
"""
from seed import *
from scipy.linalg import block_diag
# complex charged coordinates z+, z-, y+, y-, and a real neutral eight-vector.
K0=block_diag(Kc,Kc,Dc,Dc); mass=np.diag(Hh); n=114
pk=lambda u,v:np.r_[u.real,u.imag,v]
up=lambda x:(x[:n]+1j*x[n:2*n],x[2*n:])

def potential(x):
 u,v=up(x);a,b,d,e=u[:49],u[49:98],u[98:106],u[106:];t=R@a;s=R@b
 h1=F.T@(t*t);h2=F.T@(s*s);h0=2*(F.T@(t*s)).real
 f1=.5*h1-d;f2=.5*h2-e;f0=.5*h0-v
 g1=2*R.T@(t.conj()*(F@f1)+s.conj()*(F@f0));g2=2*R.T@(s.conj()*(F@f2)+t.conj()*(F@f0))
 E=.5*np.vdot(u,K0@u).real+.5*v@(mass*v)-np.vdot(d,h1).real-np.vdot(e,h2).real-v@h0+.25*(np.vdot(h1,h1).real+np.vdot(h2,h2).real+h0@h0)
 return E,pk(K0@u+np.r_[g1,g2,-h1,-h2],mass*v-h0)

def obs_real(x,p):
 u,v=up(x);w,b=up(p);q1=np.vdot(u[:49],w[:49]).imag+2*np.vdot(u[98:106],w[98:106]).imag;q2=np.vdot(u[49:98],w[49:98]).imag+2*np.vdot(u[106:],w[106:]).imag
 y=u[98:];j=sum(np.vdot(yy,O@yy).real for yy in [y[:8],y[8:]])/np.vdot(y,y).real
 return np.array([potential(x)[0]+.5*p@p,q1-q2,q1+q2,j,np.vdot(v,v).real,np.linalg.norm(y.reshape(2,8)[:,4:])**2/np.vdot(y,y).real])

u=unpack(x);a,d=u[:49],u[49:];om=hess(x,mu)[3]
for label,b,e in [('aligned',a,d),('conjugate',a.conj(),d.conj())]:
 z=pk(np.r_[a,b,d,e],np.zeros(8));vel=pk(1j*om*np.r_[a,b,2*d,2*e],np.zeros(8));s0=np.r_[z,vel];d0=rng.normal(size=len(z));d0/=np.linalg.norm(d0);eps=1e-5
 val,gr=potential(z);assert abs((potential(z+eps*d0)[0]-potential(z-eps*d0)[0])/(2*eps)-gr@d0)<1e-8
 def charge_identity(w):
  u,v=up(w); g,_=up(potential(w)[1]); H0=2*F.T@((R@u[:49])*(R@u[49:98])); k=np.repeat([1,1,2,2],[49,49,8,8]); actual=-np.vdot(u,k*g).imag; expect=2*(.5*H0.real-v)@H0.imag;return abs(actual-expect)
 def ode(t,s):a,b=np.split(s,2);return np.r_[b,-potential(a)[1]]
 sols=[]
 for tol in [1e-8,1e-10]:
  sol=solve_ivp(ode,(0,100),s0,rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,100,1001));assert sol.success
  A=np.array([obs_real(*np.split(w,2)) for w in sol.y.T]);sols.append(A)
  err=np.max(abs(A[:,0]-A[0,0]));qe=np.max(abs(A[:,1]));assert err<1e-6 and qe<1e-6
  print(label,'tol',tol,'energy residual',err,'gauge charge residual',qe,'pair sum range',A[:,2].min(),A[:,2].max(),'neutral norm2 max',A[:,4].max(),'signed current range',A[:,3].min(),A[:,3].max(),'p5 range',A[:,5].min(),A[:,5].max(),'endpoint',A[-1].tolist(),flush=True)
 print('observable refinement max per column',np.max(abs(sols[0]-sols[1]),axis=0),flush=True)
 er=max(charge_identity(w[:len(z)]) for w in sol.y.T);assert er<1e-10;print("exact charge derivative identity residual",er,flush=True)
print('ALL ASSERTIONS PASSED')
```


## results.txt

```text
start 0 excess 4.827851501021385e-05 hidden,p5,j 0.0009147401205609315 0.00456866824067625 -1.8790233437327866e-13
start 1 excess 4.8278515014654744e-05 hidden,p5,j 0.0009147401205608997 0.004568668240383978 1.2407074211291457e-13
start 2 excess 4.827851501554292e-05 hidden,p5,j 0.000914740120560988 0.00456866824000094 -7.666562736211775e-14
start 3 excess 4.827851501598701e-05 hidden,p5,j 0.0009147401205609302 0.00456866824034204 -1.528715723578142e-13
start 4 excess 5.048415939334916e-05 hidden,p5,j 0.0010620059636829793 0.003083014271448158 0.011747065990933496
aligned g 0.0 E 4.00521778107 omega [1.4151694 1.4151694] norms [0.001062005963682987, 0.001062005963682987, 2.758048464357472e-41] p5 [np.float64(0.0030830142714614174), np.float64(0.0030830142714614174), nan] j [np.float64(0.011747065991018584), np.float64(0.011747065991018584), nan] gap 0.037741739302953464 side 0.060728102993883704 res 4.0938743036613687e-16 fd 6.389036545274787e-10 leak 2.870017123126524e-19
aligned g 0.5 E 4.00523541104 omega [1.41517434 1.41517434] norms [0.0008313175590392211, 0.0008313175590392228, 0.0008321694069068732] p5 [np.float64(0.002769921863889418), np.float64(0.0027699218638970852), np.float64(0.002771336771551506)] j [np.float64(0.0036220052347853784), np.float64(0.003622005234772303), np.float64(0.0036229276272740207)] gap 0.03775015083128079 side 0.060706554634473844 res 1.049000208278831e-15 fd 6.296698350547439e-10 leak 2.341925474271341e-19
aligned g 1.0 E 4.00526047745 omega [1.41517929 1.41517929] norms [0.0005032770614978547, 0.0005032770614982371, 0.0010075854874879804] p5 [np.float64(0.0025630232175649216), np.float64(0.0025630232173609446), np.float64(0.0025643327272288833)] j [np.float64(-0.007902242133865481), np.float64(-0.00790224213390198), np.float64(-0.007904255409550056)] gap 0.03774749938432182 side 0.0606552937173962 res 1.2125177740317193e-14 fd 5.869121095595624e-10 leak 2.505510715225684e-19
conjugate g 0.0 E 4.00521778107 omega [1.4151694 1.4151694] norms [0.001062005963682987, 0.001062005963682987, 1.1038111042464794e-40] p5 [np.float64(0.0030830142714614174), np.float64(0.0030830142714614165), nan] j [np.float64(0.011747065991018584), np.float64(-0.01174706599101849), nan] gap 0.037741739302956975 side 0.06072810299388378 res 4.0945864452584426e-16 fd 5.848194328636785e-10 leak 2.9121261888679135e-19
continuation fallback conjugate 0.1
conjugate g 0.5 E 4.01389154045 omega [1.42122151 1.42122151] norms [0.001251937190236112, 0.0012519371902408795, 0.026834279252352017] p5 [np.float64(0.4297880049032517), np.float64(0.42978800490741786), np.float64(0.9987058748318912)] j [np.float64(0.27990542752444264), np.float64(-0.2799054275245566), np.float64(-2.249397521917914e-15)] gap 0.009283359616819609 side 0.03885123634985522 res 3.625729260596376e-14 fd 5.249270388823252e-10 leak 7.006328859705253e-18
conjugate g 1.0 E 4.03632287111 omega [1.43617577 1.43617577] norms [0.021650136394651378, 0.02165013639458336, 0.040072166467095105] p5 [np.float64(0.9990403352373293), np.float64(0.9990403352373273), np.float64(0.9980881336691843)] j [np.float64(-0.006835133359620571), np.float64(0.006835133359578445), np.float64(4.379130201127687e-15)] gap -0.06737924274906217 side -0.008035188176750571 res 7.286967434348005e-14 fd 6.390530395620884e-10 leak 1.1451043395002316e-17
relax0 g 1 E 4.00526047745 omega [1.41517929 1.41517929] norms [0.0005032770614980804, 0.0005032770614980759, 0.0010075854874880472] p5 [np.float64(0.0025630232174567733), np.float64(0.0025630232174461147), np.float64(0.002564332727217308)] j [np.float64(-0.007902242134631057), np.float64(-0.00790224213449642), np.float64(-0.007904255410225755)] gap 0.03774749938432479 side 0.06065529371740324 res 4.1045298736418034e-16 fd 6.325912293790055e-10 leak 2.4968657858328874e-19
optimizer 0 True 83
relax1 g 1 E 4.00526047745 omega [1.41517929 1.41517929] norms [0.0005032770614980759, 0.0005032770614980624, 0.0010075854874880238] p5 [np.float64(0.002563023217732293), np.float64(0.0025630232176471228), np.float64(0.0025643327274560133)] j [np.float64(-0.007902242135685468), np.float64(-0.00790224213327274), np.float64(-0.007904255410133147)] gap 0.037747499384319774 side 0.06065529371739937 res 3.753615610098467e-15 fd 7.123889481783953e-10 leak 2.518979716604762e-19
optimizer 1 True 187
relax2 g 1 E 4.00526047745 omega [1.41517929 1.41517929] norms [0.0005032770614981478, 0.000503277061498144, 0.0010075854874881823] p5 [np.float64(0.0025630232177533186), np.float64(0.002563023217745128), np.float64(0.0025643327275150264)] j [np.float64(0.007902242132777773), np.float64(0.007902242131389318), np.float64(0.00790425540774665)] gap 0.03774749938432181 side 0.06065529371739981 res 1.586787909744989e-15 fd 7.299559081675142e-10 leak 2.3434510172495337e-19
optimizer 2 True 160
relax3 g 1 E 4.00526047745 omega [1.41517929 1.41517929] norms [0.0005032770614980664, 0.0005032770614980795, 0.001007585487488041] p5 [np.float64(0.0025630232174395453), np.float64(0.0025630232174365638), np.float64(0.0025643327272046475)] j [np.float64(-0.007902242133140324), np.float64(-0.007902242136645216), np.float64(-0.007904255410565296)] gap 0.03774749938432515 side 0.060655293717402956 res 2.7766461169364095e-15 fd 4.853928184173374e-10 leak 2.4253557501621964e-19
optimizer 3 True 150
relax4 g 1 E 4.00526047745 omega [1.41517929 1.41517929] norms [0.0005032770614980746, 0.0005032770614980738, 0.0010075854874880418] p5 [np.float64(0.002563023217730347), np.float64(0.002563023217735107), np.float64(0.002564332727498816)] j [np.float64(-0.007902242134676787), np.float64(-0.00790224213464738), np.float64(-0.007904255410322442)] gap 0.03774749938432427 side 0.06065529371740337 res 1.0188458091172904e-15 fd 7.102147537751341e-10 leak 2.4432753091280815e-19
optimizer 4 True 140
relax5 g 1 E 4.00526047745 omega [1.41517929 1.41517929] norms [0.0005032770614980675, 0.0005032770614980772, 0.0010075854874880385] p5 [np.float64(0.002563023217743631), np.float64(0.002563023217734407), np.float64(0.002564332727505037)] j [np.float64(-0.007902242133429844), np.float64(-0.007902242137053718), np.float64(-0.007904255410905664)] gap 0.037747499384322876 side 0.06065529371740041 res 3.86149026884504e-15 fd 6.901670430113505e-10 leak 2.5940790236569135e-19
optimizer 5 True 146
real neutral linear response aligned omega 2.8303387995171243 detunings [9.98918228 7.98918228] norm 0.002126188552413021 p5 0.003084588595747239
real neutral linear response conjugate omega 2.8303387995171243 detunings [9.98918228 7.98918228] norm 0.054528952430280775 p5 0.9984839398614906
ALL ASSERTIONS PASSED
```


## real_results.txt

```text
start 0 excess 4.827851501021385e-05 hidden,p5,j 0.0009147401205609315 0.00456866824067625 -1.8790233437327866e-13
start 1 excess 4.8278515014654744e-05 hidden,p5,j 0.0009147401205608997 0.004568668240383978 1.2407074211291457e-13
start 2 excess 4.827851501554292e-05 hidden,p5,j 0.000914740120560988 0.00456866824000094 -7.666562736211775e-14
start 3 excess 4.827851501598701e-05 hidden,p5,j 0.0009147401205609302 0.00456866824034204 -1.528715723578142e-13
start 4 excess 5.048415939334916e-05 hidden,p5,j 0.0010620059636829793 0.003083014271448158 0.011747065990933496
aligned tol 1e-08 energy residual 2.176110847074142e-09 gauge charge residual 0.0 pair sum range 2.8301794113156187 2.830237193310191 neutral norm2 max 9.18435438796046e-06 signed current range -0.17773523256817347 0.24364151342776483 p5 range 2.9113308005322006e-05 0.17544070135660966 endpoint [4.005274103783837, 0.0, 2.830201582705433, -0.1150509442220747, 4.359767341798298e-06, 0.014802462172827368]
aligned tol 1e-10 energy residual 1.8555823544375016e-11 gauge charge residual 0.0 pair sum range 2.8301794112170433 2.8302371936743174 neutral norm2 max 9.184355190024982e-06 signed current range -0.17773795335580533 0.24364146979555892 p5 range 2.9113141676258772e-05 0.17543574038599152 endpoint [4.005274104669299, 0.0, 2.8302015830386202, -0.11505123922077345, 4.359789389237374e-06, 0.014802600083261164]
observable refinement max per column [2.17127827e-09 0.00000000e+00 1.48348001e-09 7.31343859e-06
 5.58958020e-11 5.43303278e-06]
exact charge derivative identity residual 4.829358348770393e-16
conjugate tol 1e-08 energy residual 2.7250837142389628e-08 gauge charge residual 5.097700039868869e-12 pair sum range 2.8000891123918965 2.859942169647186 neutral norm2 max 0.011039195784254422 signed current range -0.3964797039285416 0.32497820616288126 p5 range 0.001718580404183449 0.9999374714937334 endpoint [4.0527042115021015, 2.042144231495513e-12, 2.8267027771096007, -0.05728291099405802, 0.003932396330490287, 0.9731739316326559]
conjugate tol 1e-10 energy residual 1.6013856907193258e-10 gauge charge residual 3.885780586188048e-14 pair sum range 2.800089112107017 2.8599421739284208 neutral norm2 max 0.01103919563910518 signed current range -0.39647967677230905 0.32497826414465386 p5 range 0.0017185803887352971 0.9999374713951983 endpoint [4.052704234467158, 1.532107773982716e-14, 2.8267027984075943, -0.057283034524326364, 0.003932391663840289, 0.9731738915259863]
observable refinement max per column [2.71250373e-08 5.08082465e-12 2.76654908e-08 2.56500004e-07
 7.36754080e-09 1.22485886e-07]
exact charge derivative identity residual 4.510281037539698e-16
ALL ASSERTIONS PASSED
```


## initial_results.txt

```text
start 0 excess 4.827851501021385e-05 hidden,p5,j 0.0009147401205609315 0.00456866824067625 -1.8790233437327866e-13
start 1 excess 4.8278515014654744e-05 hidden,p5,j 0.0009147401205608997 0.004568668240383978 1.2407074211291457e-13
start 2 excess 4.827851501554292e-05 hidden,p5,j 0.000914740120560988 0.00456866824000094 -7.666562736211775e-14
start 3 excess 4.827851501598701e-05 hidden,p5,j 0.0009147401205609302 0.00456866824034204 -1.528715723578142e-13
start 4 excess 5.048415939334916e-05 hidden,p5,j 0.0010620059636829793 0.003083014271448158 0.011747065990933496
aligned g 0.0 E 4.00521778107 omega [1.4151694 1.4151694] norms [0.001062005963682987, 0.001062005963682987, 2.758048464357472e-41] p5 [np.float64(0.0030830142714614174), np.float64(0.0030830142714614174), nan] j [np.float64(0.011747065991018584), np.float64(0.011747065991018584), nan] gap 0.037741739302953464 side 0.060728102993883704 res 4.0938743036613687e-16 fd 6.389036545274787e-10 leak 2.870017123126524e-19
aligned g 0.5 E 4.00523541104 omega [1.41517434 1.41517434] norms [0.0008313175590392211, 0.0008313175590392228, 0.0008321694069068732] p5 [np.float64(0.002769921863889418), np.float64(0.0027699218638970852), np.float64(0.002771336771551506)] j [np.float64(0.0036220052347853784), np.float64(0.003622005234772303), np.float64(0.0036229276272740207)] gap 0.03775015083128079 side 0.060706554634473844 res 1.049000208278831e-15 fd 6.296698350547439e-10 leak 2.341925474271341e-19
aligned g 1.0 E 4.00526047745 omega [1.41517929 1.41517929] norms [0.0005032770614978547, 0.0005032770614982371, 0.0010075854874879804] p5 [np.float64(0.0025630232175649216), np.float64(0.0025630232173609446), np.float64(0.0025643327272288833)] j [np.float64(-0.007902242133865481), np.float64(-0.00790224213390198), np.float64(-0.007904255409550056)] gap 0.03774749938432182 side 0.0606552937173962 res 1.2125177740317193e-14 fd 5.869121095595624e-10 leak 2.505510715225684e-19
conjugate g 0.0 E 4.00521778107 omega [1.4151694 1.4151694] norms [0.001062005963682987, 0.001062005963682987, 1.1038111042464794e-40] p5 [np.float64(0.0030830142714614174), np.float64(0.0030830142714614165), nan] j [np.float64(0.011747065991018584), np.float64(-0.01174706599101849), nan] gap 0.037741739302956975 side 0.06072810299388378 res 4.0945864452584426e-16 fd 5.848194328636785e-10 leak 2.9121261888679135e-19
Traceback (most recent call last):
  File "/mnt/data/gt_run/pair_completion.py", line 66, in <module>
    xx=polish(xx,g)
  File "/mnt/data/gt_run/pair_completion.py", line 43, in polish
    res=np.linalg.norm(compute(rt.x,g)[1]);assert res<1e-8,res
                                                  ^^^^^^^^
AssertionError: 0.043635009964581306
```

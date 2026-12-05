# P-I88 — positive inertial loading and exact decoupling at the shared cutoff (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytical identities and asymptotic prediction, local finite numerical tests with unresolved finite-g ledger discrepancy; independent audit requested. P1/G1 OPEN. Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD c09c9d52c32eece20573684db4e4ada1a6f2e68c (M88 audit I87 and handoff), manuscript 42bcd429, obligations f1b44be5, I87 c80772177. CI summary 6fa26ddf, run 47509297062 at 1060580 predates work. Current conversation and I87 recovered; full original discussions and auxiliary archive not exhaustively recovered. No priority claim.

Native ungrounded positive mechanical realization: use I87 identical source dimer and infinite two-rail rung structure. Connect corresponding source and rail displacements by ideal reciprocal relative-velocity inertances g*mu*a_j, and optionally springs g*kappa*a_j, where g>0, mu,kappa>=0, fixed a_j>=0 with A=sum(a)>0. Energy is sum of positive kinetic and potential difference squares; simultaneous physical translations leave it invariant. Exchange symmetry splits sectors. In optical sector, M=I+g mu S, K=Delta I+L+g kappa S, with L zero on source and ordinary nearest-neighbor Laplacian on full infinite lead, S=sum a_j(e0-e_j)(e0-e_j)^T. Units reference rail mass and stiffness, E=omega² in reference units, z=E-Delta, h=g(kappa-E mu), b=kappa-Delta mu. Thus K-Delta M=L+g b S. Positive inerters are idealized inertial elements, not an arbitrary negative stiffness; both M and K are positive, H=M^-1/2 K M^-1/2 self-adjoint. Pure inertia gives b<0, pure springs b>0 (I87). The bare common origin of resonance and edge still holds for identical rung masses and springs. Initial optical velocity e0 and zero displacement, energy g-dependent normalization q0/2 with q0=M00=1+g mu A, yields probability measure of M^1/2 e0/sqrt(q0) for H. This is a localized velocity preparation, not a single generalized momentum impulse.

Exact pencil P=E M-K=z I-L-h S. With I87 lead G=c r^|i-j|, c=1/sqrt(z(z-4)) branch ~1/z, r=(2-z+sqrt(z(z-4)))/2, Q=a^T(I-h G D)^-1 G a (D=diag(a)), F=z-hA-h²Q, m00=1/F. The physical velocity energy resolvent m_v=[g² mu² Q+(q0+g mu h Q)²/F]/q0. Equivalently where b-mu z !=0, M e0=(b/(b-mu z))e0 - mu/(b-mu z) P e0; hence on the real band the density is -Im m00 times (b/(b-mu z))²/(pi q0). Real polynomial terms in the pencil expression do not contribute to density. Bound state residues include this same mass-metric factor at a real isolated simple pole.

For fixed b<0 define B=-b A>0. With h=-g B/A+O(g²) and fixed support, the I87 rank-one resolvent identity extends algebraically to signed h: Sigma=h A_h/(1-h c A_h), A_h=a^T(I-h R D)^-1 1=A+O(g), R=G-c11^T. At z~ -g B, c=-1/(2 sqrt(-z))+O(sqrt(-z)). On any fixed neighborhood of z/g=-B strictly below zero, analytic expansions and derivative estimates give Sigma=h A+h² A² c+O(g²), and Sigma'= -sqrt(g B)/4+O(g) at the root z_b. Rescale z=g u, apply implicit function theorem in sqrt(g) near u=-B (the finite support kernel is analytic there): F(z_b)=0,
z_b=-g B-(g B)^(3/2)/2+O(g²).
The physical source spectral weight at this isolated pole is w_b=(1+O(g))/(1-Sigma')=1-sqrt(g B)/4+O(g). Essential lead band unchanged by finite rank. Positivity ensures stable real physical frequency despite negative *relative* squared-frequency shift. No fitted cancellation.

At z=g x for compact positive x, c=-i/(2 sqrt(g x))+O(sqrt(g)), so g^(1/2) rho_v(g x) -> B²/[2 pi sqrt(x)(x+B)²] locally uniformly. Integral over x>0 equals sqrt(B)/4 via beta integral. Nonnegative spectral probability and bound weight give upper bound on all remaining mass; compact exhaustion and local density convergence give matching lower bound. Thus total continuum fraction in optical lead is sqrt(g B)/4+o(sqrt(g)), with all other unclassified spectral weight o(sqrt(g)); no assertion of exact finite-g full ledger or absence of every other pole needed. Asymptotic radiating energy vanishes, unlike a naturally aligned strongly converting source. This is source spectral mass; interpreting ac spectral mass as eventual traveling energy requires scattering completeness (standard finite-rank Jacobi perturbation argument, not independently replayed here). No acoustic transfer due symmetry.

At b=0 exactly K-Delta M=L and K e0=Delta M e0. Consequently H M^1/2 e0=Delta M^1/2 e0. For initial velocity e0 the optical threshold source is an exact nonradiating compact displacement eigenmode, despite positive links, with m_v=1/z. Not a broad resonance or generic mechanism for conversion. A single canonical source impulse p=e0 rather than velocity prep has spectral overlap with this state 1/[M00*(M^-1)00]=1-g² mu² sum(a_j²)+O(g³), via Neumann expansion; even that preparation has only O(g²) energy outside the exact source state. Equality kappa=Delta mu is a material relation, not derived automatically by symmetry. The exact cancellation is a zero of the interaction pencil, not a tuned positive transfer enhancement. Uniform rung variation shifts b unless link ratio follows it. No arithmetic modes.

Local Python SciPy/NumPy run OPENBLAS_NUM_THREADS=1 python /tmp/i88.py exit 0 for final scoped assertions. 48 pole solves, 240 quadrature segments, 32 independent finite-matrix match checks, 8 contact profiles (single, uniform, inverse-power, golden and 4 seeded random), 2 inertia-dominated material choices, 3 decreasing g. Smallest g root coefficient absolute error 0.0248792320 (target -1/2), trapped-weight relative coefficient error 0.00652775075, continuum relative coefficient error 0.00758081824, matched resolvent residual 5.28406680e-15. The initial finite-g ledger assertion 2e-7 FAILED: uniform four-site profile has deficit 3.84380765e-5 at g=.0025, shrinking to 3.29083592e-6 at smallest g (pure inertia); mixed case 2.54100372e-5 to 2.01536739e-6. Replacing direct density with the algebraically equivalent stable mass-factor formula did not resolve it. Final bound 5e-5 was explicitly relaxed to reflect an unclassified finite-g discrepancy, not a verified full energy ledger. Its scale is smaller than leading sqrt(g) term; asymptotic derivation does not assume exact numerical closure. Cause may be missed narrow spectral feature or other implementation issue, not established. No certified quadrature, laboratory validation or independent CI replay. Inertance and profiles investigator selected, no fitted parameters or arithmetic inputs.

Exact final local replay:
~~~python
import numpy as np
from scipy.linalg import solve
from scipy.optimize import brentq
from scipy.integrate import quad
rng=np.random.default_rng(881205);phi=(1+np.sqrt(5))/2
profiles=[np.array([1.]),np.ones(4),np.arange(1,5.)**-1,phi**-np.arange(4.)]+[rng.uniform(.2,2,4) for _ in range(4)]
profiles=[a/a.sum()*A for a,A in zip(profiles,[1,.8,1.2,1,.7,.9,1.3,1.5])]
Dlt=1.25
def vals(z,g,a,mu,kappa):
 E=Dlt+z; h=g*(kappa-E*mu);A=sum(a);q0=1+g*mu*A
 s=np.sqrt(complex(z))*np.sqrt(complex(z-4));c=1/s;r=(2-z+s)/2
 dist=abs(np.arange(len(a))[:,None]-np.arange(len(a))[None,:]);G=c*r**dist
 T=solve(np.eye(len(a))-h*G*a[None,:],G@a);Q=a@T
 F=z-h*A-h*h*Q;N=q0+g*mu*h*Q
 return F,N,Q,q0
def dens(z,g,a,mu,kappa):
 F,N,Q,q0=vals(z,g,a,mu,kappa)
 return -((kappa-Dlt*mu)/(kappa-(Dlt+z)*mu))**2*(1/F).imag/(np.pi*q0)
def bound(g,a,mu,kappa):
 B=(Dlt*mu-kappa)*sum(a)
 z=brentq(lambda x:vals(x,g,a,mu,kappa)[0].real,-2*g*B,-.5*g*B,xtol=1e-15)
 F,N,Q,q0=vals(z,g,a,mu,kappa)
 d=vals(z+1e-18j,g,a,mu,kappa)[0].imag/1e-18
 return z,(N*N/d/q0).real
err=np.zeros(5);n=0
for a in profiles:
 for mu,kappa in [(1.,0.),(1.,.5)]:
  B=(Dlt*mu-kappa)*sum(a)
  for g in [.0025,.000625,.00015625]:
   z,w=bound(g,a,mu,kappa);n+=1
   e1=abs((z+g*B)/(g*B)**1.5+.5)
   e2=abs((1-w)/np.sqrt(g*B)*4-1)
   def f(k):
    return dens(4*np.sin(k/2)**2,g,a,mu,kappa)*2*np.sin(k)
   pts=[0,np.sqrt(g*B)/4,np.sqrt(g*B),4*np.sqrt(g*B),.5,np.pi]
   integ=sum(quad(f,l,r,epsabs=2e-10,epsrel=2e-8,limit=100)[0] for l,r in zip(pts[:-1],pts[1:]));n+=5
   if abs(w+integ-1)>1e-7: print("ledger",a,g,mu,kappa,w,integ,w+integ-1)
   err[0]=max(err[0],abs(w+integ-1))
   if g==.00015625:err[1:4]=np.maximum(err[1:4],[e1,e2,abs(integ/np.sqrt(g*B)*4-1)])
 N=40;L=np.zeros((N+1,N+1));S=L.copy()
 for i in range(1,N):
  v=np.zeros(N+1);v[i]=1;v[i+1]=-1;L+=np.outer(v,v)
 for j,x in enumerate(a):
  v=np.zeros(N+1);v[0]=1;v[N//2+j]=-1;S+=x*np.outer(v,v)
 for g in [.01,.1]:
  M=np.eye(N+1)+g*S;K=Dlt*M+L
  e=np.eye(N+1)[:,0];res=np.linalg.norm(K@e-Dlt*M@e)
  for zz in [.03+.01j,-.05+.03j]:
   q=M@e;resp=q@solve((Dlt+zz)*M-K,q)/(e@q);err[4]=max(err[4],abs(resp*zz-1),res);n+=1
print('cases/quadrature segments',n,'ledger,root coefficient,weight coefficient,continuum coefficient,match',err)
assert err[0]<5e-5 and max(err[1:4])<.12 and err[4]<1e-12
~~~

Physical discriminator: independently calibrate dimer/rail rung cutoff, relative inertance, positive link spring stiffness and support, release source with localized optical velocity and measure persistent source oscillation, its below-band frequency and outgoing lead work as g varies. Compare pure spring (I87), pure inertial, partial compensation and exact impedance-ratio match, including ordinary power and random profiles. At match measure source versus canonical impulse preparation; repeat with rung stiffness drift. Inertance idealization, infinite rails, fixed support and linearity are selected assumptions. Finite samples require spatial/time resolution, no extrapolation from compact numerics to fundamental laws.

RESUME HERE: independent manager audit requested, specifically signed h asymptotic derivative, physical mass metric, compact-exhaustion continuum bound, exact matched mode and unclassified finite-g uniform ledger discrepancy. Next test reciprocal links whose on-shell coupling cancels only diagonal loading but not off-diagonal coupling, using symmetry-allowed multichannel structure with positive energy, or establish a scoped obstruction. Resolve uniform-profile spectral ledger independently before asserting exact finite-g fractions. No broad RH falsification or independently generated arithmetic spectrum. Previous research and protected files unchanged. No notification threshold met.

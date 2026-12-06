# PS104 — 2026-12-06: hyperbolic residual pole and strict nonlinear softening

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for perturbation identity and finite numerical observations; independent audit requested. P1 open. No user notification warranted.

Preflight: AGENTS.md, RESEARCH_STATE (91e1c96f), RESEARCH_LOG (4fccb595), protocol (ca67d897), continuity (61459cfd), CI summary (13cee29c, unrelated PASS), BOARD (initial ledger), PS102 commit 04a282e74525f06aea32e4b190914905dc985734 and PS103 commit d1efc6fc839f9a03098ba6544581edbc9fcb26da. Recovered conversation summaries Dec 1 06:14 (threshold/scattering), 07:24 (golden orbit), 14:19 (relative phase), Dec 2 P-M29 (generic gauge vacuum stress), Dec 3 P-M30 (generic gauge inertia). Full historical/archive search incomplete. No earlier quartic holonomy calculation recovered. This run fulfills PS103's actual hyperbolic numerical continuation instead of repeating compact models. Only this new lane note is written; no other gate, workflow, board or schedule changes. Manager: independently audit perturbative quartic identity, cusp gluing and numerical scope.

## Exact prediction beyond PS103

Fix a nonzero direction v=(a,b) in period space and real scale h. On the same six-sheet cusp torus, take the harmonic 1-form A with periods v. In curvature-radius-one units write L(h)=L0+hD+h²Q, with D=-2i A·grad and Q multiplication by q=|A|². The co-closedness of A gives D1=0 and self-adjointness on the common domain. The constant u0=1/sqrt(V), V=2pi, is the simple isolated zero eigenfunction. The essential spectrum is unchanged [1/4,infinity). A is bounded and decays in the cusp as in PS103. Analytic isolated-eigenvalue perturbation gives an eigenpair near zero. Normalize <u0,u(h)>=1. Complex conjugation gives even lambda(h). Let R be the inverse of L0 on the orthogonal complement of u0 (bounded because zero is isolated). Then u1=0, lambda2=mean(q), u2=-R[(q-mean(q))u0]. Taking the u0 projection at order h^4, the D u3 term vanishes since D u0=0, and the normalization kills all higher u terms paired with u0. Therefore

lambda(h)=h² mean(q) - h^4/V <q-mean(q), R(q-mean(q))> + O(h^6).

This is a strict negative quartic correction for every nonzero direction: q tends to zero in the cusp but has positive mean, so q-mean(q) is not zero and R is strictly positive on the mean-zero subspace. The same conclusion follows from the constant trial function upper bound, but the explicit coefficient is stronger and directly measurable. The quadratic coefficient is (a²-ab+b²)/(pi sqrt(3)) by PS103. Invariant polynomials under the order-six deck action theta->(b,b-a) are radial through degree four (conjugate to rotation by pi/3, angular harmonics of degree <=4 cannot be nonzero multiples of six); thus quartic coefficient also only depends on a²-ab+b², and anisotropy is first allowed at degree six. This symmetry does not assert that its degree-six coefficient is nonzero.

Physical frequency omega=(c_wave/ell)sqrt(lambda). At matched quadratic norm one, omega/h decreases initially as h grows, and a residual pole s=(1+sqrt(1-4lambda))/2 moves below 1. It is still a real bound-mode pole, not a zeta-zero resonance or a decay rate. At fixed action the softening modifies the restoring force; no dynamical gauge inertia or irreversible attraction follows. This quartic identity applies to nonarithmetic surfaces too, with appropriate harmonic norm. On a flat torus constant q instead gives exactly zero quartic correction. PS103 compact density controls have generic nonconstant q, so do not establish arithmetic specificity. Background magnetic eigenvalue bounds: https://arxiv.org/abs/1709.09482 ; the above coefficient is independently derived, not a claim of literature novelty.

## Executed hyperbolic FEM

Reused exactly PS102's mesh and weighted gluing on six modular domains. No zeta, prime frequencies, measured constants, or fitted coefficients in solver. For lambda<1/4, r=sqrt(1/4-lambda), the unique square-integrable exterior constant mode is y^(1/2-r), and higher Fourier modes are sqrt(y) K_r(nu*y), nu=2pi|m|/6. Thus the exact continuum cusp DtN derivative is d0=(1/2-r)/Y and dm=1/(2Y)-nu*(K_(r-1)+K_(r+1))/(2 K_r) evaluated at nu Y. This replaces the outgoing oscillatory DtN in PS102. Galerkin core matrix A=K-lambda M-B* D B. c is the boundary-mean functional (real, entries 1/(6N) on top nodes). Solve bordered system [A,c;c^T,0][u;mu]=[0;1], so a zero of real mu enforces an L² eigenmode with nonzero cusp mean. This constraint avoids the singular inverse at the root. The root search covers [-.001,.12], below continuum threshold; it is a numerical bracketing, not proof of no other roots. Analytic PS103 ensures the near-zero branch for sufficiently small angles. The physical pole interpretation follows the PS103 nonzero-mean Wronskian argument, not a direct complex-pole search.

28 roots (24 nonzero, 4 zero-flux controls), local Python NumPy/SciPy, all final assertions passed. Three directions of equal Q=a²-ab+b²=1: axis, (1,1/2)/sqrt(3/4), and RNG seed 104 random normalized direction; this is a direction control, not a prime-log power-law control. h=.05,.2, N=8,16,24 at Y=1.4 and N24 at Y=1.7. Geometry and sampling angles are investigator-selected. Values for axis, other directions match within roughly 7e-14 absolute (not evidence of exact isotropy beyond fourth order):

| N,Y | lambda(.05) | lambda(.2) |
|---|---:|---:|
| 8,1.4 | .000459396933898537 | .00732344295478891 |
| 16,1.4 | .000459346323010049 | .00732258776451484 |
| 24,1.4 | .000459336855689571 | .00732242772967479 |
| 24,1.7 | .000459397186867349 | .00732338624523115 |

Max fine relative discrepancy from quadratic formula .003893892944864752, including physical quartic term and discretization. Max root multiplier about 8.62e-13; max bordered residual about 7.24e-14. Zero-flux roots magnitude <4e-14. Relative decrease in lambda/h² between .05 and .2 at N24 Y1.4 ~.00367, much larger than the relative height change (~.00013). This is consistent with exact negative quartic term; two amplitudes are not a certified asymptotic coefficient. No independent numerical calculation of R(q-mean q) yet. Finite-element chords approximate the curved seams; mass quadrature, Fourier truncation, finite core mesh and matching errors remain uncertified. No physical apparatus or independent manager audit yet.

## Reproduction (executed)
Use the mesh and glue functions from the fenced Python source in PS102 at the pinned commit above, unchanged except omit unused Y argument in glue (or pass Y as below). Run with OPENBLAS_NUM_THREADS=1 python. The following is the executed continuation with only signature adapted back to PS102; the inherited PS102 mesh and glue code was copied to the sandbox and run. No CI claim.

~~~python
import numpy as np
from scipy.sparse import coo_matrix, bmat, csc_matrix
from scipy.sparse.linalg import spsolve
from scipy.special import kve
from scipy.optimize import brentq
# Append after PS102 mesh, glue definitions (do not execute PS102 main).

def pole(N,Y,data):
 K,M,top,m,B=data; nz=m!=0; nu=2*np.pi*abs(m[nz])/6; z=nu*Y
 c=csc_matrix((np.ones(len(top))/len(top),(top,np.zeros(len(top),int))),shape=(K.shape[0],1)); rhs=np.zeros(K.shape[0]+1,complex);rhs[-1]=1
 def f(lam,detail=False):
  r=np.sqrt(.25-lam);D=np.full(len(m),(.5-r)/Y);D[nz]=.5/Y-nu*(kve(r-1,z)+kve(r+1,z))/(2*kve(r,z)); T=B.conj().T@(D[:,None]*B)
  A=(K-lam*M-coo_matrix((T.ravel(),(np.repeat(top,len(top)),np.tile(top,len(top)))),shape=K.shape)).tocsc(); F=bmat([[A,c],[c.T,None]],format='csc'); sol=spsolve(F,rhs); mu=sol[-1]; assert abs(mu.imag)<1e-8
  if detail:return abs(mu),np.linalg.norm(F@sol-rhs),abs(np.mean(sol[top])-1)
  return mu.real
 root=brentq(f,-.001,.12,xtol=2e-12);return root,f(root,True)

rng=np.random.default_rng(104);d=rng.uniform(-1,1,2); d/=np.sqrt(d[0]**2-d[0]*d[1]+d[1]**2); profiles={'axis':np.array([1.,0.]),'power':np.array([1.,.5])/np.sqrt(.75),'random':d};rows={}
for N,Y in [(8,1.4),(16,1.4),(24,1.4),(24,1.7)]:
 KM=mesh(N,Y)
 for name,vec in profiles.items():
  for h in [.05,.2]:
   a,b=h*vec; lam,res=pole(N,Y,glue(N,Y,KM,a,b));pred=h*h/(np.pi*np.sqrt(3));rows[N,Y,name,h]=(lam,pred,res); print(N,Y,name,h,lam,lam/pred-1,res,flush=True)
   assert max(res)<1e-7 and lam>0
 lam,res=pole(N,Y,glue(N,Y,KM,0.,0.));print('zero',N,Y,lam,res,flush=True);assert abs(lam)<1e-9
for name in profiles:
 for h in [.05,.2]:
  a=rows[24,1.4,name,h];b=rows[24,1.7,name,h];assert abs(a[0]-b[0])/a[1]<.02;assert abs(a[0]/a[1]-1)<.02
print('all assertions passed; max fine relative error',max(abs(v[0]/v[1]-1) for k,v in rows.items() if k[0]==24),flush=True)
~~~

RESUME HERE: use an explicitly conservative slow gauge + wave Hamiltonian to check adiabatic failure at h=0 and whether energy transfer to the continuum can select trivial holonomy. Coordinate with manager P-M29/P-M30 to avoid duplicate static vacuum stress or gauge inertia. Compare generic compact and open controls; if possible compute R(q-mean q) independently to distinguish curvature correction from discretization. No emergent prime statistics or critical-line behavior established. No substantial new fundamental discovery.

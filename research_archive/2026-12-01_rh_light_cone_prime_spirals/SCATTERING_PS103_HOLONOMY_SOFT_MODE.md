# PS103 — 2026-12-06: holonomy soft mode, exact leading stiffness and nonarithmetic controls

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the leading perturbation result and executed compact-model controls. P1 remains open. No new fundamental-discovery notification. Manager audit requested.

Preflight: AGENTS a45bff80; research state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; unrelated CI summary 1396167a (PASS, not this calculation); BOARD 3b48bd13 (initial ledger and assignments); PS102 blob e8680449, commit 04a282e74525f06aea32e4b190914905dc985734. Recovered Nov 30 cusp threshold versus interface decay and Dec 1 removable single golden phase, relative-phase echo; no earlier small-holonomy stiffness derivation recovered. Full archive/history search incomplete. Preserve all other files. This extends PS102's exact zero-mode absence and real-frequency scattering, not another reflection-phase experiment. The intended full hyperbolic FEM continuation could not be executed: tool rejected unsupported yield_time_ms and then streaming session was unavailable. Chose a compact conformal control model instead, and give an independent analytic hyperbolic prediction, clearly distinguished from the executed controls.

## Exact small-holonomy prediction

On the six-sheet modular commutator quotient of PS102 (one cusp, area 2pi in curvature -1 units), let theta=(a,b) be the two flat U(1) holonomy angles, cusp holonomy trivial. The compactification is an equianharmonic torus (source https://doi.org/10.1093/imrn/Rnab376). The PS102 seam angles are (a,b,b-a,-a,-b,a-b). With T seam phase zero, loops that move along T seams and across S seams measure a and b (up to orientation); the consistent gluing realizes all theta mod 2pi, and trivial character iff both angles vanish mod 2pi. Thus theta is an integral period basis (unimodular coordinate change on the character torus), not two arbitrary local gauge potentials.

Let A(theta) be the real harmonic 1-form with those periods, pulled back from the compactification. In two dimensions the Hodge star and 1-form Dirichlet norm are conformally invariant. The forms are closed and co-closed and their hyperbolic pointwise norms are bounded, decaying in the cusp (smooth compactification coordinate q=exp(2pi i z/6), hyperbolic norm O(y exp(-2pi y/6))). In a fixed periodic gauge, L_theta=(d+iA)^*(d+iA). Its closed quadratic form has common H1 domain and is analytic in theta, with bounded coefficients relative to the unperturbed form. The constant eigenfunction u0=1/sqrt(2pi) is simple and isolated at zero; essential spectrum stays [1/4,infty) because the connection is cusp-trivial and can be gauged to zero there, leaving a compact perturbation. Standard isolated-eigenvalue analytic perturbation applies locally. For any direction theta, the term linear in A annihilates u0 by co-closedness. Consequently the second-order eigenvalue is exactly ||A||^2/(2pi), without intermediate-state correction. Complex conjugation implies lambda(-theta)=lambda(theta); the remainder is O(|theta|^4).

Under deck sheet shift, theta maps to (b,b-a), preserving the harmonic norm. Invariance under this order-six map forces the period-basis matrix to be C [[1,-1/2],[-1/2,1]]. In a unimodular period basis on an oriented compact genus-one surface the Hodge metric determinant is 1: the wedge pairing matrix has determinant one and the Hodge star squares to -I with determinant one, while the Gram matrix is their product up to orientation convention. Positive definiteness fixes C=2/sqrt(3). Therefore

lambda_0(a,b) = (a^2-ab+b^2)/(pi sqrt(3)) + O(|theta|^4).

No zeta input or fitted coefficient. Physical eigenfrequency omega_0=(c_wave/ell) sqrt(lambda_0); wave speed and curvature radius carry units, theta is a dimensionless angle. At theta=(h,0), omega_0/h tends to (c_wave/ell)/sqrt(pi sqrt(3)). Compare the directions (1,0), (1,1/2)/sqrt(3/4), and a random direction normalized to the same a^2-ab+b^2. All must have the same leading coefficient. The continuous threshold remains omega_c=c_wave/(2ell); the new mode is a bound mode, not a decay rate.

For small nonzero theta the bound eigenfunction has nonzero cusp constant term: local elliptic regularity and analytic perturbation ensure convergence of its trace mean at a fixed cusp height to that of u0; an L2 solution has constant Fourier term c(theta)y^(1-s), with s=(1+sqrt(1-4lambda))/2. Standard meromorphic Eisenstein construction then gives a residual pole of the single-channel scattering coefficient at s(theta) (not a zeta-zero pole). One way to see the coupling: cut off y^s in the cusp, construct Eisenstein via the resolvent, and pair the compact source with the eigenfunction; Green's identity gives nonzero boundary Wronskian proportional to 6(2s-1) conjugate(c). Thus s=1-(a^2-ab+b^2)/(pi sqrt(3))+O(|theta|^4), with cusp coefficient normalization as in PS102. This is a local real pole migration, not a computed complex resonance or a proof about RH. The twisted resolvent construction and pole argument are requested for independent audit. Perturbation background: Phillips/Sarnak, https://doi.org/10.1090/S0894-0347-1992-1127079-X (general spectral perturbation, not asserted to prove the particular coefficient above).

## Physical selection and discriminating controls

The leading restoring energy at fixed wave action J>0 is conditionally E_wave=J omega_0. It has a local conical minimum at trivial holonomy, with slope depending on wave action and curvature. This provides a physical tendency if a slow dynamical gauge coordinate is introduced, not autonomous selection: there is no specified gauge inertia or dynamical law, no dissipation, and the oscillator adiabatic condition |dot omega|/omega^2 << 1 breaks down at zero for generic nonzero approach speed. Energy conservation does not imply attraction. In particular this mechanism cannot by itself select the modular metric: on any conformal torus, the coefficient is the harmonic period Gram form divided by area, so trivial holonomy minimizes the lowest frequency regardless of the conformal modulus. Nonarithmetic local density changes preserving conformal modulus and area preserve the entire quadratic coefficient. Distinguish this from the scattering-phase sensitivity in PS102.

Executed independent controls: a compact physical membrane/oscillator model on a periodic torus, with action integral of |(d+i theta)u|_G^2 and kinetic mass density w(x)>0, mean 2pi, and G positive symmetric determinant one. Fourier Galerkin matrices K diagonal (2pi n+theta)^T G (2pi n+theta), M Fourier coefficient of w at n-m. Both are Hermitian, M positive, so the generalized wave equation conserves 1/2(dot u* M dot u+u* K u). Constant G represents the conformal Dirichlet geometry; w is variable inertia. It has NO cusp, NO continuous threshold and NO scattering, and is not a numerical solution of the hyperbolic pole problem. Compare uniform, power-profile and seeded random densities, then square and sheared conformal Gram matrices. These independently selected controls are not fitted parameters, and the word power here is an exponent-two periodic density, not a scale-free prime distribution. The same perturbation coefficient theta^T G theta/(2pi) follows for all densities, since the stiffness derivative annihilates the constant mode and its mass norm is fixed. Compact density controls test specificity of the soft mode, not of the hyperbolic cusp threshold.

135 generalized eigenvalue solves in local Python, 3 Fourier truncations L=3,5,7 (49,121,225 modes), three holonomy directions, h=.025,.1,.2 and five geometry/density combinations. All programmed assertions passed. Max relative discrepancy from leading prediction 0.0004575112558417027; convergence between L5 and L7 for random densities checked to absolute 1e-8 (not a certified continuum error). At h=.2, hexagonal Gram prediction .006366197723675814; uniform axis .006366197723675815; power axis .006363285116878548; random axis .006365774415758790. Random density and square Gram axis .0055130090230814804 versus prediction .005513288954217921; square power direction .009188036282717868 versus .009188814923696534. Sheared Gram random direction .0064991756173231885 versus .006499619978118686. Thus geometric stiffness depends on conformal modulus but is not arithmetic-specific; compact nonarithmetic control exhibits same leading mechanism. No emergent prime logs or zeta modes demonstrated.

## Executed certificate (local, not CI)
~~~python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(103)
G=2/np.sqrt(3)*np.array([[1,-.5],[-.5,1.]])
Gs={'hex':G,'square':np.eye(2),'shear':np.array([[1.25,-.5],[-.5,1.]])}
N=64; x,y=np.meshgrid(np.arange(N)/N,np.arange(N)/N,indexing='ij'); weights={ 'uniform':np.ones((N,N)), 'power':(1+.6*np.cos(2*np.pi*x))**2, 'random':np.exp(sum(rng.uniform(-.35,.35)*np.cos(2*np.pi*(i*x+j*y)+rng.uniform(0,2*np.pi)) for i,j in [(1,0),(0,1),(1,1),(2,1)]))}
a,b=rng.uniform(-1,1,2); dirs={'axis':np.array([1.,0.]),'power':np.array([1.,.5]),'random':np.array([a,b])}
for d in dirs: dirs[d]/=np.sqrt(dirs[d]@G@dirs[d])
rows={}
for L in [3,5,7]:
 modes=np.array([(i,j) for i in range(-L,L+1) for j in range(-L,L+1)]); diff=modes[:,None,:]-modes[None,:,:]
 for name,w in weights.items():
  w=w*(2*np.pi/w.mean()); F=np.fft.fft2(w)/N**2; M=F[diff[:,:,0]%N,diff[:,:,1]%N]; assert np.max(abs(M-M.conj().T))<1e-10
  for gname,gg in Gs.items():
   if gname!='hex' and name!='random':continue
   for dname,d in dirs.items():
    for h in [.025,.1,.2]:
     th=h*d; k=2*np.pi*modes+th; K=np.diag(np.einsum('ni,ij,nj->n',k,gg,k)); lam=eigh(K,M,subset_by_index=[0,0],check_finite=False,eigvals_only=True)[0]; pred=th@gg@th/(2*np.pi); rows[L,name,gname,dname,h]=(lam,pred)
     assert lam>0 and abs(lam/pred-1)<.003
for gname in Gs:
 for dname in dirs:
  for h in [.025,.1,.2]:
   a=rows[5,'random',gname,dname,h][0]; b=rows[7,'random',gname,dname,h][0]; assert abs(a-b)<1e-8
print('dirs',dirs)
print('solves',len(rows),'max relative discrepancy',max(abs(a/b-1) for a,b in rows.values()))
for key,(a,b) in rows.items():
 if key[0]==7 and key[-1]==.2:print(key,a,b,a/b)
print('all assertions passed')
~~~

Manager audit: period lattice and symmetry factor, perturbation at zero, cusp constant term, Wronskian, and compact-control scope. No changes to old gates, protected workflows, schedule, or BOARD. No claim of novelty in established Hodge/perturbation theory. RESUME HERE: use PS102 paired-edge FEM with real subthreshold DtN d0=(1-s)/Y and dm=1/(2Y)+nu K'_(s-1/2)(nu Y)/K_(s-1/2)(nu Y); solve constrained boundary-mean-one bordered system for vanishing Lagrange multiplier, compare pole migration against the exact stiffness at two heights and decreasing angles. Do not count compact controls as that validation. Then investigate whether a fully conservative dynamical gauge model can select trivial holonomy and whether any further mechanism selects an arithmetic conformal metric rather than a continuum.
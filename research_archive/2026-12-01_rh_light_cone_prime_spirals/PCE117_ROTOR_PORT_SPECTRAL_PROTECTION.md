# PCE117 — observable local inertia sensitivity and exact dark-mode classification
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic identities and local executed certificate; P1/G1 OPEN. Manager audit requested. Return to distinct M121 handoff (BOARD blob 0636966a), rotor inertia/frequency derivative. PCE116 (aa96f7ef) ruled out bounded reciprocal attachments as acoustic logarithmic softening; CONE_ENERGY.md (66f5f61a, PCE-HESSIAN tail) derived mixed reduced wave/rotor Hessian, static cycle screening, common-inertia product and derivative law. Here individual inertia changes are tied to independently calibrated torque-port residues and an exact protected-mode count, not another gap sweep. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd and BOARD handoffs inspected; directory AGENTS absent. CI ef60e49c, 19:31:35Z run 47689973946 at 1c51726 predates this result. Historical transcripts and auxiliary records not exhaustively reconciled; no priority claim. Previous work, protected workflows, Cathedral gates and schedules unchanged.

## Reciprocal physical model and exact prediction
Use the prior wave/rotor Hamiltonian H=-2 sum_e w_e Re(a_u* exp(i theta_e) a_v) + sum_chords P_e^2/(2 I_e), with fixed wave norm, theta zero on tree edges, dynamical chord phases only. Positive weights, connected tree. The phase-aligned Perron state f is the constrained minimum; f^T f=n. The previous reduced quadratic Hamiltonian is H2=(p^T m p+q^T m q+2q^T c theta+theta^T D theta+P^T I^(-1)P)/2, where m=Q^T(Lambda Id-A)Q, Q spans f-perp, c=Q^T C, C_{u,e}=-sqrt(2)g_e f_v, C_{v,e}=sqrt(2)g_e f_u, D_ee=2g_e f_u f_v. All I_e>0, m and K=[[m,c],[c^T,D]] positive definite on this reduced space by previous phase-energy identity and tree connectivity. Here q,p are reduced canonical coordinates; x=(q,theta). Equations J xddot+K x=F, J=diag(m^(-1),I), with F an externally calibrated small generalized force (zero in free dynamics). Units: adopt reference wave coupling and action as units, time their action/energy ratio; I is dimensionless physical rotor inertia in corresponding energy*time^2 units, theta an angle. Physical frequency is dimensionless frequency divided by the reference time. Unforced quadratic energy conserved. Applied torque performs work, so no conservation claim for forced response.

Let W=J^(-1/2), B=W K W, B v_j=lambda_j v_j, orthonormal v_j, lambda_j=omega_j^2>0. At rotor e, with unit torque input and angle readout, the susceptibility at complex squared frequency z is
chi_e(z)=[(K-zJ)^(-1)]_ee = sum_j R_ej/(lambda_j-z), R_ej=|v_j,e|^2/I_e.
Thus experimentally measure residues of the angle response to calibrated torque (or the coefficient R_ej/omega_j in the undamped impulse sine response), not just power in an arbitrary receiver. For a simple frequency branch at fixed other parameters,
d log omega_j/d log I_e = -I_e R_ej/2.
Proof: derivative B w.r.t. log I_e is -(P_e B+B P_e)/2. Hellmann–Feynman gives d lambda_j=-lambda_j |v_j,e|^2. Three independent checks:
sum_j R_ej=1/I_e,
sum_j R_ej/lambda_j=(K^(-1))_ee=(D-c^T m^(-1)c)^(-1)_ee,
sum_j lambda_j R_ej=D_ee/I_e^2.
Completeness and B_ee=D_ee/I_e prove the first and third; inversion of K proves the second. Positive residues and inertia derivatives do not select arithmetic spacing. For a degenerate eigenspace, measured residue is summed over it; first-order splittings follow eigenvalues of projected derivative, not arbitrary basis components. Inertia-insensitivity to all rotors at an isolated mode is exactly rotor-darkness. A dark mode solves m^2 q=lambda q, c^T q=0 in physical coordinates. Since m positive, this is equivalent to q being an eigenvector of m with eigenvalue sqrt(lambda). It then gives a mode with theta=0 at every inertia, not just a zero first-order slope. Conversely, zero slopes for every inertia at a simple mode imply all rotor components vanish. A ratio can have zero first derivative if two modes have identical participation, without being globally protected.

## Exact classification on complete binary tree with sibling chords
Depth L, n=2^(L+1)-1. Tree weights depend only on child depth and sibling chord weights only on their depth; both strictly positive. The automorphisms of the rooted decorated tree act transitively on each level. Perron uniqueness makes f level-constant. For any wave eigenvector y=Qq, c^T q=0 iff sibling values are equal (because f is positive and equal within each pair). Every adjacency eigenvector satisfying sibling equality is level-constant: root and level one are constant. Suppose through depth d all levels constant. At every vertex of depth d, the eigen-equation subtracts the identical parent and sibling contributions, leaving the same weighted sum of its two child values; child pair equality and common positive depth weight imply every vertex of depth d+1 has identical value. Induct through L. Conversely every level-constant vector has zero chord coupling and the radial subspace is adjacency-invariant. Its dimension L+1; the Perron vector occupies one dimension, leaving exactly L independent dark wave modes. Restricted adjacency in normalized level basis is a real symmetric tridiagonal with positive off-diagonals (sqrt(2) times tree edge weight), hence simple eigenvalues by the component recurrence. Even if a bright frequency coincides, the invariant dark subspace persists; individual eigensolver basis vectors at accidental coincidences need not be dark. No claim that nonradial disorder always removes darkness; the finite controls below did. This classification holds for arbitrary positive depth profiles and arbitrary positive individual rotor inertias. Dark count grows as log_2(n+1)-1, but this is a count of symmetry-protected modes, not logarithmic frequencies or primes. The topology itself is specified; dark frequencies change with depth weights. Rotor-only measurements cannot see these modes; an independent wave-phase probe in the radial sector can. Thus absence of a line in a reciprocal torque port does not imply absence of a physical mode. This is a concrete symmetry discriminator, not a fundamental law discovery.

Physical test: fabricate or emulate reciprocal wave oscillators with controllable phase links, independently calibrate equilibrium wave occupation and rotor inertias, measure complex torque/angle response and free resonances under small individual inertia changes. Check predicted slope/residue identity and static/moment sums. Compare depth-uniform, depth power law, depth random, and independently disordered edges, with same topology. Test dark lines separately using wave-phase excitation/readout, not just rotor angles. Vary drive amplitude to verify linear regime and measure loss/broadening separately; the exact formulas are for undamped linearization, not finite-amplitude dynamics. No laboratory data or autonomous binary graph formation.

## Executed local certificate
Python NumPy/SciPy in container, OPENBLAS_NUM_THREADS=1, /tmp/pce117.py, exit 0. 48 reduced eigensystems: L=2,3,4,5, four weight profiles, three inertia scales each with independently drawn positive individual rotor inertias. 144 complex frequency checks against direct physical-coordinate matrix inverse (every rotor port in each). Central differences in one chosen local inertia per system, isolated eigenvalues only (gap > .001 lambda); finite difference step 1e-5. Static and first positive moment checked against independent matrix formulas for each port. All programmed assertions passed. Maximum absolute log-frequency slope error 9.396483591217474e-7 (finite difference, not interval certification); max relative complex-port discrepancy 1.7282775872467302e-13; static 1.984354949560536e-11; moment 1.5302501857398387e-11. Using total rotor participation <1e-16 as darkness diagnostic, uniform, power and radialrandom all gave L dark eigenvectors for each L and inertia scale; independent edge disorder gave zero in tested cases. Analytic classification, not numerical threshold, proves radial result. Finite-size control only, no generic-disorder theorem, no time evolution, no linewidth or laboratory data. Weights, topology, norm, inertia scales, probe frequencies, seeds and tolerances investigator-selected without fitting. No fresh CI or independent audit. Full history not exhausted.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.special import expit

def build(L,kind):
 n=2**(L+1)-1; ch=np.arange(1,n); pa=(ch-1)//2; u=ch[::2]; v=ch[1::2]; r=len(u); dep=np.floor(np.log2(ch+1)).astype(int); rng=np.random.default_rng(117+L)
 if kind=='uniform': w=np.ones(n-1); g=np.full(r,.5)
 elif kind=='power': w=dep**(-.7);g=.5*dep[::2]**(-.4)
 elif kind=='radialrandom': w=rng.uniform(.6,1.4,L)[dep-1];g=rng.uniform(.2,.8,L)[dep[::2]-1]
 else: w=rng.uniform(.6,1.4,n-1);g=rng.uniform(.2,.8,r)
 A=np.zeros((n,n)); a=np.r_[pa,u];b=np.r_[ch,v];ww=np.r_[w,g];np.add.at(A,(a,b),ww);np.add.at(A,(b,a),ww)
 ev,U=eigh(A);f=abs(U[:,-1])*np.sqrt(n);Q=null_space(f[None]);m=Q.T@(ev[-1]*np.eye(n)-A)@Q
 C=np.zeros((n,r));C[u,np.arange(r)]=-np.sqrt(2)*g*f[v];C[v,np.arange(r)]=np.sqrt(2)*g*f[u];c=Q.T@C;D=np.diag(2*g*f[u]*f[v]);K=np.block([[m,c],[c.T,D]])
 e,V=eigh(m);root=(V*np.sqrt(e))@V.T;return K,root,m,c,r

def normal(K,root,I):
 d=len(root); W=np.zeros_like(K);W[:d,:d]=root;W[d:,d:]=np.diag(1/np.sqrt(I));return W@K@W,W

N=0;maxs=maxport=maxstatic=maxmoment=0.;darkcounts={}; ratio=[]
for L in [2,3,4,5]:
 for kind in ['uniform','power','radialrandom','random']:
  K,root,m,c,r=build(L,kind);d=len(m);rng=np.random.default_rng(900+L)
  for scale in [.2,1.,5.]:
   I=scale*rng.uniform(.6,1.4,r); B,W=normal(K,root,I);lam,V=eigh(B);assert lam[0]>0
   R=V[d:]**2; dark=np.sum(R.sum(0)<1e-16);darkcounts.setdefault(kind,set()).add((L,int(dark)))
   if kind!='random': assert dark==L,(kind,L,dark)
   else: assert dark==0,(L,dark)
   chi0=(R/lam) .sum(1)/I; exact=np.diag(np.linalg.inv(K))[d:]; er=np.max(abs(chi0-exact)/exact);maxstatic=max(maxstatic,er);assert er<1e-9
   mom=R@lam/I; ex=np.diag(K)[d:]/I**2;er=np.max(abs(mom-ex)/ex);maxmoment=max(maxmoment,er);assert er<1e-10
   for z in [.1+.2j,1+.3j,3+.5j]:
    J=np.zeros_like(K);J[:d,:d]=np.linalg.inv(m);J[d:,d:]=np.diag(I)
    direct=np.diag(np.linalg.inv(K-z*J))[d:]; modal=(R/(lam-z)).sum(1)/I;err=np.max(abs(modal-direct)/np.maximum(abs(direct),1e-12));maxport=max(maxport,err);assert err<1e-9
   a=int(rng.integers(r));h=1e-5;ip=I.copy();im=I.copy();ip[a]*=np.exp(h);im[a]*=np.exp(-h)
   lp=eigh(normal(K,root,ip)[0],eigvals_only=True);lm=eigh(normal(K,root,im)[0],eigvals_only=True)
   gap=np.minimum(np.r_[np.inf,np.diff(lam)],np.r_[np.diff(lam),np.inf]);mask=gap>1e-3*lam
   slope=(np.log(lp)-np.log(lm))/(4*h);err=np.max(abs(slope[mask]+R[a,mask]/2),initial=0);maxs=max(maxs,err);assert err<1e-6
   assert np.max(abs(R.sum(1)-1))<1e-12
   N+=1
print('systems',N,'dynamic port checks',3*N,'dark counts',sorted((k,sorted(v)) for k,v in darkcounts.items()))
print('max local slope error',maxs,'max complex port relative error',maxport,'max static relative error',maxstatic,'max moment relative error',maxmoment)
~~~

RESUME HERE: manager audit of exact local-inertia/torque-residue and dark-subspace classification requested. Test nonlinear reciprocal wave/rotor leakage from prepared dark sector (or exact invariant submanifold if symmetry holds), with measured torque-work and independently seeded symmetry breaking; no more static gap sweeps. No substantial new RH-specific physical discovery or broad falsification. No user-facing notification.
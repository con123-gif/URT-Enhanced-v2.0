# PCE18 — Inertia-invariant frequencies versus measurable rotor poles (2026-12-02)

Manager handoff P-M19 (BOARD blob 8cca8650e457d0d9f615a705825dbad258a11c85): PCE-HESSIAN audit and measurable frequency/polarization selection surviving inertia variation, no generic gap sweep. Read root AGENTS 8db0201d, continuity 61459cfd, own CONE_ENERGY.md 66f5f61a (PCE-HESSIAN), PCE17 commit 4c92684be68d7fe6d0721c09292afc50fc5a0329. Older full conversation and other separate PCE source records not re-read; not used as premises. This lane addresses movable chord inertia rather than the separate fixed-loop probe or cusp geometry work. No modifications to old project, gates, workflows, other specialists' files or schedules.

## Model and exact observable

Use the independently derived constrained minimum of PCE-HESSIAN, positive reduced quadratic energy (p^T m p + q^T m q + 2 q^T c theta + theta^T D theta + P^T P/I)/2. Here m is the restriction of Lambda Id-A to the Perron-orthogonal subspace of a connected positive weighted adjacency A, and c,D are the mixed wave/chord and bare chord stiffness matrices already derived there. Fixed action removes the global U(1) pair. All reduced matrices positive where required: m>0, K=[[m,c],[c^T,D]]>0 by the edge phase energy on the connected tree, I>0. No arithmetic inputs. Dimensionless time is physical time times J0/hbar with independent reference energy J0; I is reduced inertia; omega_phys=(J0/hbar) omega. Let T=diag(m,Id_e/I), L=T^(1/2) K T^(1/2). Physical coordinates y=(q,theta) satisfy yddot=-TK y + T(0,f), where f is externally calibrated small torque. Set z=omega^2 (complex, off spectrum). Then torque-to-angle susceptibility is
 chi(z)=[D-I z Id-c^T(m-z m^(-1))^(-1)c]^(-1)
       = sum_j b_j b_j^T/(lambda_j-z), b_j= v_{j,rotor}/sqrt(I).
The Schur expression first holds away from the eigenvalues of m^2 and the full L; the spectral expression extends meromorphically through removable bare poles. v_j are orthonormal real eigenvectors of L, lambda_j=omega_j^2>0. This is a causal conservative response with retarded boundary value, not a dissipative relaxation law.

Exact independent measurements:
 sum b_j b_j^T=Id/I,
 sum lambda_j b_j b_j^T=D/I^2,
 sum b_j b_j^T/lambda_j=S^(-1), S=D-c^T m^(-1)c.
First two by spectral resolution of Id and L; last by static block inversion. Thus inertia, bare stiffness, and screened stiffness are separately measurable moments of the SAME reciprocal response. Residues grouped at degeneracy are positive semidefinite, so cannot cancel to create false dark poles in the full torque-angle matrix. Single-channel cancellation remains possible.

PCE-HESSIAN slope law independently re-derived: L'(log I)=-(P_r L+L P_r)/2 where P_r is the rotor projection; at a simple eigenvalue, d log omega/d log I=-||P_r v||^2/2=-I||b||^2/2. In particular a pole seen by any rotor torque and angle channel cannot be a stationary simple positive frequency under inertia tuning. At a degenerate lambda, diagonalize the restriction of the derivative, which is -lambda times the compression of P_r; its nullspace consists exactly of eigenvectors with rotor component zero (positivity). For any such vector (u,0), the block equations give m^2 u=lambda u and c^T m^(1/2)u=0, equivalently m u=sqrt(lambda)u and c^T u=0, independent of I. Conversely any such u is a full dark eigenvector for every I. This establishes an exact invariant-mode criterion, not a statement that a fixed ratio of two bright frequencies is impossible; equal fractional sensitivities can occur. A stationary spectral line can be visible to an independent wave probe while absent from all chord torque channels. No zeta claim.

## Independent physical geometry and local ratio test

Complete binary tree depth d, all sibling pairs joined by a chord (including internal pairs), tree couplings J_k>0 and chord couplings g_k>0 constant at each depth. Perron occupations radial by automorphisms. A dark wave eigenvector must have equal values on every sibling pair (c^T u=0 in lifted coordinates). The root has one value; the pair at level 1 is equal. Inductively if the values at levels k and k-1 are radial, the eigenvalue equation at each level-k node fixes the sum of the values of its two children to the same constant (same couplings and sibling values); their equality therefore makes level k+1 radial. Conversely all radial wave modes are dark. The radial adjacency restriction is a Jacobi matrix with positive off-diagonal entries sqrt(2) J_k and diagonal g_k at nonroot depths, zero at root. There are d+1 simple radial eigenvalues, one Perron mode removed, leaving exactly d invariant positive frequencies. This holds for generic depth-dependent power-law couplings as well as constant couplings, without arithmetic inputs. It is NOT true that every internal sibling difference is a bare adjacency eigenvector; descendants participate. Initial numerical assertion of n-1-e dark modes failed and was corrected before the final executed certificate. Leaf sibling differences are exact independent modes, since parent forcing cancels and there are no descendants.

For a leaf pair with constant J and g, the antisymmetric wave has m eigenvalue mu=Lambda+g, chord bare stiffness D_l=2g r_l^2, squared mixed coupling c_l^2=4g^2 r_l^2=2g D_l. Its rotor/wave block of L is [[mu^2,sqrt(mu/I)c_l],[sqrt(mu/I)c_l,D_l/I]]. Let kappa=sqrt(2g/mu)<1 (Lambda>g by positive tree coupling). The two positive squared frequencies have trace mu^2+D_l/I, determinant mu^2 D_l(1-kappa^2)/I. Their frequency ratio is minimized at I=D_l/mu^2 by minimizing trace/sqrt(det) via x+x^(-1)>=2, and its exact minimum is sqrt((1+kappa)/(1-kappa)). This is an avoided-crossing ratio controlled by independent coupling, not a universal golden ratio. With constant couplings and increasing depth, the radial Jacobi matrix has interior off-diagonal sqrt(2)J and diagonal g. Row-sum bound Lambda<=g+2sqrt(2)J and the trial supported on levels 1..d with sinusoidal entries gives Lambda>=g+2sqrt(2)J cos(pi/(d+1)); hence Lambda tends to g+2sqrt(2)J. Kappa then tends to sqrt(g/(g+sqrt(2)J)), continuously tunable by material g/J. Depth limit does not remove dependence. Independent bare wave and rotor calibrations determine the predicted minimum without fitting.

## Executed local numerical certificate

NumPy/SciPy Python, OPENBLAS_NUM_THREADS=1; corrected script exit 0. 64 positive eigensystems, depths 2..5, four physical couplings/geometries (constant sibling, depth-power -1/2 sibling, seeded independent random edge strengths, randomized chord destinations), four inertias .03,.3,3,30. 16 separate leaf pair spectral checks plus matched and decade-detuned ratio assertions. For random controls no claim of generic probability theorem from these finite samples. Dark subspace detected by degeneracy grouping at 1e-9 absolute and singular-value threshold, with direct residual verified; exact count for symmetric cases is analytic, numerical classification for other cases finite tolerance only. Counts n=7,15,31,63: constant and power-law 2,3,4,5 respectively; random and rewired 0 in each sampled geometry. Maximum relative discrepancy for three response sum rules respectively 5.2647e-14, 3.1894e-14, 2.4638e-11; complex-frequency response relative discrepancy 5.1912e-14; max dark eigenvector residual 2.1258e-12. Leaf minimum ratio at n=7,15,31,63 with J=1/sqrt(2),g=.5: 2.1999091,2.0797091,2.0269144,1.9985132. Exact infinite-depth limit sqrt((1+1/sqrt(3))/(1-1/sqrt(3))) about 1.93185. No zeta fit or laboratory data. All tests concern model equilibrium linear response; no CI claimed.

Reproduction script (corrected, locally executed):
~~~python
import numpy as np
from scipy.linalg import eigh, null_space
rng=np.random.default_rng(20261202)
def model(L,kind):
 n=2**(L+1)-1; child=np.arange(1,n);par=(child-1)//2;u=child[::2];v=child[1::2];e=len(u)
 j=np.full(n-1,1/np.sqrt(2));g=np.full(e,.5)
 if kind=='random': j*=rng.uniform(.7,1.3,n-1);g*=rng.uniform(.7,1.3,e)
 if kind=='power':
  dep=np.floor(np.log2(child+1));j*=dep**(-.5);g*=np.floor(np.log2(u+1))**(-.5)
 if kind=='rewired':v=rng.permutation(v)
 A=np.zeros((n,n));src=np.r_[par,u];dst=np.r_[child,v];w=np.r_[j,g];np.add.at(A,(src,dst),w);np.add.at(A,(dst,src),w)
 a,U=eigh(A);r=abs(U[:,-1])*np.sqrt(n);M=a[-1]*np.eye(n)-A;Q=null_space(r[None,:]);m=Q.T@M@Q
 C=np.zeros((n,e));C[u,np.arange(e)]=-np.sqrt(2)*g*r[v];C[v,np.arange(e)]=np.sqrt(2)*g*r[u];c=Q.T@C;D=np.diag(2*g*r[u]*r[v]);S=D-c.T@np.linalg.solve(m,c)
 mu,V=eigh(m);root=(V*np.sqrt(mu))@V.T
 K=np.block([[m,c],[c.T,D]]);return n,e,m,c,D,S,K,root,mu,V,a[-1],r,u,v,g
def dark_basis(mu,V,c):
 groups=np.split(np.arange(len(mu)),np.flatnonzero(np.diff(mu)>1e-9)+1);basis=[]
 for ids in groups:
  E=V[:,ids];Z=null_space(c.T@E,rcond=1e-9) if np.linalg.norm(c.T@E)>1e-10 else np.eye(len(ids))
  for q in (E@Z).T:basis.append((mu[ids[0]],q))
 return basis
maxerr=np.zeros(5);counts=[];cases=0;checks=0
for L in [2,3,4,5]:
 for kind in ['sibling','power','random','rewired']:
  n,e,m,c,D,S,K,R,mu,V,Lam,r,u,v,g=model(L,kind);dark=dark_basis(mu,V,c);counts.append((n,kind,len(dark)))
  if kind in ('sibling','power'):assert len(dark)==L
  for I in [.03,.3,3.,30.]:
   W=np.block([[R,np.zeros((n-1,e))],[np.zeros((e,n-1)),np.eye(e)/np.sqrt(I)]])
   Lmat=W@K@W;lam,Z=eigh(Lmat);assert lam.min()>0
   B=Z[n-1:]/np.sqrt(I)
   E0=B@B.T;E1=(B*lam)@B.T;Em=(B/lam)@B.T
   errs=[np.linalg.norm(E0-np.eye(e)/I)/np.linalg.norm(E0),np.linalg.norm(E1-D/I**2)/np.linalg.norm(E1),np.linalg.norm(Em-np.linalg.inv(S))/np.linalg.norm(Em)]
   z=.7+.23j;chi=(B/(lam-z))@B.T;direct=np.linalg.inv(D-I*z*np.eye(e)-c.T@np.linalg.solve(m-z*np.linalg.inv(m),c));errs.append(np.linalg.norm(chi-direct)/np.linalg.norm(direct))
   if dark:
    errs.append(max(np.linalg.norm(Lmat@np.r_[q,np.zeros(e)]-f*f*np.r_[q,np.zeros(e)]) for f,q in dark))
   else:errs.append(0.)
   maxerr=np.maximum(maxerr,errs);assert max(errs)<2e-8;cases+=1
   if kind=='sibling':
    mu0=Lam+.5;k=np.sqrt(2*.5/mu0);d=np.diag(D)[-2**(L-1):];tr=mu0**2+d/I;det=mu0**2*d/I*(1-k*k);disc=np.sqrt(tr*tr-4*det);hi=(tr+disc)/2;lo=det/hi
    expected=np.r_[lo,hi,[f*f for f,q in dark]];assert max(np.min(abs(lam-x)) for x in expected)<1e-10;checks+=1
    match=d/mu0**2;ratio=np.sqrt((1+k)/(1-k))
    for mult in [.1,1,10]:
     dd=d/(match*mult);tt=mu0**2+dd;de=mu0**2*dd*(1-k*k);hh=(tt+np.sqrt(tt*tt-4*de))/2;ll=de/hh;rr=np.sqrt(hh/ll);assert np.min(rr)>=ratio-1e-12
     if mult==1:assert np.max(abs(rr-ratio))<1e-12
    if I==.3:print('sibling',n,'dark',len(dark),'bright ratio minimum',ratio,'Lambda',Lam)
print('dark counts',counts);print('cases',cases,'bright analytic checks',checks,'max errors',maxerr)
~~~

## Physical discriminator and manager handoff

Measure reciprocal torque-angle matrix using small calibrated torque on each movable chord, and independently probe the wave field. Tune rotor inertia while holding couplings, equilibrium occupation and action fixed. A simple bright resonance must have a negative log-frequency slope exactly proportional to its total torque residue; a wave-only invariant resonance has zero rotor residue. Test three spectral moments against independent bare and static measurements. In symmetric tree, depth-radial modes are the only inertia-invariant modes; generic edge mismatch should introduce visibility and slope (finite controls only). At a leaf test avoided-crossing ratio versus independently calibrated coupling and inertia; symmetry-preserving generic power controls distinguish radial dark selection from arithmetic. Finite linewidth, rotor damping, action drift and nonlinear excitations require separate calibration; degeneracy needs matrix-valued residue. Not an independent generator of prime/zeta spectrum; ordinary symmetry explains invariant lines and independently adjustable physical parameters govern the bright ratios. Known linear-response ingredients; no literature priority claim or fundamental discovery. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic identities and local experiment, independent manager audit requested. No user-facing notification.

RESUME: P-M19 handoff fulfilled. Retire uniform inertia tuning and dark selection as a direct arithmetic generator in this model. Next distinct mechanism, if assigned: nonlinear redistribution of conserved action among spatial wave modes and moving geometry, deriving reciprocal forces and resonant selection independently before any logarithmic-spectrum comparison. Avoid repeating gap and dark-coverage sweeps. Preserve all previous evidence.

# PCE76 — mechanical transfer zeros, signed loss and inertial spectral weights
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite linear response stated below. P1/G1 OPEN. Manager audit requested via this note. Preflight: AGENTS a45bff80, BOARD through M80 (new handoff: inertia sensitivity), CONE_ENERGY.md 66f5f61a (earlier mixed Hessian already establishes generic mass derivative), PCE75 2459c99f at commit 4d8a2a3d7362a71559ac3c09bf10f8c94025c2bd, state 91e1c96f, log head 4fccb595, continuity 61459cfd, protocol beginning. Cathedral CI summary e65127c3 reports PASS at 1108a87, not certification of this new result. Checked dedicated listing and manager board for antiresonance/inverse susceptibility: M6 transverse susceptibility and prior scalar eliminated transitions distinct, no claim of exhaustive novelty. Existing generic derivative is not a new result; new observable is full mechanical drive/readout notch with pinned frequency and independently calibrated slope, plus its dissipation and local spectral-weight ledger in this native polarization model. Earlier full transcripts, all auxiliary records and CI replay unavailable/not reconciled. No old/protected files, gates, schedules or registry changed.

## Native equations and physical prediction
Use PCE75 linearization about aligned polarization, in units hbar=1, with L connected symmetric nonnegative graph Laplacian, K arbitrary nonnegative elastic Laplacian, M=diag(I_j)>0, a>0, g>0. Put O=L+2g Id, A=O^2, C=sqrt(2a)g O^(1/2), H=K+ga Id. In real normalized wave coordinate z and physical rotor coordinate q:
z''+A z-C q=0,
M q''+H q-C z=f.
The quadratic energy is E=(|z'|^2+q'^T M q'+z^T A z-2 z^T C q+q^T H q)/2, nonnegative by PCE75 Schur complement. Introduce independent linear mechanical velocity damping D>0 and wave damping gamma>=0 only as calibrated open-system probe/control, not an assertion of a microscopic dissipative theory. Add gamma z' and D q' respectively. Exact signed balance E'=f^T q'-gamma |z'|^2-q'^T D q'. For harmonic real drive Re(f exp(-i w t)), w>0, use complex amplitudes:
(A-w^2 Id-i w gamma Id)z=C q,
-C z+(H-w^2 M-i w D)q=f.
The block system is nonsingular on the positive real axis: imaginary part of its homogeneous quadratic form forces q=0, then C z=0, hence z=0. This also covers gamma=0; C invertible. The averaged input power is w Im(f^*q)/2 = w^2(gamma ||z||^2+q^*Dq)/2. No unphysical negative dissipation; sign convention exp(-iwt). This is steady-state response, not autonomous spontaneous spectral generation.

Let O v=w_j v with orthogonal eigenspace projector P_j; at w=w_j and gamma=0, wave equation gives P_j q=0 for *every* mechanical force. For f in range P_j the unique solution is q=0, z=-C^(-1)f. Conversely q=0 implies z in that eigenspace and f=-Cz, so kernel of the full mechanical susceptibility at w_j equals range P_j, including degeneracy. Away from every w_j the kernel is trivial. No condition that K and M commute with O. For real w det chi=det(A-w^2 Id)/det T, by complementary minors, where T is the above block system at gamma=0. Thus multiplicities of determinant zeros are exactly bare wave multiplicities; no cancellation with real poles in this damped case. Single-site scalar drive/readout need not exhibit a complete notch; full spatial response or matched profile is required.

For matched f in range P_j and delta=w^2-w_j^2 small, gamma small, analytic solution near (delta,gamma)=(0,0) and projection of wave equation give
P_j q=(delta+i w gamma) f/c_j^2+O((|delta|+gamma)^2),
c_j^2=2ag^2 w_j.
The slope of the projected displacement against squared-frequency detuning is real positive 1/c_j^2, independent of K,M,D. At exact w_j the matched mechanical displacement is O(gamma) and mechanical power O(gamma^2); total absorbed power is w_j^2 gamma ||f||^2/(2c_j^2)+O(gamma^2). Mechanical null motion therefore does not imply no wave excitation or no internal energy. Absolute response depends on normalized wave coordinate and calibrated force; units as in PCE75, angular displacement dimensionless, frequencies in reference clock units, D inertia/time and gamma inverse time when restoring units. Small amplitude is required for linearization. Mechanical damping removes real poles; no claim of exact zero for lossy wave sector, finite bandwidth, nonlinear probes or unmatched scalar readout.

## Inertia sensitivity as independent mechanical spectral residue
For gamma=D=0, B=diag(Id,M^(-1/2)) [[A,-C],[-C,H]] diag(Id,M^(-1/2)), eigenpairs (lambda_m,u_m) orthonormal, partition u_m=(u_z,u_r). Mechanical susceptibility as function s=w^2 is sum R_m/(lambda_m-s), R_m=M^(-1/2) u_r u_r^T M^(-1/2). The zero-mode residue is R_0=11^T/(I_tot+Na/(4g)) by PCE75. Sum R_m=M^(-1) by completeness. At simple positive eigenvalue, generalized eigenvalue derivative or differentiating B gives d log w_m/d log I_j=-(I_j/2)(R_m)_jj. In other words, the mechanical transfer residue directly measures the sensitivity to adding local inertia, not just a fitted mode label. At degeneracy use the compressed mass-perturbation matrix for directional derivatives, or sum of residues for unresolved multiplet; no individual branch derivative asserted at crossing. Exact per-site sum over positive modes of I_j(R_m)_jj is 1-I_j/(I_tot+Na/(4g)); uniform mass scaling yields total log-frequency slope -(N-I_tot/(I_tot+Na/(4g)))/2, excluding the zero-frequency branch. This is the local observable refinement of the old generic derivative, not a new spectral principle. First-polarization decoupled modes not included.

Discriminator: separately measure bare wave frequencies/standing profiles (e.g. clamp mechanical motion), inertia, drive, damping, then apply weak matched spatial torque. Change local rotor masses/springs without changing wave hopping. In a mechanically damped sample matched notches and their local detuning slopes remain fixed while natural frequencies shift; varying calibrated wave loss fills notch and changes loss from mechanical quadratic to total linear. Test spectral weight with local mass perturbation independently. In a multiport sample measure complex displacement and work, not just unsigned intensity. A notch feature can be stable without being a physical eigenmode or arithmetic frequency. Bare wave spectrum here is determined by L and g, not independently generated prime logs. This is a restricted model result, not new fundamental physics, not evidence of a critical-line law. Positive mechanical damping and loss separation are assumptions; prepare the aligned state, measure before other nonlinear effects. Realistic damping matrices or symmetry-breaking couplings can invalidate conclusions.

## Executed local certificate
Python/NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1, final exit 0. Three wave geometries (ring, inverse-square all-to-all, seeded random weighted ring plus dense couplings), three independent mechanical matrices/damping controls per geometry, four matched modes per system (degenerate ring eigenspaces allowed); 216 complex forced-response solves, 36 notch cases, undamped eigensystems and finite-difference mass derivative. Final assertions all passed. Max errors [matched displacement norm 7.27010358e-15, arbitrary projected norm 2.77904826e-15, scaled detuning slope 2.42453278e-08, refined wave-loss floor 6.16952233e-05, scaled power 2.81529020e-06, mechanical ratio deviation from four 1.12559591e-05, total ratio deviation from two 2.81790471e-06]. Max squared-frequency log derivative discrepancy 1.15451892e-08; local residue budget discrepancy 6.46149800e-14. Doubling mechanical mass while holding other parameters fixed produces maximum absolute fractional positive-frequency shifts of .28653716 to .29245826 across systems. All tested positive ordered frequencies nonincreasing. The exact notch is computed at separately generated wave eigenvalues, not located by a frequency sweep; no nonlinear dynamics or free spontaneous formation measured. Parameters, mode indices and damping were investigator-selected without fitting. No interval certificate, laboratory data or independent replay. Earlier run of the same response tests passed; expanded final script adds mass sensitivity tests. No user notification warranted.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh, solve
rng=np.random.default_rng(761205)
n=16; E=np.eye(n); g=.83; a=1.13
r=np.abs(np.arange(n)[:,None]-np.arange(n));r=np.minimum(r,n-r)
def lap(W): return np.diag(W.sum(1))-W
W0=(r==1).astype(float)
R=rng.uniform(.3,1.7,(n,n));R=(R+R.T)/2;np.fill_diagonal(R,0)
Ls=[lap(W0),lap(np.where(r>0,np.maximum(r,1)**-2.,0)),lap(R*W0+.08*R)]
rows=[]; nsolve=0; shifts=[]; sensitivities=[]
for L in Ls:
 O=L+2*g*E; lam,V=eigh(O); A=O@O; C=(V*(np.sqrt(2*a)*g*np.sqrt(lam)))@V.T
 for control in range(3):
  S=rng.uniform(.3,1.8,(n,n));S=(S+S.T)/2;np.fill_diagonal(S,0)
  K=lap(S*W0+.03*S)*(.3+control); M=np.diag(rng.uniform(.5,2,n)*(1+control)); D=np.diag(rng.uniform(.1,.6,n))
  H=K+g*a*E; mr=np.diag(1/np.sqrt(np.diag(M)))
  B=np.block([[A,-C@mr],[-mr@C,mr@H@mr]])
  B2=np.block([[A,-C@mr/np.sqrt(2)],[-mr@C/np.sqrt(2),mr@H@mr/2]])
  e,U=eigh(B);e2=eigh(B2,eigvals_only=True)
  local=U[n:,:]**2; j0=2; hmass=1e-5
  def pert(sign):
   t=np.ones(2*n);t[n+j0]=np.exp(-sign*hmass/2);return eigh(t[:,None]*B*t[None,:],eigvals_only=True)
  ep,em=pert(1),pert(-1); gap=np.minimum(np.r_[np.inf,np.diff(e)],np.r_[np.diff(e),np.inf]); good=(gap>1e-3*e)&(e>1e-9)
  derr=np.max(abs((np.log(ep[good])-np.log(em[good]))/(2*hmass)+local[j0,good]),initial=0)
  budget=np.max(abs(local[:,1:].sum(1)-(1-np.diag(M)/(np.trace(M)+n*a/(4*g)))))
  assert derr<2e-5 and budget<1e-10
  sensitivities.append((derr,budget))
  assert abs(e[0])<1e-10 and e[1]>0 and np.all(e2[1:]<=e[1:]+1e-10)
  shifts.append(np.max(abs(np.sqrt(e2[1:]/e[1:])-1)))
  def resp(w,f,gw=0):
   global nsolve
   nsolve+=1
   T=np.block([[A-(w*w+1j*w*gw)*E,-C],[-C,H-w*w*M-1j*w*D]])
   z,q=np.split(solve(T,np.r_[np.zeros(n),f]),2)
   power=.5*w*np.imag(np.vdot(f,q)); loss=.5*w*w*(gw*np.vdot(z,z).real+np.vdot(q,D@q).real)
   assert abs(power-loss)<2e-9*max(1,abs(loss))
   return z,q,power,loss
  for j in [0,3,9,15]:
   w=lam[j]; mask=abs(lam-w)<1e-9;P=V[:,mask]@V[:,mask].T; f=V[:,j]; c2=2*a*g*g*w
   z,q,_,_=resp(w,f); exact=np.linalg.norm(q); assert exact<1e-9
   arbitrary=rng.normal(size=n);arbitrary/=np.linalg.norm(arbitrary)
   _,qa,_,_=resp(w,arbitrary); projected=np.linalg.norm(P@qa);assert projected<1e-9
   h=1e-5; _,qp,_,_=resp(np.sqrt(w*w+h),f);_,qm,_,_=resp(np.sqrt(w*w-h),f)
   slope=np.linalg.norm(P@(qp-qm)/(2*h)-f/c2)*c2;assert slope<2e-5
   gw=1e-6; _,qd,powd,_=resp(w,f,gw);_,qd2,powd2,_=resp(w,f,gw/2)
   floor=np.linalg.norm(P@qd/(1j*w*gw)-f/c2)*c2
   floor2=np.linalg.norm(P@qd2/(1j*w*gw/2)-f/c2)*c2
   assert floor2<.001 and floor2<.6*floor
   lossratio=abs(powd/(.5*w*w*gw/c2)-1);assert lossratio<.001
   ratio=np.vdot(qd,D@qd).real/np.vdot(qd2,D@qd2).real
   assert abs(ratio-4)<.01
   rows.append([exact,projected,slope,floor2,lossratio,abs(ratio-4),abs(powd/powd2-2)])
print('systems',len(shifts),'notches',len(rows),'complex solves',nsolve)
print('max errors [notch, projected, slope, damping floor, power, mech ratio, total ratio]',np.max(rows,axis=0))
print('max sensitivity/budget error',np.max(sensitivities,axis=0))
print('max fractional frequency shifts under doubled inertia',min(shifts),max(shifts))
~~~

RESUME HERE: mixed-mode observable handoff fulfilled; do not repeat generic inertia derivatives or notch sweeps. Next use a physical local excitation/readout with no prepared matched mode and derive transport of signed energy in heterogeneous material, or follow new manager handoff. Specifically test whether unprepared local port response can separate geometry-dependent bare-wave spectral fingerprints from probe-induced zeros, with matched disorder and power-law controls; no fitting to zeta. No broad falsification or discovery of RH-specific physics.
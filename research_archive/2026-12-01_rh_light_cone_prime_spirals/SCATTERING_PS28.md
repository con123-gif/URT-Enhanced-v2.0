# PS28 — 2026-12-03: positive-energy oscillator bank reproduces absolute scattering phase and total interior intensity

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite one-port realization and truncation estimate; P1 OPEN. Manager audit requested. Root AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD through P-M32, SCATTERING.md S1–S2, PS14, PS25, PS27 retrieved. PS25 only matched relative multiport phases, PS27 showed material sensitivity; this run tests whether even calibrated absolute phase plus total interior intensity uniquely identifies an arithmetic geometry. The all-pass filter factors in S1–S2 are not used: the oscillator coefficients come from spatial stiffness and mass matrices, not zeros or zeta fits. This is distinct from M32's log propagation and proposed massive Rindler model, and from PS23–24 rotor experiments; selected this direction under the latest user directive rather than repeat the older frozen-cavity torque assignment. Prior full transcripts, unrelated Cathedral state files, and all other specialist records were not exhaustively recovered. No old project files, board, gates, workflows or schedule changes. No literature priority claim for classical modal condensation, e.g. Craig–Bampton (1968), doi:10.2514/3.2874; our calculation below uses a mass-orthogonal coordinate and explicitly bounds the observable error after passive truncation.

## Exact physical model and discrimination limit

Use a finite real symmetric scalar wave discretization with one boundary displacement U coupled to the constant angular mode of a semi-infinite hyperbolic cusp. Dimensionless radius r=log(y/Y)>=0, transformed displacement f with physical field (y/Y)^(1/2) f. Lead energy is c/2 integral_0^infty [f_t^2+(f_r+f/2)^2] dr, c=a/Y>0, with physical time t_phys=ell*t/c_wave. This is a positive energy form in the actual radial lead variable, not a freely chosen negative boundary spring. Its bulk dispersion is omega^2=E=k^2+1/4 and its boundary traction includes the 1/2 term. The finite core energy is (dot x^T M dot x+x^T K x)/2, with M positive definite, K nonnegative and K_ii positive definite when the port is fixed. These forms give a lossless reciprocal wave system. The outgoing reflection R, with exp(+i omega t) and incoming e^(ikr), is (ikc-D)/(D+ikc), where D is the scalar core dynamic stiffness minus c/2, as in PS14. This uses a single exterior angular mode; in this run higher trace modes are set to zero at finite Y, not eliminated with their exact DtN.

Partition coordinates into interior i and port b. Use x=(z,0)+v U where v=(-M_ii^(-1) M_ib,1). Then kinetic energy is block diagonal. Expand z in the generalized Dirichlet eigenbasis Q^T M_ii Q=I, Q^T K_ii Q=diag(lambda_j)>0. Define m=v^T M v>0, a0=v^T K v, g=Q^T (K v)_i, kappa=a0-sum_j g_j^2/lambda_j>=0 (Schur complement of the elastic form). Exact positive-energy realization:

  H_core = (m dot U^2 + sum_j dot q_j^2 + kappa U^2
            + sum_j lambda_j (q_j+g_j U/lambda_j)^2)/2.

Each oscillator is coupled only to the common boundary coordinate through a passive elastic element/lever. Parameters are fixed by the original spatial operator; they are not an autonomous generation of arithmetic. A physical realization requires ideal signed lever ratios, masses and linear springs, or an equivalent reciprocal circuit. Physical eigenfrequencies of the fixed-boundary internal oscillators are c_wave sqrt(lambda_j)/ell; no frequency is adjusted to a zeta zero. The frequency-domain equations give q_j=-g_j U/(lambda_j-E), so

  D(E)=a0-E m-sum_j g_j^2/(lambda_j-E)-c/2.

This matches the original core's Schur complement for every regular real k, and, by the exact coordinate transformation, the same driven linear response wherever defined, including the same total core kinetic mass intensity

  I=|U|^2 [m+sum_j g_j^2/(lambda_j-E)^2], U=1+R.

Removable singularities at decoupled modes are handled by taking the scattering limit; arbitrary unexcited dark-mode initial data are not identified from scattering. Equal reflection includes absolute phase and all coherent multi-tone reflection measurements, with the same physical lead and reference plane. Equal total interior mass intensity also follows; local spatial intensities and independent local perturbation responses need not match under a different physical identification of the oscillator coordinates. Thus finite one-port scattering plus integrated intensity cannot determine whether waves occupy an extended hyperbolic geometry or a lumped bank with no such spatial geometry. This strengthens the narrower PS25 relative-phase nonidentifiability result, but does NOT establish exact equality to continuum modular scattering with a finite bank or show that an uncalibrated network produces the arithmetic pattern.

## Positive truncation and uniform finite-band error

Order lambda_j increasingly. Let w_j=g_j^2/lambda_j^2 and keep the first J oscillators, adding sum_{j>J} w_j to boundary mass and keeping the same kappa. This is an independently realizable positive-energy reduced bank, not a complex fitted transfer function. The expansion 1/(lambda-E)=1/lambda+E/lambda^2+E^2/[lambda^2(lambda-E)] gives

  D_J(E)=kappa-E(m+sum_all w)-E^2 sum_{j<=J} w_j/(lambda_j-E)-c/2,
  D-D_J=-E^2 sum_{j>J} w_j/(lambda_j-E).

For E<lambda_{J+1}, the tail sign is fixed and |D-D_J|<= E^2 sum_tail w/(lambda_{J+1}-E). For real D, D_J and k>0,
|R(D)-R(D_J)| = 2kc |D-D_J|/(|D+ikc||D_J+ikc|) <= 2|D-D_J|/(kc).
Consequently the uniform finite-band error is bounded by the supremum of min(2,2 E^2 sum_tail w/[kc(lambda_{J+1}-E)]) over that band. For k>0 bounded away from zero this bound stays finite even near retained scattering poles, interpreted by continuous limits. This is an analytic bound for exact finite matrices and exact eigenpairs; numerical values below are floating evaluations, not interval-certified. It is not a bound on omitted continuum or angular modes. A small reflection error also bounds coherent finite-band output in L2 by the same supremum times input L2 in flux-normalized amplitudes. No assertion about pulse front or out-of-band response follows.

## Executed numerical experiment

Local Python NumPy/SciPy/mpmath, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python /tmp/ps28.py, exit 0. 5 physical cores: unmodified Hecke q=3,5,7, plus q=3 with independently specified positive collar power-law and seeded smooth random density. Same lead at Y=w*2; piecewise linear triangles, all nonconstant top modes suppressed. N=12 and 24, ny=2N, interior counts 312,1200. 257 frequencies k=.5..5 per setting, 2570 direct sparse complex wave solves and corresponding full oscillator predictions; four passive truncations per setting (8,16,32,64 modes). No zeta inputs to the assembly, eigensolver or oscillator parameters; mpmath zeta is used only afterward as modular benchmark. Profiles are selected controls, not inferred constants or pure arithmeticity interventions. Random coefficients [.33779932,.10034626,-.31366840], seed 20261203. The exact constant-displacement elastic null vector gives kappa=0; numerical Schur residual <=6.445e-12. No numerical clipping of an unknown negative stiffness.

Across all 10 settings max full-bank complex reflection discrepancy 3.394e-11, max normalized integrated mass intensity discrepancy 1.098e-11, max direct unit modulus defect 1.777e-15; all sparse residuals within assertion 1e-8. Unit modulus is imposed by the conservative discretization, not independent convergence evidence. Reduced errors satisfy the analytic bound at every sampled frequency, and each reduced response is unit modulus to 3.34e-16. At N24, max complex reflection errors J=8,16,32,64 followed by the J64 maximum evaluated analytic bound:
- q3 base: .00849769, .00243425, .000751804, .000240328; bound .000854652.
- q5 base: .0713850, .0162166, .00497093, .00137399; bound .00361145.
- q7 base: .1116213, .0234025, .00646524, .00183452; bound .00521319.
- q3 power: .00858104, .00256937, .000710200, .000220757; bound .000947965.
- q3 random: .00851429, .00242329, .000744771, .000236575; bound .000852509.

Mesh refinement N12->24 complex reflection RMS difference: q3 .00187549, q5 .0261606, q7 .181855, power .00323917, random .00195361. q3 N24 RMS discrepancy to the exact modular reflection .000631050 (physical reference gamma factor included). The finite core is not a high-precision continuum computation, especially q7; the bank matches the same finite model, not the exact hyperbolic continuum. The exact algebraic reduction is independent of mesh error. No interval arithmetic, laboratory validation, full multimode DtN, direct time-domain mechanical simulation, or CI run. No new arithmetic physics.

Physical prediction: build a lossless single-channel radial lead connected alternatively to a scalar wave cavity and a positive spring/lever bank calibrated by its fixed-interface mode data, not by zeta peaks. Measure reflected complex phase with a common reference, and independently measure total stored core mass intensity. Full bank equality is exact within the model; a reduced bank has a precomputed band error. Vary a local material patch and measure the PS27 susceptibility at multiple locations to seek discrimination; the equality does not constrain the spatial map. Finite losses, unmodeled higher modes and nonideal lever compliance have to be independently measured. This is a known class of modal reduction used as an identifiability control, not a universal no-go for independent arithmetic generation. It shows why detecting the correct phase and integrated intensity in a finite band would not by itself establish a new fundamental law. No routine notification warranted.

## Executed reproduction
~~~python
import numpy as np
from scipy.sparse import coo_matrix,csc_matrix
from scipy.sparse.linalg import spsolve
from scipy.linalg import eigh,solve
from scipy.special import loggamma
import mpmath as mp
rng=np.random.default_rng(20261203)
abc=rng.uniform(-.5,.5,3)
ks=np.linspace(.5,5,257)

def model(q,N,H,profile):
 w=2*np.cos(np.pi/q); a=w/2; Y=w*H; c=a/Y; nx=N; ny=2*N
 x=np.linspace(0,a,nx+1); y0=np.sqrt(1-x*x); y=y0[None,:]+np.linspace(0,1,ny+1)[:,None]*(Y-y0)[None,:]
 pts=np.c_[np.tile(x,ny+1),y.ravel()]; ix=(np.arange(ny)[:,None]*(nx+1)+np.arange(nx)).ravel()
 tri=np.r_[np.c_[ix,ix+1,ix+nx+2],np.c_[ix,ix+nx+2,ix+nx+1]]
 P=pts[tri]; jac=np.stack((P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=-1); area=np.linalg.det(jac)/2
 grad=np.einsum('ij,tjk->tik',np.array([[-1,-1],[1,0],[0,1]]),np.linalg.inv(jac)); K=area[:,None,None]*np.einsum('tik,tjk->tij',grad,grad)
 b=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
 xx=P[:,:,0]@b.T; yy=P[:,:,1]@b.T; z=xx/a
 env=np.maximum(0,1-((yy/w-.82)/.28)**2)**2
 density={'base':np.ones_like(yy),'power':1+env*(yy/w)**1.5,'random':np.exp(env*(abc[0]*np.cos(2*np.pi*z)+abc[1]*np.sin(2*np.pi*z)+abc[2]*np.cos(4*np.pi*z)))}[profile]
 M=area[:,None,None]/3*np.einsum('ai,ta,aj->tij',b,density/yy**2,b)
 rows=np.repeat(tri,3,axis=1).ravel(); cols=np.tile(tri,(1,3)).ravel(); n=len(pts); ni=n-nx-1
 # Constant trace only; all nonconstant top modes omitted.
 ids=np.minimum(np.arange(n),ni); rows=ids[rows];cols=ids[cols]
 def mat(v):return coo_matrix((v.ravel(),(rows,cols)),shape=(ni+1,ni+1)).tocsc()
 return mat(K),mat(M),c,Y

def reflection(D,k,c):return (1j*k*c-D)/(D+1j*k*c)

def run(q,N,H,profile):
 K,M,c,Y=model(q,N,H,profile);Kd=K.toarray();Md=M.toarray();A=Kd[:-1,:-1];B=Md[:-1,:-1]
 mu=solve(B,Md[:-1,-1],assume_a='pos'); v=np.r_[-mu,1.];m=v@Md@v;g0=(Kd@v)[:-1];a=v@Kd@v
 lam,Q=eigh(A,B,check_finite=False);g=Q.T@g0;w=g*g/lam**2
 # Static elastic energy evaluated directly using constant displacement (natural sides).
 # It is exactly zero for this gradient-only FEM, independent of density.
 kap=0.;schur=a-np.sum(g*g/lam);assert abs(schur)<1e-8 and m>0 and lam[0]>0
 full=[];modal=[];energy=[];maxbound={j:0. for j in [8,16,32,64]};errs={j:0. for j in maxbound};uerrs={j:0. for j in maxbound};eerrs={j:0. for j in maxbound}
 source=np.zeros(K.shape[0],complex);port=source.copy();port[-1]=1;Bport=csc_matrix(([1.],([len(port)-1],[len(port)-1])),shape=K.shape)
 for k in ks:
  E=.25+k*k;source[-1]=2j*k*c;C=K-E*M+(1j*k*c-c/2)*Bport;u=spsolve(C,source);R=u[-1]-1
  d=kap-E*(m+sum(w))-E*E*np.sum(w/(lam-E))-c/2
  r=reflection(d,k,c);full.append(R);modal.append(r)
  stored=np.vdot(u,M@u).real; Is=abs(1+r)**2*(m+np.sum(g*g/(lam-E)**2));energy.append(abs(Is-stored)/(1+stored))
  for j in maxbound:
   assert lam[j]>E
   # omitted static and first-order dynamic response included in positive effective mass
   dm=kap-E*(m+sum(w))-E*E*np.sum(w[:j]/(lam[:j]-E))-c/2
   rm=reflection(dm,k,c);err=abs(rm-R);bound=2*E*E*sum(w[j:])/(k*c*(lam[j]-E));errs[j]=max(errs[j],err);maxbound[j]=max(maxbound[j],min(2.,bound));uerrs[j]=max(uerrs[j],abs(abs(rm)-1))
   eerrs[j]=max(eerrs[j],abs(rm-r)-bound)
  assert np.linalg.norm(C@u-source)/(1+np.linalg.norm(source))<1e-8
 full=np.array(full);modal=np.array(modal);exact=np.max(abs(modal-full));assert exact<2e-8 and max(energy)<2e-7 and max(eerrs.values())<1e-10
 print(q,N,H,profile,'DOF',len(lam),'static',schur,'mass',m,'exact',exact,'intensity',max(energy),'unit',max(abs(abs(full)-1)),flush=True)
 print('cutoffs',[(j,lam[j],errs[j],maxbound[j],uerrs[j]) for j in maxbound],flush=True)
 return full,Y
if __name__=='__main__':
 print('random coefficients',abc,flush=True)
 z=np.array([complex(mp.zeta(1+2j*k)) for k in ks]);
 for q,profile in [(3,'base'),(5,'base'),(7,'base'),(3,'power'),(3,'random')]:
  R0,Y0=run(q,12,2.,profile);R,Y=run(q,24,2.,profile);print('refinement RMS',np.sqrt(np.mean(abs(R-R0)**2)),flush=True)
  if q==3 and profile=='base':
   G=np.exp(-2j*(ks*np.log(Y/np.pi)+loggamma(.5+1j*ks).imag));print('modular RMS',np.sqrt(np.mean(abs(R-G*np.conj(z)/z)**2)),flush=True)
~~~

RESUME HERE: retire one-port finite-band phase and integrated intensity as unique geometry diagnostics. Manager please audit exact positivity, lead boundary term and finite-band bound independently; no edits to board. P1 OPEN. Next investigate a truly independent spatially resolved observable (local perturbation cross-susceptibility or a joint propagation measurement), rather than further single-port transfer fits. A matched bank is calibrated; autonomous selection of its coefficients remains unpaid.

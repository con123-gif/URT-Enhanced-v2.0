# PS27 — 2026-12-03: reference-plane invariant scattering susceptibility to a local conservative perturbation

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the parameter derivative identity; OPEN for continuum certification and P1. Manager audit requested. Preflight: AGENTS.md (8db0201d), docs/CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (547561101f5d4c1a2ae3a5eb474734bf2227bab6), PS12 (346971b2), PS13 (654c8930), PS14 (2a4ccf26), PS15 (commit 8c0fb80a), PS25 (b122619b), PS26 (commit 79b46fc9). PS13 already applied numerical gamma de-embedding to the nonarithmetic geometry; merely repeating it with the PS26 analytic calibration would not be new. PS14 established a frequency derivative/stored intensity identity. This run instead derives and measures an independently applied positive material-potential derivative, and a three-tone reference-plane-invariant physical observable. Board M31 retains older cavity torque assignment; selected this arithmetic-sensitive perturbation experiment to avoid PS23–24 repetition under the latest user directive. Full historical transcripts, old Cathedral logs and all unrelated specialist notes not exhaustively retrieved. No old files, physical gates, workflows or schedules modified. No priority claim for general scattering variational identities.

## Physical model and exact response

Use PS15 even Neumann Hecke reflection triangle with w=2 cos(pi/q), a=w/2, 0<=x<=a, sqrt(1-x^2)<=y, q=3,5,7. q=3 modular; q=5,7 nonarithmetic. Scalar wave dynamics u_tt=Delta_g u - lambda V u, t=c_wave t_phys/ell, curvature -1/ell^2, lambda>=0 and bounded real V>=0 supported below the reference cusp y=Y=wH. Physical potential is (c_wave/ell)^2 lambda V in the wave equation. Fixed lambda yields exactly conserved nonnegative energy, integral of (u_t^2+|grad_g u|^2+lambda V u^2)/2. Different settings are separate static scattering experiments, NOT an assumption that time-varying actuator work vanishes. Exterior dispersion remains omega^2=k^2+1/4 with physical angular frequency c_wave omega/ell. Compactly supported perturbations leave the cusp continuous threshold unchanged (relative compactness); discrete eigenvalues may change.

At fixed k>0 with time convention exp(+i omega t), incoming amplitude 1 at Y, reflected amplitude R. Let c=a/Y, U=1+R. Exact evanescent exterior boundary form as in PS15, constant trace coefficient U. In the finite real symmetric reduced problem write C_lambda=K-(1/4+k^2)M-DtN_real+lambda B with B the mass form weighted by V. For real unit constant trace v satisfying the homogeneous interior equation, D=v^T C_lambda v. Then U=2ikc/(D+ikc), R=(ikc-D)/(D+ikc). At regular Schur points, stationarity gives D_lambda=v^T B v, and direct differentiation gives

    partial_lambda arg R = 2 k c D_lambda/(D^2+(kc)^2)
                           = (u^* B u)/(2 k c) >= 0.

Here u=Uv is the unit-incident complex solution. The same expression in the continuum is integral V |u|^2 dvol_g /(2kc), by Green identity (regular scattering solution and differentiability required). It is not the frequency derivative in PS14, and it contains no boundary interference term because k and the exterior DtN are held fixed. With our exp(+i omega t) convention the sign is positive. Direct complex system avoids numerical singularities of the Schur elimination; the identity extends through regular points where the Schur representation is singular. No claim at an embedded eigenvalue without limiting absorption analysis. Strict positivity where the scattering solution does not vanish on the nonzero perturbation support. This is generic, not a zeta-specific signature. Energy conservation, the local curvature and the critical threshold cannot pin the phase against such perturbations.

A linear reference-plane translation multiplies R(k) by exp(-2ik d) (d dimensionless logarithmic radial displacement). Receiver phase offset also multiplies it by a constant phase. For equally spaced tones k-h,k,k+h, define C(k;h)=R(k+h) R(k-h)/R(k)^2. This exactly cancels either ambiguity, without unwrapping. Physically use two complex adjacent-tone beats then divide their unit phases; equal flux, common coherent oscillator and independently measured dispersion required. Physical tones have unequal omega steps because the common grid is in k. Apply the PS26 independently calibrated two-wall reference to each tone, F=R/G_Y with G_Y=Y^(-2ik) G(k). The calibrated C_F for unperturbed modular geometry is the second phase difference of conj(zeta(1+2ik))/zeta(1+2ik), not an independently generated zeta input. For nonarithmetic geometry this is simply a calibrated experimental observable. Under the positive local perturbation the three-tone quotient

    C_F(lambda)/C_F(0) = C_R(lambda)/C_R(0)

cancels the entire receiver reference (including the gamma phase). The derivative of its argument is S(k+h)+S(k-h)-2S(k), S=integral V|u|^2/(2kc). Thus a local positive potential can alter phase structure surviving even absolute-reference calibration and shift cancellation. There is no general positivity of this second difference. Fixed positive energy alone cannot enforce phase rigidity. This tests robustness of the proposed diagnostic, not RH, and the perturbation changes the field operator rather than the metric. It does not establish that nonarithmetic systems can exactly reproduce the zeta phase globally.

## Executed finite-model test

Local Python SciPy/NumPy/mpmath; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python /tmp/ps27.py, exit 0. Straight P1 spatial meshes and exact cosine modal boundary approximation from PS15; J=4, 128-point quadrature. 18 equally spaced k=.75..5; 3 q; 3 mesh/height settings (N,H)=(24,1.25),(40,1.25),(40,1.5); 1 baseline and 9 perturbed solves per sample (three V at lambda=.2 and .2 +/- .0001), total 1620 complex spatial solves. No prime/zeta inputs to matrix assembly, potential, or drive. The benchmark alone uses mpmath zeta. The PS26 physical walls were not rerun; their calibrated phase identity is used for the baseline reference, and the perturbation ratio is exactly independent of them. Chosen positive profiles are common collar envelope E=max(0,1-((y/w-.82)/.28)^2)^2, E(.2+(x/a)^4), and E exp(A cos(2pi x/a)+B sin(2pi x/a)+C cos(4pi x/a)), seeded coefficients [.33779932,.10034626,-.3136684]. They are deliberately selected controls, not constants inferred from nature. Support y/w<1.1 is below all reference heights; changing H does not change the material profile. q geometries differ in area/cone angles and amount of collar support: comparison is not a pure arithmeticity intervention or matched perturbation norm.

Maximum normalized difference between analytic S and centered phase derivative 2.046e-9 (normalization 1+|S|); max unitary residual 1.555e-15; max relative linear residual 1.085e-13; arbitrary reference shift d=.71 changes C by <=1.160e-15. Unit modulus is enforced by the conservative system, not independent convergence evidence. S strictly positive for every sampled model/setting.

At N40,H1.25, RMS complex change |C_R(lambda)/C_R(0)-1| across k centers for the three profiles:
- q3: .0001450031, .0000880421, .0001527825
- q5: .00563435, .00152900, .00637948
- q7: .02954590, .01290165, .03620663.
Corresponding changes on mesh refinement N24->40 (RMS complex differences, not certified errors):
- q3: 9.0024e-8, 6.8233e-8, 9.8095e-8
- q5: 2.1955e-5, 5.4747e-6, 2.5489e-5
- q7: .00527423, .00207315, .00660918.
At N40 changing H1.25->1.5 gives RMS differences:
- q3: 1.4677e-9, 1.1415e-9, 1.5484e-9
- q5: 6.6242e-7, 1.8717e-7, 7.9661e-7
- q7: .00071606, .00028787, .00089345.
The q7 result is only qualitative; narrow resonance and spatial/height resolution remain significant. Baseline C_F RMS against exact modular C: q3 3.6150e-6, q5 .13099367, q7 .44038560. After potential for q3 .0001460390,.0000892768,.0001538373, clearly larger than baseline finite error; q5 .12884702,.13068634,.12851031; q7 .45879592,.44899208,.46338523 (not converged). This is a reproducible finite diagnostic of material sensitivity including in modular geometry. At H1.25,N40, S ranges over three profiles: q3 .0144944.. .0728930; q5 .0216839.. .4442581; q7 .0124916.. .4366367. No interval bounds, lab or CI run; k bandwidth 4.25 insufficient to resolve neighboring prime-power length peaks. No claim of length-comb detection or generic universality.

Physical prediction: use an independently calibrated, static, positive index/mass perturbation in a scalar wave analogue, drive three coherent tones at omega_phys=(c_wave/ell)sqrt(1/4+k^2), measure complex reflected beat phases and perturbation-weighted internal intensity separately, compare the signed derivative to the predicted positive S and second difference. Need a genuine positive mass term (not frequency-dependent index unless calibrated to equivalent operator), independently measured amplitude normalization and dispersion, low loss, higher cusp mode suppression, common oscillator, matched perturbation shape across repeats. Changing the reference plane should not change the phase ratio. The modular signal is not protected against this perturbation even though energy and cusp threshold remain. No autonomous arithmetic selection, no new fundamental physical law, no decisive broader falsification.

## Reproduction (executed)
~~~python
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
from scipy.special import roots_legendre,loggamma
import mpmath as mp
abc=np.random.default_rng(20261203).uniform(-.5,.5,3)
ks=np.linspace(.75,5,18)
def model(q,N,H,J=4):
 w=2*np.cos(np.pi/q); Y=w*H; a=w/2; c=a/Y; nx=N; ny=2*N
 x=np.linspace(0,a,nx+1); y0=np.sqrt(1-x*x); y=y0[None,:]+np.linspace(0,1,ny+1)[:,None]*(Y-y0)[None,:]
 pts=np.c_[np.tile(x,ny+1),y.ravel()]; ix=(np.arange(ny)[:,None]*(nx+1)+np.arange(nx)).ravel()
 tri=np.r_[np.c_[ix,ix+1,ix+nx+2],np.c_[ix,ix+nx+2,ix+nx+1]]
 P=pts[tri]; jac=np.stack((P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=-1); area=np.linalg.det(jac)/2
 grad=np.einsum('ij,tjk->tik',np.array([[-1,-1],[1,0],[0,1]]),np.linalg.inv(jac)); K=area[:,None,None]*np.einsum('tik,tjk->tij',grad,grad)
 b=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
 xx=P[:,:,0]@b.T; yy=P[:,:,1]@b.T; z=xx/a
 env=np.maximum(0,1-((yy/w-.82)/.28)**2)**2
 profiles=[env,env*(.2+z**4),env*np.exp(abc[0]*np.cos(2*np.pi*z)+abc[1]*np.sin(2*np.pi*z)+abc[2]*np.cos(4*np.pi*z))]
 rows=np.repeat(tri,3,axis=1).ravel(); cols=np.tile(tri,(1,3)).ravel(); n=len(pts); ni=n-nx-1
 V=np.c_[np.cos(np.pi*np.arange(nx+1)[:,None]*np.arange(1,J+1)[None,:]/nx),np.ones(nx+1)]
 T=coo_matrix((np.r_[np.ones(ni),V.ravel()],(np.r_[np.arange(ni),np.repeat(np.arange(ni,n),J+1)],np.r_[np.arange(ni),np.tile(np.arange(ni,ni+J+1),nx+1)])),shape=(n,ni+J+1)).tocsc()
 def mat(v):
  A=coo_matrix((v.ravel(),(rows,cols)),shape=(n,n)).tocsc(); return (T.T@A@T).tocsc()
 def mass(p):return mat(area[:,None,None]/3*np.einsum('ai,ta,aj->tij',b,p/yy**2,b))
 K=mat(K); M=mass(np.ones_like(yy)); B=[mass(p) for p in profiles]
 u,wt=roots_legendre(128); t=(u+1)*2.5; wt=wt*2.5; ch=np.cosh(t); zz=2*np.pi*np.arange(1,J+1)*H; F=np.exp(-zz[:,None]*(ch-1))*wt; F1=F*ch
 src=np.zeros(ni+J+1,dtype=complex)
 def solve(k):
  cc=np.cos(k*t); d=.5-zz*(F1@cc)/(F@cc); diag=np.r_[np.zeros(ni),c/2*d,c*(.5-1j*k)]
  C=K-(.25+k*k)*M-diags(diag,format='csc'); src[-1]=2j*k*c
  def run(i,lam):
   A=C+lam*B[i]; U=spsolve(A,src); R=U[-1]-1; S=np.vdot(U,B[i]@U).real/(2*k*c); e=np.linalg.norm(A@U-src)/(1+np.linalg.norm(src)); return R,S,e
  return run
 return solve
def gamma(k,Y):return np.exp(-2j*(k*np.log(Y/np.pi)+loggamma(.5+1j*k).imag))
def curvature(R):return R[2:]*R[:-2]/R[1:-1]**2
def rms(a,axis=None):return np.sqrt(np.mean(abs(a)**2,axis=axis))
def run(q,N,H):
 s=model(q,N,H); r0=[]; rr=[]; ss=[]; err=unit=res=0.
 for k in ks:
  solve=s(k); R0,S0,e=solve(0,0.);r0.append(R0);r=[];a=[]
  for i in range(3):
   R,S,e=solve(i,.2); Rp,_,ep=solve(i,.2001); Rm,_,em=solve(i,.1999);fd=np.angle(Rp/Rm)/.0002
   err=max(err,abs(fd-S)/(1+abs(S)));unit=max(unit,abs(abs(R)-1),abs(abs(Rp)-1),abs(abs(Rm)-1));res=max(res,e,ep,em);r.append(R);a.append(S)
  rr.append(r);ss.append(a)
 r0=np.array(r0);rr=np.array(rr).T;ss=np.array(ss).T;Y=2*np.cos(np.pi/q)*H;G=gamma(ks,Y);C=curvature(r0/G)
 dC=np.array([curvature(r/r0) for r in rr]);dS=np.diff(ss,n=2,axis=1);inv=np.max(abs(curvature(r0/G*np.exp(-2j*ks*.71))-C))
 print('q,N,H',q,N,H,'FD',err,'unit',unit,'res',res,'shift',inv,flush=True)
 print('suscept range',np.min(ss,axis=1),np.max(ss,axis=1),'curv RMS',rms(dC-1,1),'d2S RMS',rms(dS,1),flush=True)
 assert err<2e-4 and unit<1e-9 and res<1e-8 and inv<1e-12 and np.min(ss)>0
 return C,dC,ss,r0
if __name__=='__main__':
 print('random coefficients',abc,flush=True);results={}
 for q in (3,5,7):
  for N,H in ((24,1.25),(40,1.25),(40,1.5)):
   results[q,N,H]=run(q,N,H)
  a,b,d=[results[q,N,H] for N,H in ((24,1.25),(40,1.25),(40,1.5))]
  print('refinement q',q,'base curvature rms',rms(a[0]-b[0]),'perturb curvature rms',rms(a[1]-b[1],1),'height rms base',rms(b[0]-d[0]),'height rms pert',rms(b[1]-d[1],1),flush=True)
 z=np.array([complex(mp.zeta(1+2j*k)) for k in ks]); exact=curvature(np.conj(z)/z)
 for q in (3,5,7):
  b=results[q,40,1.25];print('benchmark q',q,'baseline rms to modular',rms(b[0]-exact),'perturbed RMS to modular',rms(b[0][None,:]*b[1]-exact,1),flush=True)
~~~

RESUME HERE: exact material response and reference-invariant diagnostic, not new arithmetic physics. Manager please audit derivative sign, compact-support assumption and nonuniform mesh caveat; board unchanged. Next target: genuinely physical generation of an arithmetic-sensitive propagation observable, not another generic perturbation sweep. If testing an independently motivated scale composition mechanism, coordinate with manager M31 to avoid duplicating product-spectrum/dilation assignments. P1 remains OPEN. No routine notification warranted.

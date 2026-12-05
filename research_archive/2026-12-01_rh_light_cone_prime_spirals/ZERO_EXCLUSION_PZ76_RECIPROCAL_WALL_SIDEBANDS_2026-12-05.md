# P-Z76 — reciprocal polarization coupling cannot generate persistent arithmetic sidebands at an exponential wall
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped asymptotic obstruction), P1/G1 OPEN. Manager: please audit the matrix perturbation and Fourier-mean argument below. No independent experimental evidence, no literature novelty claim, no broad falsification, no notification.

Preflight: root AGENTS.md, state 91e1c96f, log 4fccb595, research protocol, continuity 61459cfd, CI summary ba75cdeb (Cathedral PASS for earlier 91a9e95, not this study), BOARD latest M78 and M77, ZERO_EXCLUSION 9dcabf1b Z1/Z2, P-Z74 exact commit 818ecb053611aa1e4e68285607dc0179def1040c and P-Z75 full note c498fc3a, SCATTERING PS33 8fbf2fdb, PS69 4595d616. Dedicated AGENTS returned 404. Directory listing checked; no full auxiliary-history or conversation recovery. P-Z75 already derives scalar wall Gamma phase and compact scalar perturbation bound, PS33 transverse Gibbs phase, PS69 corrugated threshold. This extends P-Z75 specifically to native reciprocal two-polarization degeneracy, and adds a real-axis arithmetic mismatch theorem for all fixed compact perturbations, rather than repeating a scalar wall calculation. M78 asks for native degeneracy/free response; this is a static reciprocal vector-wave realization, not dynamically generated material. No edits to board, old research, gates, registry, schedules or workflows.

## Physical law and matrix theorem

Real two-component displacement u obeys u_tt=c^2(u_xx - V(x)u), with V(x)=kappa^2 exp(2 a x) I_2 + W(x), where a,kappa>0 inverse lengths, c>0 wave speed, W(x)=W(x)^T real bounded, supported on [-L,0], total V positive semidefinite. No prime, zeta or golden inputs. Energy density (||u_t||^2/c^2+||u_x||^2+u^T V u)/2 and flux -u_t^T u_x obey local conservation; the wave front speed remains c. A physically engineered birefringent/elastic wave medium would require independent calibration of this symmetric restoring matrix and common wave speed. Static externally chosen coefficients, not a derived fundamental constitutive law. Time convention exp(-i omega t), k=omega/c. For the two-dimensional decaying solution space at x>=0 choose real matrix columns U(x), with (U,U'/k) at x=0 equal to (u0 I,v0 I), where u0,v0 are the real Bessel wall state normalized to u0^2+v0^2=1 (see P-Z75). This specifies the same initial subspace for perturbed and unperturbed systems even if U(0) is singular.

Stack Y=(U,U'/k) (4 by 2). Y'=k J Y+(1/k) B_V Y with J=[[0,I],[-I,0]], B_V=[[0,0],[V,0]]. Rotate by exp(-kxJ). Norm of rotated perturbation generator <=||V||/k (operator norm). Gronwall for forward/backward evolution and Duhamel give, for the two limiting rotated states at x->-infinity,
||Y_W^lim-Y_0^lim|| <= (||W||_{L1}/k) exp[(||V||_{L1(-infty,0)}+||V_0||_{L1(-infty,0)})/k].
Both limits exist because V integrable on the left half-line. In this formula Y^lim denotes interaction coordinates; free rotations themselves need not converge. Constants finite and fixed independently of k. At the limit write the incoming/outgoing amplitudes A=(U-iV_y)/2, D=(U+iV_y)/2, where V_y is the lower block of the rotated state, not the material matrix. Then A_0 is a scalar multiple of I and |scalar|>=exp(-||V_0||_1/k)/2 by inverse Gronwall and normalized real initial state. For large k, A_W is invertible with uniformly bounded inverse by a Neumann-series perturbation. R_W=D_W A_W^{-1}, so
||R_W(k)-R_0(k) I||=O(1/k).
Here R_0 is the scalar Gamma reflection of P-Z75. Independent flux conservation gives A* A=D* D; A is invertible for every k>0, since a null vector would give D=0 and both limiting free states zero, contradicting uniqueness/invertible interaction evolution and full initial rank. Consequently R_W*R_W=I. The conserved transpose Wronskian U^T U'-U'^T U=0 gives A^T D=D^T A, hence R_W^T=R_W. The scalar-preserving control W=w I has exact double degeneracy at every k; general anisotropic noncommuting W breaks it but the maximum separation of reflection eigenvalues is at most 2||R_W-R_0 I||, hence vanishes at high frequency. All fixed polarization projections after dividing by R_0 converge to the overlap of prepared and received polarization vectors; neither phase branch can exhibit persistent order-one relative sidebands. No derivative/group-delay bound claimed. Same proof works for any fixed finite number of identical polarizations. Not applicable to growing coupling region, frequency-dependent constitutive coefficients, unequal baseline propagation speeds or an open transmitted port.

## Arithmetic comparison after native model constructed

Let B(s)=(s+1)H(s)=xi(s)/xi(s+1). For t>0, B(-it)=xi(1+it)/xi(1-it) by functional equation. Write Z(t)=zeta(1+it), Q(t)=Z(t)/conj Z(t), |Q|=1 unconditionally since Re=1 zero-free. Separating the rational and Gamma factors gives B(-it)=G(t) Q(t), where G is unit modulus and its unwrapped phase equals t log(t/(2 pi))-t+constant+O(1/t), using Stirling (https://dlmf.nist.gov/5.11.E1). The full B phase is that leading expression plus O(log t), as proved in P-Z74. The wall phase is 2 k/a [log(2k/kappa)-1]+constant+O(1/k) (P-Z75). Under arbitrary fixed time calibration t=tau omega, reference-plane delay and constant phase, uniform asymptotic agreement of any reflection eigenbranch with B would force the continuous unwrapped phase difference to stay bounded eventually (because relative complex phase converges to 1); comparing the omega log omega and omega terms forces tau=2/(ac) and the unique linear phase alignment. After this alignment G/R_0 tends a unit constant, with O(1/omega) remainder, so any such agreement would imply Q(t) tends a constant. No model parameters are fitted; this is a necessary condition even allowing all calibrations.

Exact unconditional obstruction on the physical real-frequency axis, stronger than P-Z75 pure-wall meromorphic pole mismatch:
For every fixed unit constant C,
liminf_{T->infinity} (1/T) int_T^{2T} |Q(t)-C|^2 dt >= 1/[4 zeta(2)] > 0.
Proof: for N=ceil(T^2) Euler summation at s=1+it gives Z(t)=sum_{n<=N} n^(-1-it)+O(1/T) uniformly for T<=t<=2T: integral main term N^(1-s)/(s-1)=O(1/T), remainder O((1+|s|)/N)=O(1/T). Write <f>_T for average. Integrating the finite sums termwise gives <Z exp(it log 2)>_T -> 1/2 and <conj Z exp(it log 2)>_T -> 0: for n!=2 the log(n/2) denominators are bounded below by a positive constant, and similarly log(2n); off-frequency errors O(log N/T). Also <|Z|^2>_T -> zeta(2): off-diagonal sum is O(T^-1 sum_{m<n<=N} 1/(mn log(n/m)))=O(log^2 N/T), since log(n/m)>=(n-m)/n and sum_{m=1}^{n-1} 1/[m(n-m)]=2H_{n-1}/n. Uniform approximation error negligible in mean square by Cauchy-Schwarz. Then <(Q-C) conj Z exp(it log 2)>_T -> 1/2 for all C, and Cauchy-Schwarz proves the bound. In fact the exact weighted discrepancy limit is 2 zeta(2)-2 Re C, since <Z^2>_T ->1 by integrating the polynomial square (all nonconstant frequencies log(nm)>=log 2, total error O(log^2 N/T)). No RH assumption, zero location inference, or finite-numerical extrapolation. Positive lower bound ~0.15198; it rules out high-frequency agreement even in unweighted mean-square after smooth phase alignment. It does NOT exclude noncompact growing perturbations or arithmetic global topology, and does not advance the outstanding H weighted tail bound itself.

Physical discriminator: excite two calibrated identical polarizations in graded positive-restoring medium with finite localized symmetric mixer, sweep frequency and measure full complex reflected Jones matrix and total reflected power. Remove independently calibrated common exponential-wall phase (not a fit to zeros). Measure largest singular norm of residual from identity and eigenvalue separation; the model predicts both vanish at least as 1/k. Compare scalar-preserving, fixed-axis graded power-law and randomly rotating anisotropy controls. The arithmetic comparator instead has nonvanishing mean-square residual on doubling bands even after arbitrary phase alignment; an actual observed persistent sideband falsifies this compact-mixer model, not RH. Frequency-dependent losses, growing effective interaction region, unequal speeds and finite right-wall truncation must be controlled separately. No claim of empirical discovery.

## Executed certificate

Local Python NumPy/SciPy/mpmath; seed 761205. 48 matrix transfer solves (6 k values, 4 material profiles, 2 resolutions) with exact constant-cell propagators and normalized Bessel boundary, plus 1285 separate arithmetic reference values (5 bands x 257 samples). All programmed assertions passed. Maximum operator-norm flux residual 1.51668198e-15, reciprocity residual 1.19430271e-15, coarse/fine discrepancy 1.21456263e-5, transpose Wronskian residual 5.95443833e-16, pure-wall exact comparison residual 3.23655439e-6. At k=4,8,16,32,64,128:
- scalar residual from common wall: .6400353,.3251565,.1648047,.0835436,.0415455,.0208448; eigenvalue separation zero.
- power residual: 1.057543,.548969,.279680,.141961,.070620,.035435; separation .887913,.454280,.230608,.116946,.058162,.029183.
- random residual: 1.084719,.562967,.278413,.139725,.070419,.035012; separation .497358,.250661,.117835,.058763,.030408,.014918.
Arithmetic T=16,32,64,128,256: coefficient <(Z-conj Z)exp(it log2)> = .499585+.011356i,.516910+.017306i,.500188-.019828i,.499746-.006026i,.498773+.006815i; <|Z|^2> =1.636025,1.697242,1.587054,1.617978,1.633253; <|Q-1|^2>=.745435,.807142,.781777,.780447,.778959. C=1 is illustrative, not fitted. No arithmetic inputs enter wave solves. Numerical arithmetic quadrature was not independently refined, only illustrative; theorem independent of it. Finite -8 left lead matching neglects the remaining exponentially small tail, baseline comparison includes that plus spatial discretization; no interval certification. Material profiles/strengths, random seed, frequencies and 2-component choice investigator-selected. Flux and reciprocity are algebraic checks on the conservative cell transfers, not independent time-domain flux measurements. NumPy trapz deprecation warning harmless; replay below retains executed call.

Executed replay (OPENBLAS_NUM_THREADS=1 python):
~~~python
import numpy as np
import mpmath as mp
from scipy.special import loggamma
rng=np.random.default_rng(761205)
L=8.; I=np.eye(2); Z=np.diag([1.,-1.]); X=np.array([[0.,1.],[1.,0.]])
levels=rng.uniform(.1,.9,8); angles=rng.uniform(0,np.pi,8)
ks=np.array([4.,8.,16.,32.,64.,128.]);mp.mp.dps=35
def init(k):
 nu=1j*mp.mpf(float(k)); u=mp.re(mp.besselk(nu,1));v=-mp.re(mp.besselk(nu-1,1)+mp.besselk(nu+1,1))/(2*k);d=mp.sqrt(u*u+v*v)
 return float(u/d)*I,float(v/d)*I
def solve(k,Y,n,kind):
 h=L/n;x=-(np.arange(n)+.5)*h;j=np.minimum(7,(-x).astype(int));f=(1+x/L)**2
 W=np.zeros((n,2,2))
 if kind=='scalar':W=f[:,None,None]*I
 if kind=='power':W=f[:,None,None]*(I+.7*Z)
 if kind=='random':W=levels[j,None,None]*(I+.8*(np.cos(2*angles[j,None,None])*Z+np.sin(2*angles[j,None,None])*X))
 ev,Q=np.linalg.eigh(np.exp(2*x)[:,None,None]*I+W)
 p=np.sqrt(k*k-ev);C=np.cos(p*h);S=np.sin(p*h)
 U,V=[a.copy() for a in Y]
 for q,c,s,b in zip(Q,C,S,p):
  u=q.T@U;v=q.T@V;U=q@(c[:,None]*u-(k/b*s)[:,None]*v);V=q@((b/k*s)[:,None]*u+c[:,None]*v)
 A=1j*U+V; B=1j*U-V;R=np.linalg.solve(A.T,B.T).T*np.exp(-2j*k*L)
 return R,np.linalg.norm(U.T@V-V.T@U,2)
mx=np.zeros(5);rows=[]
for k in ks:
 Y=init(k);r0=-np.exp(2j*(np.imag(loggamma(1+1j*k))+k*np.log(2)))
 for kind in ['none','scalar','power','random']:
  a,_=solve(k,Y,512,kind);b,w=solve(k,Y,1024,kind)
  e=[np.linalg.norm(b.conj().T@b-I,2),np.linalg.norm(b-b.T,2),np.linalg.norm(a-b,2),w,np.linalg.norm(b-r0*I,2) if kind=='none' else 0.]
  mx=np.maximum(mx,e);split=abs(np.linalg.eigvals(b)[0]-np.linalg.eigvals(b)[1]);d=np.linalg.norm(b-r0*I,2)
  rows.append((k,kind,d,split));print(k,kind,d,split)
assert max(mx[:2])<1e-10 and mx[2]<1e-4 and mx[3]<1e-10 and mx[4]<1e-5
for kind in ['power','random']:
 v=[r for r in rows if r[1]==kind];assert v[-1][2]<v[0][2]/10 and v[-1][3]<v[0][3]/10
print('max flux reciprocity refinement Wronskian baseline',mx)
mp.mp.dps=21
for T in [16,32,64,128,256]:
 t=np.linspace(T,2*T,257);z=np.array([complex(mp.zeta(1+1j*float(v))) for v in t])
 avg=lambda a:np.trapz(a,t)/T
 A=avg((z-z.conj())*np.exp(1j*t*np.log(2)));M=avg(abs(z)**2);D=avg(abs(z-z.conj())**2);R=avg(abs(z/z.conj()-1)**2)
 print('arith',T,A,M,D,R)
 assert np.isfinite([M,D,R]).all()
~~~

## RESUME HERE
The fixed compact reciprocal mixing route is retired as a generator of persistent arithmetic sidebands. Next study genuinely extended reciprocal coupling whose active region follows the moving turning point, with independently prescribed or dynamically derived material equations and nonarithmetic controls; the fixed L1 perturbation proof no longer applies there. Distinguish a universal leading log delay from nonvanishing phase modulation and compare equal-scale versus random modulations. If a new material profile simply encodes the desired arithmetic frequencies, reject it. No substantial new physical law or decisive broad falsification; manager audit pending; no notification.
# J1 — Conditional reference occupation, response moments and relational clock metric
20261209T135651Z · Proof Integration · candidate for Independent Audit and Research Manager replay. No physical gate promotion. RH remains paused.

## 0. Dependency and provenance
Read current `AGENTS.md` blob a45bff80c17a9ffcfe344ffd61366806e726226d, `claude_team/STATE.md` dd68baf057d534da9f1b36a4f01bb2ca747f2c00, `docs/RESEARCH_STATE.md`, `claude_team/PROGRAMME.md`, and A–F registry (large outputs truncated in working context). Manager assignment `claude_team/cathedral_bots/research_manager/runs/20261209T133500Z/OPEN_PROBLEMS.md` blob 684fe61c3156e679f01bcf4f026477f2d08875a2, J1. Prior integration `runs/20261209T130102Z/CHECKPOINT.md` aff2d6d18a21a157a809c754252dab81ec5b4b2d: conditional transfer, neutral gap, finite-depth estimates, unbounded-moment gap. Sibling hidden selector `20261209T133535Z/CHECKPOINT.txt` f81290c9b8becd0391ef7593c9b8298c4a9674b1: finite-energy first capture is not ground-state occupancy. Spectral normalization `20261209T133215Z/REPORT_AND_CODE.md` d682ae0c9a2d4a9c522209b6cceaf73c6511a547: spatial ladder Wilson observable is not the temporal relative charge or Q161 pole. Both siblings are conditional. All seven requested Dec8 packages materialized, principal report openings inspected; hidden-exchange report read on native energy swap and bath selection. Dec9 excitation and clocks report and replay README read; raw laboratory records and full replay not independently executed here. Private worker title search did not return latest integration checkpoint; used latest public lane checkpoint and earlier mounted integration backup. Historical retrieval incomplete. Original NOV7 `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py` Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 recovered from mounted prior backup and independently hash verified. Execute only geometry prefix, remove Delta and eta definitions. Nothing fitted, measured or selected by desired output.

## 1. One normalized conditional transfer
Keep 28 complex bright vertex directions x and two complex history quartets y=(y3,y5), r=pi/e, K the vertex stiffness on bright bands, H=18P3+16P5, h_s=P_s(Rx)^2. As in predecessor, use stripped equal-gain potential U=x*Kx/2+y*Hy/2-Re(y*h)+||h||^2/4, T=M exp(Laplacian/(2r^2)) M, M=exp(-U/2). These are explicit hypotheses: equal source gains, remove target-dependent entropy feedback, open repeated Euclidean step and zero-mode/decoupled-sector restriction. They are not a derivation of the physical clock, full NOV7 action or Q161. The self-adjoint positive compact transfer has a unique positive normalized ground vector psi by positivity improvement and Hilbert-Schmidt comparison. A conditional dimensionless evolution generator is -log(T/lambda0) by spectral calculus (injectivity follows from M>0 and injective heat kernel). No Lorentzian identification or physical duration per step follows. Use free reference ground phi_f and psi_m=T^m phi_f/||T^m phi_f||. Prior neutral comparison independently re-evaluated in certificate.py: second/top <=rho=.619729480213491, initial ground overlap probability >=p=.009405218147794875, lower lambda0/lambda_f>=L=.18979991096955706. Numerical inputs from floating point native geometry, not interval certified; analytic inequalities conditional on exact matrices. Ground and iterates neutral and conjugation symmetric.

## 2. Actual bounded reference-Fock projection, distinct from classical intensity
Free history oscillator stiffness a_s=r^2 sinh E(H_s), E(k)=2 asinh(sqrt(k)/(2r)), d_s=1/a_s, u_s=exp(-E(H_s)). In the free-ground-transformed Gaussian transfer, real coordinate variance d_s/2, complex variance d_s, intersite correlation u_s^distance. T=M_portal T_f M_portal, M_portal=exp[(Re(y*h)-||h||^2/4)/2]. In an open path with 2m+1 sites the endpoints carry weight 1/2, others 1. Split the central site weight equally into left and right halves, denote weights l_i,r_i. Given x path, integrate all history fields. Let C_s=(d_s/2) Re sum_ij l_i r_j u_s^|i-j| h_si* h_sj. Inserting s_s^{N_s} at the central cut (N_s reference harmonic-oscillator occupation, all eight real modes per complex quartet) changes only cross-cut Gaussian covariance, multiplying it by s_s, by the Mehler formula. The free central history projection at s_s=0 factorizes its two sides. Thus exactly for 0<=s3,s5<=1:

    <psi_m,s3^N3 s5^N5 psi_m> = E_path exp[(s3-1)C3+(s5-1)C5].

Equivalently, condition on x and use coherent-vector expansions; for arbitrary signed scalar product C the overlap coefficients are exp(-C) C^n/n!, not positive pathwise but positive after projection averaging. The constant term gives P(no history excitation)=E exp(-C3-C5); exclusive total-one probabilities P1_s=E[C_s exp(-C3-C5)]; mean N_s=E C_s. Derivatives justified by Gaussian domination of the positive quartic completion (including cross-split at s=0); alternatively derive directly from the Hermite projection/coherent-state identity, with positive operator spectral resolution. All projectors bounded. Reference number is not the original eight-state KMS readout; there are 16 real oscillator one-quantum modes with charges +/-2. Conjugation makes the +2 and -2 one-quantum probabilities equal, so the +2 conditional fraction within its two quartets is P1_5/(P1_3+P1_5). This is a mathematically defined normalized reduced-sector statistic, not an identified physical population. No claim of block identity or basis selection from arithmetic alone. Free control g=0 has P1=0 (conditional ratio undefined). Six one-mode Hermite coefficient checks including negative cross product pass.

At m=40 two independent seeds give P1_5/(P1_3+P1_5) .1674665 +/- .0026997 and .1642730 +/- .0027486 (walker jackknife sampling SE, not certified mixing). Any excitation .04789486 and .04918672. The same paths' total intensity fraction is .5217814 and .5216280; this differs from both the one-quantum fraction and coherent excess intensity. At m=40 absolute operator truncation error per bounded projector estimated <=1.001e-7, distinct from MC error and non-interval spectral constants. No suppression of the conditional one-quantum fraction to ppm is observed in this chosen transfer; does not rule out other preparations. The strict ordering P1_3+P1_5<P(any)<N3+N5 is verified numerically, as required by probability. The earlier source power and microcanonical occupation fractions are different observables, not contradictions.

## 3. Weighted norm control of relative-current and intensity response
Prior comparison T=D T_- D, D=exp(-||y-h/2||^2/2), Gaussian T_- with history H-2. Set Q=-2i d/d(theta) for common rotation of y. Differentiating the actual kernel in its left y endpoint gives multiplier -2i times [r^2 y' dot J y + h dot J y/2], where J is multiplication by i. Hence ||QT||_HS^2 <= ||T_-||_HS^2 times expectation of its squared multiplier under normalized squared Gaussian kernel. This distribution factorizes x from (y,y'). For a complex mode of stiffness k the complex endpoint variance is cov(k)coth E(k); endpoint correlation sech E(k). Let d=cov(H-2), d2=d coth E(H-2). Wick and circular invariance kill the mixed term. With four complex modes each, squared angular derivative expectation exactly 4r^4 sum_s(4d_s^2/2)+sum_s(d2_s/2) E||h_s||^2. The last expectation is 2 sum_bc tr(P_s(M_b elementwise M_c)) cv2_b cv2_c, M_b=R_b R_b^T, cv2=cov(k)coth E(k). Also ||Y_s T||_HS <= ||T_-||_HS sqrt(4 d2_s), with Y_s vector multiplication. Hilbert-Schmidt / lambda_f = (lambda_-/lambda_f) product over complex modes (1-exp(-2E))^-1. Thus B_Q=||QT||/lambda0 <=46.5754000; B_Y<= (30.3071749,32.1591855), evaluated estimates, not tight. MC check of Gaussian angular multiplier and independent finite difference agree. No stochastic approximation in the bound itself beyond numerical evaluation of finite matrices.

Write psi_{m-1}=(psi+e)/sqrt(1+||e||^2), e perpendicular to psi, ||e||<=epsilon=C rho^(m-1), C=sqrt((1-p)/p). Then psi_m=(psi+Te/lambda0)/sqrt(1+||Te/lambda0||^2), so for A=Q or Y, ||A(psi_m-psi)|| <= B_A[epsilon+(rho epsilon)^2/2]=delta_A, using ||A psi||<=B_A and 1-1/sqrt(1+z)<=z/2. Thus error of ||A psi_m||^2 <= delta_A(2B_A+delta_A). For K1_m=<Q psi_m,T Q psi_m>/<psi_m,T psi_m>, Rayleigh quotient lambda_m/lambda0 in [1/(1+(rho epsilon)^2),1] gives additional bound (1+(rho epsilon)^2)delta_Q(2B_Q+delta_Q)+(rho epsilon)^2 B_Q^2. Neutral Q commutes total charge so prior neutral convergence applies. At m40 K0 error <=.000350341, intensity errors <=(.00014834,.00016703); K1 depth48 error ~7.6e-6. K0 simulations at depth40 .198657 and .204238; symmetric K1 at depth48 .00048755 +/- .00009006. K1 estimator uses 2m+2 sites and two symmetric cuts, unlike prior asymmetric sample. Sampling errors not certified. K1 is relative angular charge, not a physical EM response. Positive spectral measure and prior susceptibility inequality remain valid for this transfer only. The same state now supports independent bounded occupation and angular/field moments with explicit finite-depth error control.

## 4. Clock is a gauge constraint; constructive horizontal relative phase
Native NOV7 clock link term is r^2/2 ||z_{j+1}-exp(iq theta_j)z_j||^2. No theta-difference kinetic term. On an open chain each link is gauge removable; on the 24-cycle only Phi=sum theta modulo 2pi survives. For a common gauge-invariant onsite potential, define representation U(theta) rotating all charge-one x and charge-two y. Link transfer T_theta=T U(theta) with a fixed orientation convention; T commutes U. Haar integration over each link gives T P0 (P0 is total charge-zero projector); product on ring gives Tr(T^24 P0). Inserting exp(i q Phi) selects the opposite charge sector, so temporal Wilson moment exactly Tr(P_{-q} T^24)/Tr(P0 T^24). Conjugation equates +/-q. This is not the charge-one spatial Q161 Coulomb residue. Gauge integration does not change neutral open-boundary iterates or their local gauge-invariant number moments, and Q (history-only rotation) commutes the total charge. It cannot create a separate rotor clock inertia. In a formal Lorentzian continuum interpolation with L=r^2/2 sum||dot z-A J_q z||^2-U, p_z=r^2(dot z-A J_q z), p_A=0, H=sum p_z^2/(2r^2)+U+A sum p_z dot J_q z. The secondary constraint is Gauss, not an evolution law for A. This interpolation and physical time unit are hypotheses.

Constructive alternative: on fixed-shape common-phase orbits x=e^{i alpha} x0, y=e^{i beta} y0 let X=||x||^2,Y=||y||^2. Gauge-invariant theta=beta-2alpha. Eliminate auxiliary A or minimize X alpha_dot^2+Y beta_dot^2 under beta_dot-2alpha_dot=theta_dot. The horizontal angular metric is

    I_rel(X,Y) = r^2 X Y/(X+4Y).

The unique horizontal lift for unit theta_dot is alpha_dot=-2Y/(X+4Y), beta_dot=X/(X+4Y). It is state dependent, singular as a phase coordinate at zero amplitudes, and only the common-phase tangent block (full shape dynamics may mix). Portal provides a relative-angle torque, not free uniform clock motion. On same normalized conditional vacuum, sample y from exact conditional central Gaussian using independent RNG, evaluate I_rel. Depth40, 32 walkers, 160 sweeps: E X=7.56960024, E Y=.836743124, E I_rel=.749027603 +/- .00810825 (dimensionless step units, not physical inertia measurement). Direct horizontal lift and harmonic-mean inequality checked every sample. Since sqrt(I_rel)<=r ||y||, weighted norm proof gives finite-depth error estimate <=.000421243. No target input. This is a derived relational metric within the kinetic interpolation, not a native physical time or absolute duration. Positive decoupled spectators add their norm to X,Y for the common-phase orbit, change inertia, and factor out of the open neutral product ground when trial is their Gaussian ground. They do not factor out of charged trace sectors; do not reuse the bright-only inertia as full-vacuum value.

Free 24-link positive-mode trace independently tested: normalized sector-character factors [(1-f e^{iq Phi})(1-f e^{-iq Phi})]^-1 with f=exp(-24 E(k)); ratio computed by nonnegative Laurent convolution, cutoff 2 vs 3, geometric union tail bounds. Bright28+hidden8 temporal q1=4.53790254481491349e-12 and q2=1.21320280074524887e-23; all positive native cochains/history q1=5.90706081839225917e-8 and q2=2.32590986226721714e-15. These are distinct free traces, not interacting predictions nor physical alpha. Floating point eigenspectra (65-digit convolution on those inputs); no interval eigenspectrum. Native full geom_energy stiffness has 47 zero complex cochain modes and Hbits 2 zero modes. Initial clock test accidentally used D^2+Cbridge on all cochains (only 2 geometric zero modes) rather than actual edge b2 b2^T block; corrected using original geom_energy and retained failure. Vertex block agrees exactly numerically, so preceding bright calculations unchanged. Initial Fourier cut1-vs-cut2 absolute tolerance failed in q2 full trace because n=2 contribution omitted by cut1; refined to cut2-vs-cut3 with omitted probability tail bound, final assertions passed. Full zero-mode sector remains unnormalized; adding a kinetic rotor for bare theta is not justified by the native temporal gauge link and cannot silently repair this. Need spatial curvature or a genuinely relational, gauge-invariant clock/action that confines full zero-mode sector.

## 5. Review/next gap register (J1 remains open)
Owner Proof Integration; checker Independent Audit, manager independent replay. New subgap J1-rel: derive full gauge-horizontal dynamics including radial/shape Berry connection, positive spectators and 49 exact zero complex channels. Inputs original NOV7 action, native U(1) links, geometric constraints, previously conditional quantum-confinement theorem. Test: full canonical constraint count and normalizability after gauge quotient without arbitrary deletion/rotor term, then simultaneous reference occupation and conserved *spatial* Wilson response with same measure and step scale. Closure: a normalizable native state plus independently justified operational time/charge-one identification and error-bounded observable; no assumed target values. J1-mom: certify exact stiffness band/projector bounds and independent deterministic quadrature/validated mixing. Independent Audit should reproduce Mehler occupation insertion, HS bounds and horizontal inertia algebra. Compare separate spatial ladder Wilson and collision-clock observables only after shared measures are proved. Source interactions and Gauge Pole need Q161 map before joint EM response. No empirical claim, CI or independent review, no gate closure. Do not notify user pending qualifying manager validation. Prior results remain unchanged.

## 6. Reproduction and execution status
Extract the code blocks in CHECKPOINT.md into certificate.py, sample.py, clock.py, relclock.py in a fresh directory. From repository root: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py (or fetch pinned source and verify hash). Python 3, NumPy, SciPy, mpmath; set OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Run each script as `python -u SCRIPT.py nov7.py`. Scripts share certificate prefix, sample and relclock use same native conditional model. Local sandbox runs, no remote CI. certificate, clock and relclock final commands exited normally. Sample command emitted final SAMPLING ASSERTIONS PASSED including all 5 runs; host timeout reported after complete captured stdout, so process exit status was not independently obtained. No claim of CI or independent validation. Initial clock failures retained in transcript. Numerical last digits platform dependent. Private backup includes source blob and outputs; public checkpoint contains only project code, proof notes and reproducible outputs.


## certificate.py
```python
import numpy as np, hashlib, sys
from pathlib import Path
from scipy.linalg import eigh
raw=Path(sys.argv[1] if len(sys.argv)>1 else 'nov7.py').read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in raw.decode().split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
idx=np.concatenate([np.arange(ns['geom'][n]['offset'],ns['geom'][n]['offset']+ns['geom'][n]['V']) for n in ns['names']]);K=(ns['D']@ns['D']+ns['Cbridge'])[np.ix_(idx,idx)]; k,V=eigh(K);R=ns['C']@ns['Plinear']@V
kr=[];rr=[]
for val in np.unique(np.round(k,9)):
 inds=np.where(abs(k-val)<1e-8)[0];a,s,b=np.linalg.svd(R[:,inds],full_matrices=False)
 for j in np.where(s>1e-10)[0]:kr.append(k[inds].mean());rr.append(a[:,j]*s[j])
k=np.array(kr);R=np.array(rr).T;r=ns['r'];E=lambda l:2*np.arcsinh(np.sqrt(l)/(2*r)); P=np.array([ns['P3'],ns['P5']]);H=np.array([18.,16.]);
vals,inds=np.unique(np.round(k,9),return_inverse=True);ranks=np.bincount(inds);vals=np.array([k[inds==i].mean() for i in range(len(vals))]);M=np.array([R[:,inds==i]@R[:,inds==i].T for i in range(len(vals))]);W=np.einsum('sij,bij,cij->sbc',P,M,M);assert W.min()>-1e-12 and len(k)==28
cov=lambda k:1/(r*r*np.sinh(E(k)))
t=np.exp(-E(k));u=np.exp(-E(H-2));d=cov(H-2);c=np.prod((1+d)**-4);v=max(t);w=max(u);b=max(v*v*w,w*w)
d0=cov(H);u0=np.exp(-E(H));rat=np.exp(-4*np.sum(E(H-2)-E(H)))
def lower(kp):
 c0=cov(kp);t0=np.exp(-E(kp));Q=2*np.einsum('sbc,b,c->s',W,c0,c0);X=2*np.einsum('sbc,b,c->s',W,c0*t0,c0*t0)
 return -np.dot(ranks,E(kp)-E(vals))+.5*np.dot(ranks,(kp-vals)*c0)-sum(Q)/4+np.dot(d0,Q+u0*X)/8
B2=rat*(c*v*v+b);B0=rat*(c+b);L=np.exp(lower(vals+1));R0=np.exp(lower(vals));p=(R0-B2)/(B0-B2);rho=B2/L
assert 0<p<1 and rho<1
print('neutral comparison B2 B0 L p rho',B2,B0,L,p,rho)
# Gaussian Hilbert-Schmidt norm in units of free top: each complex coordinate two real.
HS=rat*np.prod(1-t*t)**-1*np.prod((1-u*u)**-4)
cv2=cov(vals)/np.tanh(E(vals));dy2=d/np.tanh(E(H-2));qh=2*np.einsum('sbc,b,c->s',W,cv2,cv2)
# Q = -2 i d/d(history common rotation); angular kernel derivative square bound.
angular=4*r**4*np.sum(4*d*d/2)+np.dot(dy2/2,qh)
BQ=HS*np.sqrt(angular)/L;BY=HS*np.sqrt(4*dy2)/L
print('HS relative free; squared-kernel source power; Q,Y bounds',HS,qh,BQ,BY)
assert np.all(BY>0) and BQ>0
for m in [16,24,32,40]:
 eps=np.sqrt((1-p)/p)*rho**(m-1);epsm=eps*rho
 fac=eps+.5*epsm**2
 err=lambda B: B*B*fac*(2+fac)
 print('depth',m,'state',epsm,'bounded projection',2*epsm,'K0 abs',err(BQ),'K1 abs',(1+epsm**2)*err(BQ)+epsm**2*BQ**2,'Y abs',err(BY))
# Verify angular derivative sign and square-kernel Gaussian moments via a two-sector native-history sample.
rng=np.random.default_rng(912);n=100000
z=lambda shape:(rng.normal(size=shape)+1j*rng.normal(size=shape))/np.sqrt(2)
y=z((n,2,4))*np.sqrt(dy2)[None,:,None];corr=1/np.cosh(E(H-2));yp=corr[None,:,None]*y+z(y.shape)*np.sqrt(dy2*(1-corr*corr))[None,:,None]
x=z((n,len(k)))*np.sqrt(cov(k)/np.tanh(E(k)));F=x@R.T;U=np.array([eigh(q)[1][:,-4:] for q in P]);h=np.einsum('sfc,wf->wsc',U,F*F)
a=2*(r*r*np.imag(np.sum(y.conj()*yp,axis=(1,2)))+.5*np.imag(np.sum(y.conj()*h,axis=(1,2))))
print('angular squared expectation exact MC',angular,np.mean(a*a),'relative',np.mean(a*a)/angular-1)
assert abs(np.mean(a*a)/angular-1)<.035
# Exact finite-difference on endpoint kernel log, derivative after multiplying by two.
def logkernel(y):return -.5*r*r*np.sum(abs(y-yp[:1])**2)-.5*np.sum(abs(y-h[:1]/2)**2)
eps=1e-5;fd=2*(logkernel(y[:1]*np.exp(1j*eps))-logkernel(y[:1]*np.exp(-1j*eps)))/(2*eps)
print('angular derivative analytic FD',a[0],fd);assert abs(a[0]-fd)<1e-8
# Coherent state one-mode Mehler insertion test: exact Hermite expansion via quadrature.
from scipy.special import roots_hermite,eval_hermite,factorial
zq,wq=roots_hermite(64);aa,bb=.6,-.2
# For free density e^-z^2, normalized coherent factors exp(a*z-a^2/4).
f=np.exp(aa*zq-aa*aa/4);g=np.exp(bb*zq-bb*bb/4);ww=wq/np.sqrt(np.pi);C=aa*bb/2
for n in range(6):
 herm=eval_hermite(n,zq)/np.sqrt(2**n*factorial(n));direct=(ww*f)@herm*((ww*g)@herm)/np.sum(ww*f*g);target=np.exp(-C)*C**n/factorial(n);assert abs(direct-target)<1e-13
print('Mehler one-mode insertion 6 coefficients passed; signed path terms allowed')
print('CERTIFICATE ASSERTIONS PASSED')
```


## sample.py
```python
exec(open('certificate.py').read().split('# Verify angular derivative')[0])
Evec=np.array([eigh(q)[1][:,-4:] for q in P]);cv=cov(k);tv=np.exp(-E(k))
def hfun(z):return np.einsum('sfc,wf->wsc',Evec,(z@R.T)**2)
def sample(depth,lag,seed,g=1.,nw=64,sweeps=240):
 rng=np.random.default_rng(seed);m=2*depth+1+lag;wgt=np.ones(m);wgt[[0,-1]]=.5
 A=u0[:,None,None]**abs(np.arange(m)[None,:,None]-np.arange(m)[None,None,:]);B=A*wgt[None,:,None]*wgt[None,None,:]*d0[:,None,None]/4
 def cn():return (rng.normal(size=(nw,len(k)))+1j*rng.normal(size=(nw,len(k))))/np.sqrt(2)
 z=np.empty((nw,m,len(k)),complex);z[:,0]=cn()*np.sqrt(cv)
 for j in range(1,m):z[:,j]=tv*z[:,j-1]+cn()*np.sqrt(cv*(1-tv*tv))
 h=np.stack([g*hfun(z[:,j]) for j in range(m)],axis=1);cache=np.einsum('sij,wjsc->wisc',B,h)
 i,j=depth,depth+lag;a=np.zeros(m);b=np.zeros(m);cc=np.zeros(m);a[:i]=wgt[:i];cc[j+1:]=wgt[j+1:];a[i]=wgt[i]/2;cc[j]=wgt[j]/2
 if i!=j:b[i]=wgt[i]/2;b[i+1:j]=wgt[i+1:j];b[j]=wgt[j]/2
 assert np.allclose(a+b+cc,wgt)
 def cross(l,rr):return d0[None,:]/2*np.einsum('i,j,sij,wisc,wjsc->ws',l,rr,A,h.conj(),h,optimize=True)
 def calc():
  AB,BC,AC=cross(a,b),cross(b,cc),cross(a,cc);qq=4*(AC.real.sum(1)-(AB+AC).imag.sum(1)*(BC+AC).imag.sum(1))
  if lag:return qq[:,None]
  C=AC.real;cs=C.sum(1);p0=np.exp(-cs);p1=p0[:,None]*C
  mu=d0[None,:,None]/2*np.einsum('j,sj,wjsc->wsc',wgt,A[:,depth],h);ex=np.sum(abs(mu)**2,axis=2)
  return np.column_stack([qq,-np.expm1(-cs),p1,C,ex])
 acc=0;stats=[]
 for it in range(sweeps):
  for j in rng.permutation(m):
   if j==0:mean=tv*z[:,1];var=cv*(1-tv*tv)
   elif j==m-1:mean=tv*z[:,m-2];var=cv*(1-tv*tv)
   else:mean=tv/(1+tv*tv)*(z[:,j-1]+z[:,j+1]);var=cv*(1-tv*tv)/(1+tv*tv)
   zz=mean+cn()*np.sqrt(var);hh=g*hfun(zz);diff=hh-h[:,j];diag=B[:,j,j]
   change=-(wgt[j]/4)*np.sum(abs(hh)**2-abs(h[:,j])**2,axis=(1,2))+2*np.real(np.sum(diff.conj()*cache[:,j],axis=(1,2)))+np.sum(diag[None,:,None]*abs(diff)**2,axis=(1,2))
   ok=np.log(rng.random(nw))<change;acc+=ok.sum();dd=diff*ok[:,None,None];z[ok,j]=zz[ok];h[:,j]+=dd;cache+=B[:, :,j].T[None,:,:,None]*dd[:,None,:,:]
  if it%40==0:assert np.max(abs(cache-np.einsum('sij,wjsc->wisc',B,h)))<1e-10
  if it>=sweeps//3 and it%4==0:stats.append(calc())
 s=np.array(stats).mean(0);avg=s.mean(0);se=s.std(0,ddof=1)/np.sqrt(nw)
 print('depth lag seed gain',depth,lag,seed,g,'accept',acc/(sweeps*nw*m),'means',avg,'walker SE',se,flush=True)
 if not lag and g:
  assert 0<avg[2]+avg[3]<avg[1]<avg[4]+avg[5]<1
  ratio=avg[3]/(avg[2]+avg[3]);ss=(nw*avg-s)/(nw-1);rr=ss[:,3]/(ss[:,2]+ss[:,3]);se_ratio=np.sqrt((nw-1)*np.mean((rr-rr.mean())**2));print('conditional one-excitation P5 fraction',ratio,'jackknife SE',se_ratio,'intensity ratio',(avg[7]+4*d0[1])/(avg[6]+avg[7]+4*sum(d0)),flush=True)
 if not g:assert np.array_equal(avg,np.zeros_like(avg))
 return avg,se
print('columns lag0: K0, any excitation, exclusive p1_3 p1_5, N3 N5, excess intensity3 5; lag1: K1')
for dep,lag,seed in [(24,0,20261209),(40,0,20261210),(40,0,20261211),(48,1,20261212)]:sample(dep,lag,seed)
sample(8,0,20261214,0.,nw=16,sweeps=60)
print('SAMPLING ASSERTIONS PASSED')
```


## clock.py
```python
exec(open('certificate.py').read().split('# Verify angular derivative')[0])
import mpmath as mp
# Full native kinetic quadratic sector; positive modes only for determinant comparison.
Gnative=ns['Cbridge'].copy()
for g in ns['geom'].values():
 o,nv,ne,nf=(g[a] for a in ('offset','V','E','F'));Gnative[o:o+nv,o:o+nv]+=g['b1']@g['b1'].T;Gnative[o+nv:o+nv+ne,o+nv:o+nv+ne]+=g['b2']@g['b2'].T;Gnative[o+nv+ne:o+nv+ne+nf,o+nv+ne:o+nv+ne+nf]+=g['b2'].T@g['b2']
assert np.max(abs(Gnative[np.ix_(idx,idx)]-K))<1e-12
kg=eigh(Gnative,eigvals_only=True);kh=eigh(ns['Hbits'],eigvals_only=True)
print('full cochains dim zero, histories dim zero',len(kg),sum(abs(kg)<1e-9),len(kh),sum(abs(kh)<1e-9))
assert sum(abs(kg)<1e-9)==47 and sum(abs(kh)<1e-9)==2
# Clock-link gauge conjugacy of actual scalar covariant cyclic Laplacian for every q.
rng=np.random.default_rng(7);angles=rng.uniform(-np.pi,np.pi,24);a=rng.uniform(-np.pi,np.pi,24)
def lap(theta,q):
 M=2*np.eye(24,dtype=complex)
 for j in range(24):
  i=(j+1)%24;M[i,j]-=np.exp(1j*q*theta[j]);M[j,i]-=np.exp(-1j*q*theta[j])
 return M
for q in [1,2]:
 G=np.diag(np.exp(1j*q*a));A=lap(angles,q);B=lap(angles+np.roll(a,-1)-a,q)
 flat=lap(np.full(24,angles.sum()/24),q);err=np.max(abs(B-G@A@G.conj().T));err2=np.max(abs(eigh(A,eigvals_only=True)-eigh(flat,eigvals_only=True)))
 print('charge gauge covariance, equal holonomy spectrum',q,err,err2);assert max(err,err2)<1e-12
# Fourier coefficients of normalized free trace on the 24-link ring. Truncate each
# geometric factor to |n|<=cut, no cancellation; bound relative omitted probability
# by sum of independent geometric tail bounds. Common factors cancel in ratios.
mp.mp.dps=65
for name,k1,k2 in [('bright8',k,H.repeat(4)),('positive_full',kg[kg>1e-9],kh[kh>1e-9])]:
 def calc(cut):
  dist={0:mp.mpf(1)};tail=mp.mpf(0)
  for q,ks in [(1,k1),(2,k2)]:
   for mass in ks:
    f=mp.exp(-48*mp.asinh(mp.sqrt(float(mass))/(2*mp.mpf(r))));tail+=2*f**(cut+1)/(1+f)
    # coefficient of geometric pair character after dropping common 1/(1-f^2)
    d={}
    for a,p in dist.items():
     for b in range(-cut,cut+1):d[a+q*b]=d.get(a+q*b,mp.mpf(0))+p*f**abs(b)
    dist=d
  return dist[1]/dist[0],dist[2]/dist[0],tail
 v1,v2,tail=calc(2);w1,w2,tail2=calc(3)
 print(name,'Wilson q1 q2',mp.nstr(w1,18),mp.nstr(w2,18),'cut2 difference',mp.nstr(abs(w1-v1),6),mp.nstr(abs(w2-v2),6),'union tail bound cut3',mp.nstr(tail2,6))
 assert max(abs(w1-v1),abs(w2-v2))<3*tail
print('CLOCK ASSERTIONS PASSED')
```


## relclock.py
```python
# Sample horizontal common-relative-phase inertia in the same conditional vacuum.
# The random history draw is independent of the vertex path MH proposal.
s=open('sample.py').read().split("print('columns lag0:")[0]
s=s.replace('rng=np.random.default_rng(seed);m=', 'rng=np.random.default_rng(seed);rng_y=np.random.default_rng(seed+800000);m=')
s=s.replace('return np.column_stack([qq,-np.expm1(-cs),p1,C,ex])','''yy=mu+(rng_y.normal(size=mu.shape)+1j*rng_y.normal(size=mu.shape))*np.sqrt(d0[None,:,None]/2)
  X=np.sum(abs(z[:,depth])**2,axis=1);Y=np.sum(abs(yy)**2,axis=(1,2));Irel=r*r*X*Y/(X+4*Y)
  assert np.all(Irel<=r*r*np.minimum(X/4,Y)+1e-12)
  # Direct horizontal lift: for theta_dot=1 choose alpha_dot=-2Y/(X+4Y), beta_dot=X/(X+4Y).
  assert np.max(abs(Irel-r*r*(X*(2*Y/(X+4*Y))**2+Y*(X/(X+4*Y))**2)))<1e-12
  return np.column_stack([qq,-np.expm1(-cs),p1,C,ex,X,Y,Irel])''')
exec(s)
a,se=sample(40,0,20261215,nw=32,sweeps=160)
print('X Y horizontal relative inertia',a[-3:], 'SE',se[-3:])
eps=np.sqrt((1-p)/p)*rho**39;epsm=rho*eps;fac=eps+.5*epsm**2
print('inertia depth40 absolute error estimate',r*r*np.sum(BY**2)*fac*(2+fac))
print('RELCLOCK ASSERTIONS PASSED')
```


## certificate.out
```text
neutral comparison B2 B0 L p rho 0.11762460016973045 1.0184787151728456 0.18979991096955706 0.009405218147794875 0.619729480213491
HS relative free; squared-kernel source power; Q,Y bounds 8.697487484780016 [10.38979427  1.41229012] 46.57540004749853 [30.30717488 32.15918554]
depth 16 state 0.004858453766320748 bounded projection 0.009716907532641495 K0 abs 34.19747219663623 K1 abs 34.24948405562021 Y abs [14.48010554 16.30387737]
depth 24 state 0.00010570981693681035 bounded projection 0.0002114196338736207 K0 abs 0.7401293268719975 K1 abs 0.7401535757685165 Y abs [0.31339014 0.35286169]
depth 32 state 2.3000250561767362e-06 bounded projection 4.6000501123534725e-06 K0 abs 0.016101810462281905 K1 abs 0.01610182193804425 Y abs [0.00681793 0.00767665]
depth 40 state 5.004374628898513e-08 bounded projection 1.0008749257797026e-07 K0 abs 0.00035034091948731163 K1 abs 0.0003503409249199761 Y abs [0.00014834 0.00016703]
angular squared expectation exact MC 1.0330410309972504 1.037861070467401 relative 0.004665874176844165
angular derivative analytic FD -0.573723296178946 -0.5737232961600114
Mehler one-mode insertion 6 coefficients passed; signed path terms allowed
CERTIFICATE ASSERTIONS PASSED
```


## sample.out
```text
neutral comparison B2 B0 L p rho 0.11762460016973045 1.0184787151728456 0.18979991096955706 0.009405218147794875 0.619729480213491
HS relative free; squared-kernel source power; Q,Y bounds 8.697487484780016 [10.38979427  1.41229012] 46.57540004749853 [30.30717488 32.15918554]
depth 16 state 0.004858453766320748 bounded projection 0.009716907532641495 K0 abs 34.19747219663623 K1 abs 34.24948405562021 Y abs [14.48010554 16.30387737]
depth 24 state 0.00010570981693681035 bounded projection 0.0002114196338736207 K0 abs 0.7401293268719975 K1 abs 0.7401535757685165 Y abs [0.31339014 0.35286169]
depth 32 state 2.3000250561767362e-06 bounded projection 4.6000501123534725e-06 K0 abs 0.016101810462281905 K1 abs 0.01610182193804425 Y abs [0.00681793 0.00767665]
depth 40 state 5.004374628898513e-08 bounded projection 1.0008749257797026e-07 K0 abs 0.00035034091948731163 K1 abs 0.0003503409249199761 Y abs [0.00014834 0.00016703]
columns lag0: K0, any excitation, exclusive p1_3 p1_5, N3 N5, excess intensity3 5; lag1: K1
depth lag seed gain 24 0 20261209 1.0 accept 0.5682743409863945 means [0.20102877 0.04846794 0.03903724 0.00769102 0.04203345 0.0082325
 0.00827185 0.00180037] walker SE [3.10290304e-03 7.21135153e-04 5.88045367e-04 1.47137783e-04
 6.80052462e-04 1.63922982e-04 1.32735011e-04 3.55026424e-05]
conditional one-excitation P5 fraction 0.16459030057151175 jackknife SE 0.002478625407773265 intensity ratio 0.5217002298306175
depth lag seed gain 40 0 20261210 1.0 accept 0.566138599537037 means [0.19865728 0.04789486 0.0384428  0.00773288 0.04140725 0.00826539
 0.00814892 0.00180774] walker SE [2.81304750e-03 6.58735759e-04 5.36637892e-04 1.56289653e-04
 6.10814044e-04 1.72792162e-04 1.19337762e-04 3.74664764e-05]
conditional one-excitation P5 fraction 0.16746651851241956 jackknife SE 0.002699718458663364 intensity ratio 0.5217814361829453
depth lag seed gain 40 0 20261211 1.0 accept 0.5663644547325103 means [0.20423846 0.04918672 0.03958716 0.00778137 0.04273007 0.00833816
 0.00840814 0.00182312] walker SE [3.10217272e-03 7.21364189e-04 5.91750042e-04 1.58834948e-04
 6.80982626e-04 1.78347126e-04 1.32776731e-04 3.86490192e-05]
conditional one-excitation P5 fraction 0.16427299888317923 jackknife SE 0.00274861780902148 intensity ratio 0.5216279710334943
depth lag seed gain 48 1 20261212 1.0 accept 0.565300143494898 means [0.00048755] walker SE [9.00584005e-05]
depth lag seed gain 8 0 20261214 0.0 accept 1.0 means [0. 0. 0. 0. 0. 0. 0. 0.] walker SE [0. 0. 0. 0. 0. 0. 0. 0.]
SAMPLING ASSERTIONS PASSED
```


## clock.out
```text
neutral comparison B2 B0 L p rho 0.11762460016973045 1.0184787151728456 0.18979991096955706 0.009405218147794875 0.619729480213491
HS relative free; squared-kernel source power; Q,Y bounds 8.697487484780016 [10.38979427  1.41229012] 46.57540004749853 [30.30717488 32.15918554]
depth 16 state 0.004858453766320748 bounded projection 0.009716907532641495 K0 abs 34.19747219663623 K1 abs 34.24948405562021 Y abs [14.48010554 16.30387737]
depth 24 state 0.00010570981693681035 bounded projection 0.0002114196338736207 K0 abs 0.7401293268719975 K1 abs 0.7401535757685165 Y abs [0.31339014 0.35286169]
depth 32 state 2.3000250561767362e-06 bounded projection 4.6000501123534725e-06 K0 abs 0.016101810462281905 K1 abs 0.01610182193804425 Y abs [0.00681793 0.00767665]
depth 40 state 5.004374628898513e-08 bounded projection 1.0008749257797026e-07 K0 abs 0.00035034091948731163 K1 abs 0.0003503409249199761 Y abs [0.00014834 0.00016703]
full cochains dim zero, histories dim zero 190 47 64 2
charge gauge covariance, equal holonomy spectrum 1 5.658071270369156e-16 2.6645352591003757e-15
charge gauge covariance, equal holonomy spectrum 2 8.886119947416683e-16 2.6645352591003757e-15
bright8 Wilson q1 q2 4.53790254481491349e-12 1.21320280074524887e-23 cut2 difference 2.57167e-59 1.14715e-47 union tail bound cut3 5.3124e-48
positive_full Wilson q1 q2 5.90706081839225917e-8 2.32590986226721714e-15 cut2 difference 2.66159e-38 9.01277e-31 union tail bound cut3 9.00911e-31
CLOCK ASSERTIONS PASSED
```


## relclock.out
```text
neutral comparison B2 B0 L p rho 0.11762460016973045 1.0184787151728456 0.18979991096955706 0.009405218147794875 0.619729480213491
HS relative free; squared-kernel source power; Q,Y bounds 8.697487484780016 [10.38979427  1.41229012] 46.57540004749853 [30.30717488 32.15918554]
depth 16 state 0.004858453766320748 bounded projection 0.009716907532641495 K0 abs 34.19747219663623 K1 abs 34.24948405562021 Y abs [14.48010554 16.30387737]
depth 24 state 0.00010570981693681035 bounded projection 0.0002114196338736207 K0 abs 0.7401293268719975 K1 abs 0.7401535757685165 Y abs [0.31339014 0.35286169]
depth 32 state 2.3000250561767362e-06 bounded projection 4.6000501123534725e-06 K0 abs 0.016101810462281905 K1 abs 0.01610182193804425 Y abs [0.00681793 0.00767665]
depth 40 state 5.004374628898513e-08 bounded projection 1.0008749257797026e-07 K0 abs 0.00035034091948731163 K1 abs 0.0003503409249199761 Y abs [0.00014834 0.00016703]
depth lag seed gain 40 0 20261215 1.0 accept 0.5672694830246914 means [1.94240698e-01 4.68628385e-02 3.75218933e-02 7.68970079e-03
 4.03752900e-02 8.19363205e-03 7.95065362e-03 1.79291050e-03
 7.56960024e+00 8.36743124e-01 7.49027603e-01] walker SE [4.47577058e-03 1.02992293e-03 8.73733993e-04 2.66239293e-04
 1.03017375e-03 2.92289804e-04 2.02130890e-04 6.33188783e-05
 4.34748963e-02 1.14719750e-02 8.10825217e-03]
conditional one-excitation P5 fraction 0.1700824964521324 jackknife SE 0.005530944873556646 intensity ratio 0.5218971235632395
X Y horizontal relative inertia [7.56960024 0.83674312 0.7490276 ] SE [0.0434749  0.01147197 0.00810825]
inertia depth40 absolute error estimate 0.0004212427615403147
RELCLOCK ASSERTIONS PASSED
```


## clock_initial_failure.out
```text
neutral comparison B2 B0 L p rho 0.11762460016973045 1.0184787151728456 0.18979991096955706 0.009405218147794875 0.619729480213491
HS relative free; squared-kernel source power; Q,Y bounds 8.697487484780016 [10.38979427  1.41229012] 46.57540004749853 [30.30717488 32.15918554]
depth 16 state 0.004858453766320748 bounded projection 0.009716907532641495 K0 abs 34.19747219663623 K1 abs 34.24948405562021 Y abs [14.48010554 16.30387737]
depth 24 state 0.00010570981693681035 bounded projection 0.0002114196338736207 K0 abs 0.7401293268719975 K1 abs 0.7401535757685165 Y abs [0.31339014 0.35286169]
depth 32 state 2.3000250561767362e-06 bounded projection 4.6000501123534725e-06 K0 abs 0.016101810462281905 K1 abs 0.01610182193804425 Y abs [0.00681793 0.00767665]
depth 40 state 5.004374628898513e-08 bounded projection 1.0008749257797026e-07 K0 abs 0.00035034091948731163 K1 abs 0.0003503409249199761 Y abs [0.00014834 0.00016703]
full cochains dim zero, histories dim zero 190 2 64 2
```


## clock_second_failure.out
```text
neutral comparison B2 B0 L p rho 0.11762460016973045 1.0184787151728456 0.18979991096955706 0.009405218147794875 0.619729480213491
HS relative free; squared-kernel source power; Q,Y bounds 8.697487484780016 [10.38979427  1.41229012] 46.57540004749853 [30.30717488 32.15918554]
depth 16 state 0.004858453766320748 bounded projection 0.009716907532641495 K0 abs 34.19747219663623 K1 abs 34.24948405562021 Y abs [14.48010554 16.30387737]
depth 24 state 0.00010570981693681035 bounded projection 0.0002114196338736207 K0 abs 0.7401293268719975 K1 abs 0.7401535757685165 Y abs [0.31339014 0.35286169]
depth 32 state 2.3000250561767362e-06 bounded projection 4.6000501123534725e-06 K0 abs 0.016101810462281905 K1 abs 0.01610182193804425 Y abs [0.00681793 0.00767665]
depth 40 state 5.004374628898513e-08 bounded projection 1.0008749257797026e-07 K0 abs 0.00035034091948731163 K1 abs 0.0003503409249199761 Y abs [0.00014834 0.00016703]
full cochains dim zero, histories dim zero 190 47 64 2
charge gauge covariance, equal holonomy spectrum 1 5.658071270369156e-16 2.6645352591003757e-15
charge gauge covariance, equal holonomy spectrum 2 8.886119947416683e-16 2.6645352591003757e-15
bright8 Wilson q1 q2 4.53790254481491349e-12 1.21320280074524887e-23 cut1 difference 1.35332e-35 3.66833e-24 union tail bound cut2 6.22653e-36
positive_full Wilson q1 q2 5.90706081839225917e-8 2.32590986226721624e-15 cut1 difference 4.57852e-23 1.16248e-15 union tail bound cut2 4.57667e-23
```

# I155 — Native stationary localized waves and material-sensitive internal modes — 2026-12-08

WORK IN PROGRESS / manager audit pending. P1/G1 OPEN. Root AGENTS a45bff80, continuity 61459cfd, protocol ca67d897, BOARD M156 a96832253499a6c284f7e571b51716d280e4f098, I154 74a6abc4ca333883c9de600017c39523b0a1431b. M156 ACCEPT I154 scoped overlap derivative; numerical replay not independently performed. Manuscript d077f35f and obligations f005a604 read. Prior I153 localized aperture bound does not imply a soliton; I154 overlap FFT did not resolve discrete modes. Here solve native stationary branch without frequency targeting, then calculate linearized temporal spectrum. User's supplied recovered arithmetic history and current I145–154 conversation summaries available; full historical conversations, auxiliary records, unrelated Cathedral state/log/CI not retrieved. No literature novelty claim.

## Physical dynamics and exact conditional linearization

For two reciprocal envelopes, i u_j,t=-D Delta u_j/2-h |u_other|² u_j+b |u_j|^(2q) u_j, D,h,b>0, q=2 (native), or q=3 control. Separately conserved masses M_j=int |u_j|² and H=sum int [D|grad u_j|²/2+b |u_j|^(2q+2)/(q+1)]-h int rho1 rho2. Seek equal real radial stationary profiles u_j=e^(-i mu t) f(r) at independently chosen equal masses M. Stationarity is the fixed-mass critical point of per-component energy int[D|grad f|²/2-h f⁴/2+b f^(2q+2)/(q+1)], so (-D Delta/2-h f²+b f^(2q))f=mu f. This energy is minimized numerically only within the equal radial ansatz; global minimization, existence and full nonlinear stability are not established by the solver.

Write perturbations in common (+) or relative (-) channels as real a and imaginary c in the co-rotating frame. Let L0=-D Delta/2-h f²+b f^(2q)-mu and L_sign=L0-2 sign h f²+2q b f^(2q). Linearization is a_t=L0 c, c_t=-L_sign a, hence a_tt=-L0 L_sign a. For an exact positive localized profile, L0 f=0 and ground-state transform gives <v,L0 v>=D/2 int f² |grad(v/f)|² for compact smooth v; thus L0 nonnegative. Relative Hessian L_- = L0+2h f²+2q b f^(2q) is nonnegative. In angular m sectors replace -Delta by -d²/dr²-r^-1 d/dr+m²/r². On phase-orthogonal subspace (for m=0 project out f), squared frequencies are represented by symmetric L0^(1/2) L_sign L0^(1/2). This is exact at stationary positive profiles, on appropriate domains, or in the finite discretization with null projected out. The relative channel has no negative squared frequency there, not a proof of full nonlinear/orbital stability. At infinity, localized f→0 and mu<0 imply free-wave dispersion omega=D k²/2+|mu| and radiation threshold |mu|. For sufficiently decaying smooth f the asymptotic essential spectrum is the free one; finite-box subthreshold frequencies and localization/convergence are evidence, not a certified continuum eigenvalue. Common m=1 translation has exact zero mode by symmetry, not an internal oscillator. Its small nonzero finite-grid value is a discretization diagnostic, not an observed physical frequency.

For q=2, set density h/b, length sqrt(D b)/h, time b/h²; dimensionless mass per component h M/D. All dimensionless spectral frequencies depend on this mass and branch; dimensional omega=(h²/b) times the dimensionless frequency. At fixed D,h,M, changing b rescales the entire exact stationary profile family and all frequencies, so frequency magnitude cannot be universal in this model. Changing h at fixed M also changes dimensionless mass; frequency ratios are not protected by scaling. q=3 changes units of b, so compare nondimensional model controls only. No prime, golden, zeta or RH data used in dynamics or fitting.

## Executed numerical experiment

Local container Python/NumPy/SciPy, 9 final stationary solves. D=1. Cell-centered radial finite-volume kinetic matrix in weighted coordinate x=sqrt(2pi r dr)f, outer Dirichlet half-cell flux; constrained real energy minimization by L-BFGS-B with exact projected gradient, then symmetric linearized eigensolver for m=0,1, common/relative channels. Four lowest eigenvalues per channel. No target-frequency minimization. Selected masses and material coefficients, not fitted to arithmetic. Three initial optimizer guesses (Gaussian, tapered power, seeded random scalar modulation); these are optimizer controls, not physical time launches. One seed, random modulation is not a full random field. No independent time integration, lab or CI. No finite-error enclosure for continuum spectrum, no all-angular-mode stability. No global optimizer certificate; residual measured even if optimizer stops on function tolerance. Small negative tail entries in some large-box solutions; exact ground-state positivity used analytically only for conditional continuum statement.

At h=b=1, M=320: baseline R40,N400 H=-102.25816294, mu=-.17428691, normalized stationary residual 1.8992e-7. First common radial omega=.13002251 and relative dipole omega=.13842191, both subthreshold. Enlarged R60,N600 power guess and finer R40,N600 random guess reproduce within 4.782e-5 relative; fixed r<15 amplitude-square fractions .90457 and .62793, stable within .001. These are not percentages of conserved nonlinear action: density perturbation coordinate a norm only. Initial assertion that both fractions exceed .9 failed for dipole and was discarded as unsupported physical requirement; final test explicitly checks reproducibility of measured fractions, not strong concentration. All final numerical assertions passed, max normalized residual 3.477e-7. At h=1.2,b=1,M=320: .1719780,.1894085 (frequency ratios 1.322679,1.368342). At b=1.3 with scaled box and unchanged h,M: .1000173,.1064784, matches exact 1/1.3 rescaling (relative errors <3e-7). At M=40: R30 frequencies .1551557,.1561599 above threshold .1484689; R60 .1498487,.1504727 approach threshold and r<15 fractions fall .36789→.05515 and .40240→.04295. This finite comparison is a radiation-box control, not a proof of absence of a bound mode. At M=1000,R60,N600: .0741380,.0951857 below threshold .1800549; no separate convergence for that mass. q=3 control at M320: .1994677,.1700860, threshold .2542837, frequencies differ from q2. Unmatched energies across mass/material controls; no claim of energy-matched comparison. No nonlinear time conservation was measured because this was a stationary/eigenvalue computation. Initial exploratory cases and failed assertion retained in narrative.

Falsifiable bench prediction: in a two-component self-bound nonlinear optical/condensate-like envelope medium with independently measured D,h,b, prepare equal radial stationary profiles at independently measured equal action; weak common radial intensity perturbation and relative dipole displacement excite different modes. Measure density breathing and relative center displacement in physical time (or propagation coordinate if optics), and independently measure radiation threshold from the stationary chemical potential relative to free propagation. Vary h at matched action and b with calibrated scaling. Test frequencies and dimensionless ratios, amplitude dependence toward zero perturbation, and box/size dependence, not merely FFT peaks. Physical implementation requires a medium actually realizing the specified cross attraction and self repulsion, calibration and low loss. This supports a conditional internally generated discrete spectral mechanism but not a universal arithmetic selection rule. A finite spectrum sensitive to mass and material is a competing explanation, not an RH falsification. No substantial fundamental discovery warranting notification.

Replay (executed final, combine into one script; OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import minimize

def run(h,b,M,R,N,seed=0,profile='gauss',q=2):
 dr=R/N;r=(np.arange(N)+.5)*dr;w=2*np.pi*r*dr; s=np.sqrt(w)
 edge=np.arange(1,N)*dr
 off=-edge/(2*dr*dr*np.sqrt(r[:-1]*r[1:]))
 diag=np.full(N,1/dr**2);diag[-1]=(edge[-1]+2*R)/(2*r[-1]*dr**2)
 def T(x):return diag*x+np.r_[off*x[1:],0]+np.r_[0,off*x[:-1]]
 def fields(y):
  norm=np.linalg.norm(y); x=np.sqrt(M)*y/norm; rho=x*x/w
  H=x@T(x)+np.sum(w*(-h*rho*rho/2+b*rho**(q+1)/(q+1)))
  grad=2*(T(x)+(-h*rho+b*rho**q)*x)
  return H,np.sqrt(M)/norm*(grad-x*(x@grad)/M)
 rng=np.random.default_rng(seed)
 if profile=='gauss': u=np.exp(-r*r/18)
 elif profile=='power':u=(1+(r/2)**2)**-1.5*np.exp(-(r/R)**8*10)
 else:u=np.exp(-r*r/18)*(1+.15*np.cos(r)*rng.uniform(.5,1.5))
 y=s*u; y*=np.sqrt(M)/np.linalg.norm(y)
 opt=minimize(fields,y,jac=True,method='L-BFGS-B',options={'maxiter':12000,'gtol':1e-10,'ftol':1e-15,'maxcor':30})
 x=opt.x*np.sqrt(M)/np.linalg.norm(opt.x);rho=x*x/w; tx=T(x);mu=x@(tx+(-h*rho+b*rho**q)*x)/M;res=np.linalg.norm(tx+(-h*rho+b*rho**q-mu)*x)/np.sqrt(M)
 H=fields(x)[0]*2
 out={}
 for m in [0,1]:
  d=diag+m*m/(2*r*r)-h*rho+b*rho**q-mu
  l,U=eigh_tridiagonal(d,off)
  if m==0:
   assert abs(l[0])<2e-5 and l[1]>0,(l[:3],res)
   l=l[1:];U=U[:,1:]
  else:assert l[0]>0
  for sign in [1,-1]:
   v=-2*sign*h*rho+2*q*b*rho**q
   K=np.diag(l*l)+(U.T@(v[:,None]*U))*np.sqrt(l[:,None]*l[None,:])
   vals,vec=eigh(K,subset_by_index=[0,3]); f=np.sign(vals)*np.sqrt(abs(vals)); mode=U@(np.sqrt(l)*vec[:,0]); frac=np.sum(mode[r<15]**2)/np.sum(mode**2)
   out[m,sign]=(f,frac)
 print(h,b,M,R,N,profile,q,'H mu res',H,mu,res,'rms',np.sqrt(np.sum(x*x*r*r)/M),'minx',x.min(),'edge',np.sum(x[r>.8*R]**2)/M,'modes',[(k, np.round(v[0],7),round(v[1],5)) for k,v in out.items()],flush=True)
 return H,mu,res,out
cases=[(1,1,320,40,400,'gauss',2),(1,1,320,60,600,'power',2),(1,1,320,40,600,'random',2),(1.2,1,320,40,400,'gauss',2),(1,1.3,320,40*np.sqrt(1.3),400,'gauss',2),(1,1,40,30,300,'gauss',2),(1,1,40,60,600,'power',2),(1,1,1000,60,600,'gauss',2),(1,1,320,40,400,'gauss',3)]
a=[run(h,b,M,R,N,155,p,q) for h,b,M,R,N,p,q in cases]
assert all(H<0 and mu<0 and res<2e-6 for H,mu,res,_ in a)
def f(x):return np.array([x[3][0,1][0][0],x[3][1,-1][0][0]])
base=f(a[0]);print('baseline frequencies',base,'ratios',[(f(x)/base).tolist() for x in a])
assert max(np.max(abs(f(x)/base-1)) for x in a[1:3])<.001
assert np.max(abs(f(a[4])*1.3/base-1))<.001
assert np.max(abs(f(a[3])/base-1))>.2
assert all(np.all(f(a[k])<abs(a[k][1])) for k in [0,1,2,3,4,7])
assert all(np.all(f(a[k])>abs(a[k][1])) for k in [5,6])
assert np.all(f(a[6])<f(a[5]))
assert all(abs(a[k][3][j][1]-a[0][3][j][1])<.001 for k in [1,2] for j in [(0,1),(1,-1)])
assert abs(f(a[8])[0]/base[0]-1)>.05
print('final assertions passed; nine stationary solves')
~~~

RESUME HERE: manager audit linearization signs, phase projection, scaling and continuum caveats. I107 remains pending. Next distinct step: excite independently found subthreshold modes in reciprocal time dynamics, compare measured frequency and radiation leakage under perturbation amplitude refinement with the stationary eigenprediction, then retire this model as direct arithmetic generator unless a separate invariant arithmetic discriminator emerges. Do not confuse numerical eigenvalues with observed persistent nonlinear lines.

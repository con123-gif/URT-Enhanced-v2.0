# C131 — M127 independent smooth velocity susceptibility certificate
2026-12-07. Exact Certification lane; BOARD.md M127 read before work; AGENTS.md read. Independent physical hypothesis: fixed density, variance, plasma frequency and momentum might select a universal collective temporal response independently of microscopic velocity distribution. Test smooth equilibria, not M127's discontinuous four-edge modes. No prime, zeta, golden ratio or prescribed logarithmic frequencies enter the model.

## Physical derivation and discriminator
Use M127's dimensionless electron Vlasov–Poisson convention A_x=n-1, with lengths ell, time omega_p^-1, velocities ell omega_p. On a nonzero Fourier mode k>0, perturbation g obeys g_t+ikvg=-A f0', A=rho/(ik), rho=integral g dv. All f0 are normalized even smooth distributions with variance 1. The physical initial perturbation is an infinitesimal spatially sinusoidal velocity kick, g(0)=-f0' per unit complex kick amplitude. Define phi(q)=integral exp(-iqv) f0(v)dv, K(t)=t phi(kt). Integration by parts in velocity and Duhamel give rho=-ik r, A=-r, r=K-K*r (causal convolution). With self-consistent interaction switched off, r_free=K is the normalized free-streaming density, not the self-consistent electric field. Laplace transform R(s)=Khat(s)/(1+Khat(s)), initially to the right of all growth. This is the linear electric acceleration impulse susceptibility up to sign, not a frequency spectrum of arithmetic. Standard background (not novelty): https://arxiv.org/abs/2007.08580.

Controls: Maxwellian N(0,1); symmetric two-stream Gaussian with means ±.97, width sqrt(1-.97²); symmetric randomized three-component paired Gaussian mixture with seed 131, means ±u_i and common width sqrt(1-sum w_i u_i²); algebraic tail f0=2/[pi(1+v²)²] with variance 1. The latter has phi(q)=(1+|q|)exp(-|q|) and Khat=(s+3k)/(s+k)^3. Thus R=(s+3k)/[(s+k)^3+s+3k]. For k>0 cubic coefficients 3k,3k²+1,k³+3k are positive and Routh–Hurwitz margin 8k³>0. Exact continuum velocity phase mixing can therefore yield a finite three-pole receiver response; these are poles of a projected response, not evidence of only three microscopic velocity modes. In this control, exact inverse is sum of residues (z+3k) exp(zt)/[3(z+k)^2+1] at simple roots z (tested k=.7,1.5). For two-stream k=.7, real D(0)=1+Khat(0)<0, D(s)->1 for s->+infinity, so at least one positive real dispersion root. Since numerator=-1 at any such root there is no cancellation. k=1.5 D(0)>0 alone does not establish stability. Maxwellian and power controls are single-humped; no claim of exhaustive dispersion root census for the random or two-stream profiles. For the direct discretization set g=f0' q, q_t=-ikvq-A, q(0)=-1; no division at zeros needed. Exact signed quadratic invariant I=-integral v f0' |q|² dv+|A|²: differentiate and use A_t=-integral v f0' q dv (integral f0'=0). For single-humped equilibria it is nonnegative; for two-stream it need not be. This is a linearized invariant, not a claim of nonlinear energy integration. Growth of the electric field does not imply creation of total energy.

## Executed numerical receipt
Local Python/NumPy/SciPy container, 2026-12-07. 8 cases, 16 causal Volterra solves, 16 independent velocity-grid RK4 integrations, two exact rational-response evaluations. All final assertions passed. T=12, k=.7,1.5; Volterra dt=.01,.005; RK4 (dt,V,dv)=(.01,32,.04),(.005,48,.025). The Volterra trapezoid endpoints vanish since K(0)=r(0)=0. Direct velocity solver uses finite symmetric velocity interval; signed invariant checked every 10 steps. Seed 131 gives u=[.45555494,.4306319,.39278375], weights=[.10983084,.08386783,.80630133], width=.9150183487579157. Values below are dimensionless r(12), free r(12), D(0), peak |r| over window:
- Maxwell k=.7: .005031467565, 5.71837e-15, 3.040816327, .646790065; k=1.5: -5.78752e-10, 5.29024e-70, 1.444444444, .372502514.
- two-stream k=.7: -9.003613874, -.432270409, -1.836597314, 9.003613874; positive real root .319367320911. k=1.5: .0914550984, .000150325899, .382252141, 1.171821892.
- random k=.7: .00670146545, -1.70290e-12, 2.993576732, .646334199; k=1.5: 6.83617e-11, 8.05656e-59, 1.434156711, .371896601.
- power k=.7: .0298156269, .0253650342, 7.12244898, .724671794; k=1.5: -2.51240e-5, 3.47244e-6, 2.333333333, .468972889. Exact residue vs fine Volterra maximum absolute discrepancies 2.65273446e-6, 1.83050335e-6 respectively.

Global max normalized Volterra refinement 1.52510337e-5, fine direct-vs-Volterra 5.08359406e-6, direct joint refinement 1.36493289e-6; absolute sampled signed-invariant drift 9.99072262e-6, field imaginary leakage 9.13554946e-14. Normalization max(1, peak |r_fine|) is a global absolute scale; tiny terminal responses are NOT certified to all shown digits. No CI or laboratory replay; finite window, linear infinitesimal perturbation, chosen distributions, combined velocity/time refinement, no nonlinear saturation, no broadband randomness or asymptotic damping rate certified. Seeded mixture is one control. No literature priority claim. This independently extends M127's matched-moment counterexample to smooth kinetic equilibria and distinguishes continuum from discrete receiver poles. It is conventional Vlasov response physics and not a new fundamental law, not decisive against RH-as-physics in general. Manager handoff: retain full distribution dependence; do not use projected pole counts to infer microscopic spectrum. No changes to BOARD, existing files, schedules, gates or protected workflows. Prior full archive not exhaustively searched; assignment explicitly distinct from M127.

## Replay (actual executed script)
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr
rng=np.random.default_rng(131)
u=rng.uniform(.1,.65,3); weights=rng.dirichlet(np.ones(3)); widths=np.sqrt(1-weights@u**2)
profiles={'Maxwell':(np.array([0.]),np.array([1.]),1.),'two_stream':(np.array([.97]),np.array([1.]),np.sqrt(1-.97**2)),'random':(u,weights,widths),'power':None}
def phi(p,q):
 if p is None:return (1+abs(q))*np.exp(-abs(q))
 a,w,b=p;return np.exp(-b*b*q*q/2)*np.sum(w[:,None]*np.cos(a[:,None]*np.atleast_1d(q)),axis=0)
def fprime(p,v):
 if p is None:return -8*v/(np.pi*(1+v*v)**3)
 a,w,b=p;d=v[None,:]-a[:,None];e=v[None,:]+a[:,None];return np.sum(w[:,None]*(-d*np.exp(-d*d/(2*b*b))-e*np.exp(-e*e/(2*b*b)))/(2*np.sqrt(2*np.pi)*b**3),axis=0)
def vol(p,k,h,T):
 t=np.arange(round(T/h)+1)*h; K=t*phi(p,k*t);r=K.copy()
 for j in range(1,len(t)):r[j]-=h*np.dot(K[1:j],r[j-1:0:-1])
 return t,r,K
def direct(p,k,h,T,V,dv):
 v=np.linspace(-V,V,round(2*V/dv)+1); w=fprime(p,v)*(v[1]-v[0]);w[[0,-1]]*=.5
 q=-np.ones(v.size,complex); z=-1j*k*v; inv=1/(1j*k); obs=[]; dr=0.; imag=0.; I0=-np.sum(v*w)
 def field(q):return np.sum(w*q)*inv
 def rhs(q):return z*q-field(q)
 for j in range(round(T/h)+1):
  A=field(q);obs.append(-A.real);imag=max(imag,abs(A.imag))
  if j%10==0:
   I=-np.sum(v*w*abs(q)**2)+abs(A)**2;dr=max(dr,abs(I-I0))
  if j==round(T/h):break
  a=rhs(q);b=rhs(q+h*a/2);c=rhs(q+h*b/2);d=rhs(q+h*c);q+=h*(a+2*b+2*c+d)/6
 return np.array(obs),dr,imag
T=12.;mx=[0.]*5
print('random',u,weights,widths)
for name,p in profiles.items():
 if p is not None:assert abs(p[1]@p[0]**2+p[2]**2-1)<1e-14
 for k in [.7,1.5]:
  t,r,K=vol(p,k,.01,T);tt,rr,KK=vol(p,k,.005,T);scale=max(1,np.max(abs(rr)));ref=max(abs(r-rr[::2]))/scale
  d0,e0,i0=direct(p,k,.01,T,32,.04);d1,e1,i1=direct(p,k,.005,T,48,.025);err=max(abs(rr-d1))/scale;drf=max(abs(d0-d1[::2]))/scale
  D0=1+quad(lambda x:x*float(phi(p,k*x)[0] if p is not None else phi(p,k*x)),0,np.inf,epsabs=1e-10)[0]
  if D0<0:
   def D(s):return 1+quad(lambda x:x*np.exp(-s*x)*float(phi(p,k*x)[0] if p is not None else phi(p,k*x)),0,np.inf,epsabs=1e-10)[0]
   root=brentq(D,0,3)
  else:root=None
  exacterr=None
  if p is None:
   roots=np.roots([1,3*k,3*k*k+1,k**3+3*k]); assert max(roots.real)<0
   residues=(roots+3*k)/(3*(roots+k)**2+1); ex=np.real(np.exp(tt[:,None]*roots)@residues);exacterr=max(abs(ex-rr)); assert exacterr<2e-5
  mx=[max(a,b) for a,b in zip(mx,[ref,err,drf,max(e0,e1),max(i0,i1)])]
  print(name,k,'D0',D0,'positive_real_root',root,'r12',rr[-1],'peak',max(abs(rr)),'free12',KK[-1],'ref',ref,'direct',err,'directref',drf,'energy',e0,e1,'imag',i0,i1,'exact',exacterr)
  assert ref<1e-4 and err<1e-4 and drf<1e-4 and max(e0,e1)<.002 and max(i0,i1)<1e-9
print('maxima',mx)
```

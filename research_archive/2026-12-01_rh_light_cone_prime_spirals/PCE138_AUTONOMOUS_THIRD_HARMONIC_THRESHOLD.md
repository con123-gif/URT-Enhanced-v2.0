# PCE138 — autonomous third-harmonic radiation and the threshold exponent

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact leading-order radiation law and executed finite-grid controls). P1/G1 OPEN. Manager audit requested via this lane-owned note. No routine notification.

Preflight: AGENTS.md, RESEARCH_STATE opening, research log/protocol openings, continuity protocol, native CI summary opening, BOARD opening, CONE_ENERGY opening and MANUSCRIPT recent tail (through I142 pending). PCE137 full note directly resumed (commit 49caccb465404bfd101021db8eb83573bd83ba06). Integration I141–142 addresses first-order discrete boundary Floquet radiation/dark channels, not this autonomous second-order real wave harmonic and threshold scaling. Full historical transcripts/archives and current CI reconciliation incomplete. No native gate, board, workflow, registry or schedule changes. This is a separate model, not a Cathedral native operator.

## Exact conditional physical law

Use PCE137's conservative reciprocal field/material Hamiltonian
H=(||u_t||²+<u,Lu>+p²+Omega²q²+g tanh(q)<u,fu>)/2,
L=-d²/dx²+1-2b² sech²(bx), 0<b<1, e=sqrt(b/2) sech(bx), w=sqrt(1-b²). Here x=X/ell, t=c t_phys/ell; w, Omega dimensionless angular frequencies; g is dimensionless stiffness modulation. H conserved and coercive for |g|<w², Omega>0 and real |f|<=1. Set u(0)=B e, u_t(0)=0, q(0)=g(Q0+Q2), p(0)=0, B=1 in experiments. This prepared mechanical displacement removes the homogeneous oscillation only to leading order, not to all orders. The leading field U=B e cos(wt), material q=g Q+O_T(g³) with
Q=Q0+Q2 cos(2wt), Q0=-a B²/(4 Omega²), Q2=-a B²/[4(Omega²-4w²)], a=<e,fe>, Omega!=2w.
Smooth dependence on g on fixed finite time intervals, with (g,q)->(-g,-q) symmetry, yields continuum field P_c u=g² V+O_T(g⁴) in energy norm, P_c=I-|e><e|. V(0)=V_t(0)=0 and
V_tt+LV=P_c(fe)[d1 cos(wt)+d3 cos(3wt)],
d1=-B(Q0+Q2/2), d3=-B Q2/2.
This is a dynamically generated third harmonic, not prescribed zeta or prime frequencies. The exact signed baseline continuum-energy balance is dE_c/dt=-g tanh(q)<P_c u_t,P_c(fu)>; it is not always positive. The conserved full energy includes interaction energy. For leading V the signed work is <V_t, P_c(fe)> times the bracket above. In the far field of a localized profile the wave flux is -u_t u_x; we computed continuum-projected energy, NOT direct far-field flux or irreversible capture.

Darboux factorization A=d/dx+b tanh(bx), L=A†A+1-b², AA†=-d²/dx²+b². The generalized eigenfunctions psi_k=(-ik+b tanh(bx))exp(ikx)/sqrt(2pi(k²+b²)) are delta normalized, span the complement of e by the unitary map A†(AA†)^(-1/2) from free L² onto ker(A)^perp. Their squared frequency is nu²=1+k². For real f, |M(-k)|²=|M(k)|², M(k)=<psi_k,fe>=Fourier_integral(f'e)(k)/sqrt(2pi(k²+b²)) (integration by parts, smooth bounded profiles here). Therefore the exact leading coefficient is
E_c(t)=g⁴ R(t)+O_T(g⁶),
R(t)=int_0^infty |M(k)|² |d1 C_t(nu,w)+d3 C_t(nu,3w)|² dk,
C_t(v,z)=int_0^t exp(i v s)cos(z s) ds.
The factor 1/2 in oscillator energy cancels the two signs of k. This formula retains interference between the two forcing frequencies; no phase randomization.

For f=sech²(bx), a=2/3, f'e=(2/3)sqrt(b/2) (sech³(bx))'. Elementary beta Fourier integral for sech³ (substitute exp(2bx), use gamma reflection/recurrence) gives
|M(k)|²=pi k²(k²+b²)/[36 b^5 cosh²(pi k/(2b))].
Let c0=pi/(36 b³). This is suppressed at the continuum edge, not enhanced. With d3 nonzero:
- 3w<1: R(t)=O(1), by uniformly bounded C_t away from resonance.
- 3w>1: k*=sqrt(9w²-1), R(t)/t -> (pi/2)d3² |M(k*)|² 3w/k*. Proof: positive-frequency resonant term is half the integral of exp(i(nu-3w)s); its normalized modulus squared tends to 2pi delta(nu-3w) before the factor 1/4. The change of variables contributes nu/k. The other terms have bounded weighted norm and cross terms vanish after dividing by t by Cauchy-Schwarz. For the smooth rapidly decaying spectral densities here the approximate identity limit follows by splitting a neighborhood of the resonance and the complement. Thus onset is proportional to sqrt(3w-1), not universal nonzero emission at the edge.
- 3w=1: R(t)/sqrt(t) -> sqrt(pi) c0 d3². For k<=1, substitute y=k sqrt(t); nu-1=k²/(sqrt(1+k²)+1), and M²~c0 k². The leading rescaled resonant integral is c0 d3²/4 int_0^infty y² sinc²(y²/4)dy. Dominated by C y² min(1,y^-4), and k>1 contributes O(1). Integration by parts after y=2z gives integral=8 int sin²(z²)/z² dz=16 int sin(2z²)dz=4sqrt(pi). Nonresonant terms are bounded; the cross term is O(t^1/4) by Cauchy-Schwarz and is negligible after rescaling. This is a sublinear ENERGY accumulation law, not a t^-1/2 decay law or an RH statement. At exact threshold even the leading energy need not stay bounded although its average power vanishes.

Limits are ordered: coefficient at g->0 at each fixed T, THEN T->infty; no uniform-in-time expansion, no claim of full nonlinear decay or of exact periodic branch absence. Frequency shift O(g²), higher harmonics, detuned mechanical motion and eventual depletion may change full dynamics. Physical discriminant: vary b, keep B/Omega fixed in calibrated units, measure weak-coupling third-harmonic power and phase-resolved far-field flux; below threshold no secular third-harmonic power, just above onset proportional to sqrt(3w-1). At threshold, switch-on preparation gives leading sqrt(T) energy buildup rather than constant power. Independently vary f; constant f leaves the eigenmode exactly invariant even with backreaction, odd f gives a=0 and exact q=0, u=Be cos(wt) for this preparation by uniqueness. Thus the same threshold and positive energy can coexist with no radiation. Neither logarithmic spectrum nor prime statistics follow. This is conventional wave mechanics; no literature novelty or fundamental physical discovery claimed.

## Executed results

Container /tmp/pce138.py and /tmp/pce138full.py, NumPy/SciPy, OPENBLAS_NUM_THREADS=1, both exit 0. 22 spectral quadrature preparations (11 cases at two grids, three time windows each), 28 full reciprocal trajectories (7 preparations x 2 couplings x 2 grids), 14 leading-response trajectories and 14 eigensolves. All programmed assertions passed. The first attempt to start a streaming container failed before creating a script; retried synchronously. The spectral quadrature fine T=1600 values (R(T), predicted limiting rate):
w=.30 sech .00012615 / 0
.32 sech .00027183 / 0
1/3 sech .00158165 / 0 (R/sqrt(T)=.00003954125 vs exact limit .00003802778494; at T=100,400 R=.00041728,.00080271)
.34 sech .01063660 / .00000655793276149
.36 sech .01937180 / .0000120759758471
.40 sech .02579425 / .0000161287349533
.60 sech .01744189 / .0000108584728756
.60 power .01296101 / .00000808086005277
.60 random .000886171475 / .000000530253822728
.60 constant 4.16854e-27 / numerical 2.59e-30 (exact zero)
.60 odd 4.92124e-34 / numerical 3.05e-37 (exact zero).
Maximum quadrature refinement difference 2.148e-14, max analytic overlap error 1.765e-14. This refinement uses same spatial extent and FFT padding; does not certify tail truncation. No asymptotic inference from finite values; analytical limits above.

Full reciprocal model T=70, fine dx=.05 dt=.02: w/profile / E_c/g⁴ at g=.04 and .08 / independent Born response:
.30 sech .00010922,.00010882 / .0001093605809
.40 sech .00114390,.00114073 / .001144957419
.60 sech .00083871,.00083852 / .0008388166529
.60 power .00060577,.00060559 / .0006058545017
.60 random .00007420256,.00007414826 / .00007422373196
.60 constant 1.10e-21,6.59e-23 / 0
.60 odd 9.50e-22,5.94e-23 / 9.36e-31.
Max total H drift coarse 2.559e-5 fine 6.478e-6, exceeds tiny modal energy (so NOT a conservation precision certificate for radiation). Projected energy and direct independent response support weak finite-grid effect. Two spatial/time resolutions co-varied, fixed finite domain; no isolated temporal refinement. B=1, Omega=2.5, peak profile normalization, one random seed, all scales investigator selected, no fit; total initial energies differ across w/profiles/g, so not matched-energy comparisons. Small g chosen off resonance and below stiffness bound (for w=.30, discrete lambda slightly below .09 but still >.08). No independent replay, fresh CI or lab validation. No user notification warranted.

## Reproduction: spectral experiment (executed)

~~~python
import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
rng=np.random.default_rng(138); coeff=rng.uniform(.2,1,4)
O=2.5
cases=[(.30,'sech'),(.32,'sech'),(1/3,'sech'),(.34,'sech'),(.36,'sech'),(.40,'sech'),(.60,'sech'),(.60,'power'),(.60,'random'),(.60,'constant'),(.60,'odd')]
def run(w,p,dx,dk):
 b=np.sqrt(1-w*w); x=np.arange(-80,80+dx/2,dx); e=np.sqrt(b/2)/np.cosh(b*x)
 f={'sech':1/np.cosh(b*x)**2,'power':(1+x*x)**-2,'random':sum(c*(np.exp(-(x-z)**2/2)+np.exp(-(x+z)**2/2)) for c,z in zip(coeff,[0.,1.,2.,3.])), 'constant':np.ones_like(x),'odd':np.tanh(b*x)/np.cosh(b*x)}[p]
 f=f/np.max(abs(f)); a=simpson(f*e*e,x=x)
 nfft=2**19
 def ft(y):
  v=np.fft.rfft(y,n=nfft)*dx; k=2*np.pi*np.fft.rfftfreq(nfft,dx);return CubicSpline(k,v*np.exp(-1j*k*x[0]))
 F=ft(f*e);G=ft(b*np.tanh(b*x)*f*e)
 def M(k):return (1j*k*F(k)+G(k))/np.sqrt(2*np.pi*(k*k+b*b))
 q0=-a/(4*O**2);q2=-a/(4*(O**2-4*w*w));d1=-q0-q2/2;d3=-q2/2
 k=np.linspace(0,12,round(12/dk)+1);nu=np.sqrt(1+k*k);mk=M(k)
 err=0.
 if p=='sech':
  exact=np.pi*k*k*(k*k+b*b)/(36*b**5*np.cosh(np.pi*k/(2*b))**2)
  err=np.max(abs(abs(mk)**2-exact));assert err<1e-7,err
 def I(T,v):return T*np.exp(1j*v*T/2)*np.sinc(v*T/(2*np.pi))
 def C(T,v):return .5*(I(T,nu-v)+I(T,nu+v))
 vals=np.array([simpson(abs(mk)**2*abs(d1*C(T,w)+d3*C(T,3*w))**2,x=k) for T in [100,400,1600]])
 k0=np.sqrt(max(0,9*w*w-1));rate=np.pi/2*d3*d3*abs(M(k0))**2*3*w/k0 if k0>1e-7 else 0.
 if rate>1e-7: assert abs(vals[-1]/1600/rate-1)<.12,(w,p,vals,rate)
 if p in ['constant','odd']: assert vals[-1]<1e-12
 return vals,rate,err
for w,p in cases:
 a,r,e=run(w,p,.02,.0002); b,s,f=run(w,p,.01,.0001)
 print(w,p,'E',b,'rate',s,'E/T',b[-1]/1600,'refine',max(abs(a-b)),'overlap err',max(e,f),flush=True)
 assert max(abs(a-b))<1e-6
print('PASS')
~~~

## Reproduction: full reciprocal field and separate leading response (executed)

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(138);coeff=rng.uniform(.2,1,4); O=2.5
for dx,dt in [(.10,.04),(.05,.02)]:
 L=100; T=70; x=np.linspace(-L,L,round(2*L/dx)+1)[1:-1]; n=len(x)
 for w,pr in [(.30,'sech'),(.40,'sech'),(.60,'sech'),(.60,'power'),(.60,'random'),(.60,'constant'),(.60,'odd')]:
  b=np.sqrt(1-w*w);diag=2/dx**2+1-2*b*b/np.cosh(b*x)**2;off=-1/dx**2
  ev,vec=eigh_tridiagonal(diag,np.full(n-1,off),select='i',select_range=(0,0));lam=ev[0];wd=np.sqrt(lam);e=vec[:,0]/np.sqrt(dx);e*=np.sign(e[n//2])
  f={'sech':1/np.cosh(b*x)**2,'power':(1+x*x)**-2,'random':sum(c*(np.exp(-(x-z)**2/2)+np.exp(-(x+z)**2/2)) for c,z in zip(coeff,[0.,1.,2.,3.])), 'constant':np.ones_like(x),'odd':np.tanh(b*x)/np.cosh(b*x)}[pr];f/=max(abs(f));a=dx*np.sum(f*e*e)
  def op(u):
   r=diag[:,None]*u;r[1:]+=off*u[:-1];r[:-1]+=off*u[1:];return r
  def P(u):return u-e[:,None]*(dx*e@u)
  g=np.array([.04,.08]);q0=-a/(4*O**2);q2=-a/(4*(O**2-4*lam));u=np.tile(e[:,None],(1,2));v=np.zeros_like(u);q=g*(q0+q2);p=np.zeros_like(q)
  z=np.zeros((n,1));vz=z.copy();src=P((f*e)[:,None])
  def born(t,z):return -op(z)-src*(q0+q2*np.cos(2*wd*t))*np.cos(wd*t)
  def acc(u,q):return -op(u)-f[:,None]*u*g*np.tanh(q),-O**2*q-.5*g*(1-np.tanh(q)**2)*dx*np.sum(f[:,None]*u*u,axis=0)
  def energy(u,v):return .5*dx*np.sum(v*v+u*op(u),axis=0)
  def H(u,v,q,p):return energy(u,v)+.5*(p*p+O**2*q*q)+.5*g*np.tanh(q)*dx*np.sum(f[:,None]*u*u,axis=0)
  h0=H(u,v,q,p);err=0.;aa,aq=acc(u,q);az=born(0,z)
  for j in range(round(T/dt)):
   v+=dt/2*aa;p+=dt/2*aq;vz+=dt/2*az;u+=dt*v;q+=dt*p;z+=dt*vz;aa,aq=acc(u,q);az=born((j+1)*dt,z);v+=dt/2*aa;p+=dt/2*aq;vz+=dt/2*az
   if j%100==0 or j==round(T/dt)-1:err=max(err,np.max(abs(H(u,v,q,p)-h0)))
  en=energy(P(u),P(v));ref=energy(z,vz)[0];scaled=en/g**4
  print(dx,dt,w,pr,'scaled',scaled,'Born',ref,'drift',err,flush=True)
  assert err<1e-4
  if pr not in ['constant','odd']:assert abs(scaled[0]/ref-1)<.08
  else:assert max(en)<1e-19
print('PASS')
~~~

RESUME HERE: no further routine threshold sweeps. Determine whether self-generated physical scale selection is possible when radiation reacts on a slowly deformable geometry: compute leading conservative mechanical force and nonlinear bound-frequency shift with independent continuum-flux measurements; distinguish genuine dynamical pinning from simply choosing b at the edge. Review integration overlap and retire if not a discriminating candidate. No RH implication.

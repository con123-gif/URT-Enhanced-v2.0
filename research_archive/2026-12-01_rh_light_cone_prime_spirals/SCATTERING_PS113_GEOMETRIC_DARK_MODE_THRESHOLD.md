# PS113 — 2026-12-06 — geometric force, dark-mode dissolution and quartic cusp-threshold crossover

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified static metric-graph family. P1/G1 OPEN. Manager audit requested; no notification-level discovery. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD e2842edc (M124), PS112 d4ba12fefa7920c8cea3af5d6f2b0cf7aadb719b and PS110 fetched. Recovered Nov30–Dec2 conversations: modular scattering and passive boundary counterexample; logarithmic rays survive twist while arithmetic orbit relations fail; detector-dependent threshold tails; reciprocal geometry selection unresolved. Historical recovery partial, no old raw numerical receipts replayed. PS112 imposed monotone Robin softening; here opposing core stresses follow from two lengths and the radiation channel, not an imposed monotone coefficient. Related established literature: Exner–Lipovsky, J Phys A 43 105301 (2010), https://doi.org/10.1088/1751-8113/43/10/105301 ; Lee–Zworski, https://arxiv.org/abs/1602.04866 (2016), general quadratic resonance dissolution on graphs and cusp analogy. No priority claim. Prior research, board, schedules and protected workflows unchanged. No CI claim or old registry modification.

## Model and eigenbranch force

Curvature and wave-speed units R=c=1. A lossless core interval of fixed length L is cut at a into lengths a,b=L-a. Attach one semi-infinite cusp zero-mode lead at the junction. Core wave equation u_tt=u_xx; lead u_tt=u_xx-m^2 u with m=1/2. Dirichlet outer core ends, continuity and zero sum of outward derivatives at junction (Kirchhoff). This is a metric-graph surrogate, not a hyperbolic surface; the core and lead are investigator-chosen. With fixed geometry the wave action is half the sum of integral(|u_t|^2-|u_x|^2-V|u|^2), with V=0 core and m^2 lead. The positive quadratic energy and complex-field U(1) charge are conserved by cancellation of fluxes at the junction. For real time dependence exp(-i w t), outgoing lead wavenumber k=sqrt(w^2-m^2); essential spectrum w^2>=m^2=1/4. Physical frequency c*w/R, lengths R times the dimensionless ones. No zeta amplitudes or arithmetic lengths imposed.

For a bound frequency 0<w<m, lead decays exp(-sqrt(m^2-w^2)x). Kirchhoff requires
C(w,a)=w[cot(wa)+cot(wb)]+sqrt(m^2-w^2)=0.
Assume L>pi/m. On (pi/L,min(m,pi/max(a,b))) C decreases strictly, starts positive and ends negative (or negative infinity); thus a unique root. There is no lower eigenfrequency: for w<=pi/L all sine denominators positive and cot sum nonnegative, and a vertex-zero eigenmode cannot have smaller frequency. Each C_w contribution cot z-z csc^2 z is strictly negative for 0<z<pi, and the lead derivative is negative. Write r=a-L/2. At the root pi<wL<2pi, wa,wb<pi. For r>0, sin(wa)-sin(wb)=2cos(wL/2)sin(wr)<0. Hence C_r=w^2[csc^2(wb)-csc^2(wa)]<0 and w_r=-C_r/C_w<0. Reflection symmetry gives the opposite sign at r<0. The centered geometry is a strict maximum of ground frequency, despite two opposing core branches. More strongly, C_rr at r=0 is 4w^3 cot(wL/2)csc^2(wL/2)<0, so w_rr<0. For fixed magnitude J of the single circular bound-mode charge the instantaneous minimum energy is |J|w, by the oscillator energy inequality (or spectral positivity). In the adiabatic force model -|J|w_r, the centered equilibrium repels; the force sign is generated, not a prescribed response. This excludes centered ground-mode energetic selection for this graph. It does not prove full moving-junction instability or forbid stabilization by other prepared modes, kinetic/geometric forces or nonadiabatic interactions. No autonomous moving-junction solver executed; next step requires its proper variational constraints.

## Dark mode and observable threshold law

Eliminate the arm solutions (sin(w(length-x))/sin(w length) times vertex value), obtaining outgoing secular determinant
D(k,a)=w sin(wL)-i k sin(wa)sin(wb), w=sqrt(m^2+k^2).
The real-frequency reflection amplitude for incoming exp(-ikx) and reflected S exp(ikx) is S=-(F+iG)/(F-iG), F=w sin(wL), G=k sin(wa)sin(wb). Exact |S|=1 for real k away from removable zeros. At a0=jL/n (1<=j<n), w0=n*pi/L, an exact compact sine mode sin(w0 x) on the interval has node at the lead and zero lead field; outward core derivatives cancel. For w0>m it is an embedded eigenstate. At exact node the scattering pole can cancel in the reflection quotient; do not equate every determinant zero with a measured pole.

Detune a=a0+d. For w0>m set k0=sqrt(w0^2-m^2). D=(-1)^n [w0 L (w-w0)+i k0 w0^2 d^2+ higher terms]. The implicit function theorem yields w=w0-i k0 w0 d^2/L+O(d^3), with positive energy linewidth Gamma=-2 Im(w)=2 k0 w0 d^2/L+O(d^3); no strictly positive geometry-independent minimum width despite fixed cusp threshold. At central node symmetry improves remainder to O(d^4). This is a resonance pole linewidth, not an exact all-time energy decay rate.

At w0=m, choose L=n*pi/m, so the branch point itself changes the law. D is divisible by k (analytic near k=0), and D/k=(-1)^n [L k/2+i m^2 d^2+O(d^4+|k|^2+|k|d^2)] locally (the estimate can be weakened to O(d^4+|k|^2+|k||d|) without changing conclusions). D/k has a simple root at zero when d=0. IFT gives k_v=-2i m^2 d^2/L+O(d^4): the symmetry D(-conj(k),a)=conj(D(k,a)) makes the nearby unique nonzero root purely imaginary, on the outgoing unphysical sheet, not a normalizable bound eigenstate. Consequently m-w_v=2 m^3 d^4/L^2+O(d^6). At k=0 itself, the full graph has a bounded threshold solution consisting of core sine and a constant lead equal to its junction value; this is not L2 unless the junction is a node. Do not count this determinant factor as an additional ordinary scattering pole.

Define gamma=2 m^2 d^2/L, k=z gamma with fixed positive real z. Expanding F,G gives S -> -(z-i)/(z+i) as d->0, including an order-one reflection phase change in a shrinking quadratic wavenumber window (quartic frequency window). At d=0 and k->0, S->-1; for fixed small nonzero d and k->0, S->+1. Limits do not commute. Test by measuring complex reflection phase at varying lead wavenumber and mechanically displacing the junction. At central node use a separate below-threshold ground-mode preparation and measure force sign; above threshold use n=2 dark mode and measure linewidth; at exact threshold use reflection rather than interpreting a virtual pole as a decaying bound mode. Generic power-law and random core lengths preserve the quadratic law; rational node positions alone are sufficient, with no prime-selective spectrum. No new fundamental law established; threshold is not RH, and conservative wave dynamics does not imply arithmetic selection. Ordinary metric-graph resonance theory; explicit threshold coefficient and force contrast scoped to this model.

## Executed numerical certificate

Local Python/NumPy/SciPy/mpmath, 55 digits for pole/phase. Six core lengths (8, two power-law variants, three random seeded lengths 7..11). 24 off-center ground roots plus six centered and 48 finite-difference root evaluations; 18 outgoing complex resonance roots; 9 threshold virtual roots for n=2,3,4; 24 unitary reflection checks; 27 threshold phase checks. At relative offset .001: maximum linewidth relative discrepancy 1.02183558e-5, virtual shift/wavenumber relative discrepancy 1.04955838e-4, reflection complex-amplitude discrepancy 5.27955989e-5. Max force derivative absolute discrepancy 1.68169194e-11, max secular residual 6.45011015e-56, sampled unitary discrepancy rounded to zero at working precision. All assertions passed. Threshold n=2 at d/L=.001: k_v=-6.28310262347e-6 i, m-w_v=3.94773785786e-11. These are floating residuals, not certified root enclosures. No time evolution, laboratory test, or full hyperbolic PDE. Core dimensions, offsets, profiles and seed selected as controls, not fitted constants.

Reproduction (same calculations as locally executed, condensed output):
~~~python
import numpy as np
from scipy.optimize import brentq
import mpmath as mp
mp.mp.dps=55
m=mp.mpf('0.5')
def ground(L,r):
 a=L/2+r;b=L/2-r
 def f(w):return w*(1/np.tan(w*a)+1/np.tan(w*b))+np.sqrt(.25-w*w)
 w=brentq(f,np.pi/L,min(.5,np.pi/max(a,b))*(1-1e-12),xtol=1e-14)
 fr=w*w*(1/np.sin(w*b)**2-1/np.sin(w*a)**2)
 fw=sum(1/np.tan(w*z)-w*z/np.sin(w*z)**2 for z in [a,b])-w/np.sqrt(.25-w*w)
 return w,-fr/fw
def fg(k,L,a):
 w=mp.sqrt(m*m+k*k)
 return w*mp.sin(w*L),k*mp.sin(w*a)*mp.sin(w*(L-a))
def det(k,L,a):
 F,G=fg(k,L,a);return F-1j*G
def refl(k,L,a):
 F,G=fg(k,L,a);return -(F+1j*G)/(F-1j*G)
rng=np.random.default_rng(113)
Ls=[8.,8*2**.25,8*3**.25,*rng.uniform(7,11,3)]
maxg=maxwidth=maxres=maxvirt=maxunit=maxphase=0.
for L in Ls:
 w0,d0=ground(L,0);assert abs(d0)<1e-12
 prev=w0
 for r in np.array([.03,.1,.2,.35])*L:
  w,d=ground(L,r);h=1e-5*L
  err=abs((ground(L,r+h)[0]-ground(L,r-h)[0])/(2*h)-d)
  maxg=max(maxg,err);assert w<prev and d<0 and err<1e-7
  prev=w
 L=mp.mpf(str(L));w0=2*mp.pi/L;k0=mp.sqrt(w0*w0-m*m)
 for f in ['.01','.003','.001']:
  r=L*mp.mpf(f);a=L/2+r
  wp=w0-1j*k0*w0*r*r/L;kp=mp.sqrt(wp*wp-m*m)
  k=mp.findroot(lambda k:det(k,L,a),(kp,kp*(1+mp.mpf('.00001'))),tol=mp.mpf('1e-49'))
  w=mp.sqrt(m*m+k*k);err=abs((-w.imag)/(k0*w0*r*r/L)-1)
  if f=='.001':maxwidth=max(maxwidth,float(err));assert err<mp.mpf('.001')
  res=abs(det(k,L,a));maxres=max(maxres,float(res));assert res<mp.mpf('1e-40') and w.imag<0
 for w in [.51,.61,.93,1.23]:
  w=mp.mpf(str(w));S=refl(mp.sqrt(w*w-m*m),L,L*mp.mpf('.63'))
  maxunit=max(maxunit,float(abs(abs(S)-1)))
for n in [2,3,4]:
 L=n*mp.pi/m
 for f in ['.01','.003','.001']:
  r=L*mp.mpf(f);a=L/n+r;g=2*m*m*r*r/L;kp=-1j*g
  k=mp.findroot(lambda k:det(k,L,a)/k,(kp,kp*mp.mpf('1.01')),tol=mp.mpf('1e-45'))
  w=mp.sqrt(m*m+k*k);err=abs(k/kp-1);ew=abs((m-w)/(2*m**3*r**4/L**2)-1)
  res=abs(det(k,L,a));maxres=max(maxres,float(res))
  assert abs(k.real)<mp.mpf('1e-40') and k.imag<0 and res<mp.mpf('1e-40')
  if f=='.001':maxvirt=max(maxvirt,float(max(err,ew)));assert max(err,ew)<mp.mpf('.001')
  for z in [mp.mpf('.1'),mp.mpf(1),mp.mpf(10)]:
   S=refl(z*g,L,a);pred=-(z-1j)/(z+1j)
   if f=='.001':maxphase=max(maxphase,float(abs(S-pred)))
assert maxunit<1e-40 and maxphase<.001
print(maxg,maxwidth,maxres,maxvirt,maxunit,maxphase)
~~~

Manager audit request: check sign of implicit derivative and charge-minimized force; threshold secular factor and cancellation in reflection quotient; distinguish ordinary Fermi golden rule from threshold virtual state. RESUME HERE: use the moving-junction action with material coordinates (including velocity terms) or a fixed-domain movable coupling with exact reciprocal force, and test whether excited dark-state radiation creates actual restoring geometry rather than merely lifetime selection. Do not assume an adiabatic potential for an embedded resonance. No notification-level discovery or decisive broad falsification.

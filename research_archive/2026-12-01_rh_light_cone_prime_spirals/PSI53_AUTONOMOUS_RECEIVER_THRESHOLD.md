# PSI53 — 2026-12-04 — autonomous source, overlapping receiver and signed threshold crossover

Preflight: root AGENTS.md (a45bff80), RESEARCH_STATE cb6b54a1, RESEARCH_LOG 8b070977, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd opening excerpts; manager board tail M62 (e2cadbe7), SPIRAL_INTERACTIONS.md tail (63cdcb79). PSI52 exact commit 815f0ca6e9e5524f858ed13e895a562be5e5b60b recovered. Previous experiment required a prescribed continuum incident state; here a single localized excitation evolves under its own autonomous bounded Hamiltonian. No old gates/workflows/schedules changed; no CI replay, full historical transcript or full peer auxiliary audit. The user explicitly redirects this lane and excludes old Cathedral queue. Known background: surface Green function of semi-infinite chain (https://cpoli.github.io/tbkit/api/gallery/surface_greens_function.html ; actual documentation https://cpoli.github.io/tbkit/api/gallery/plot_surface_greens_function.html); no priority claim.

## Physical setup and exact signed prediction

Take two half-line tight-binding waveguides with nearest-neighbor real hopping J>0, onsite energy 0 and J respectively, attached to one source site with onsite energy epsilon J and couplings gJ,hJ. Units H/J, t=J t_phys/hbar. The initial state is one localized excitation at the source. All evolution is unitary and conservative: norm and expectation of H constant; adding a constant to H makes it positive if desired and changes only global phase. The model is implementable as a linear coupled-resonator single-excitation Hamiltonian with finite source release; fixed couplings, no mechanical recoil, no relativistic continuum causality. No prime or zeta data.

Surface resolvent of lead centered at c is Q_c(z)=[z-c-sqrt((z-c)^2-4)]/2, branch chosen Q~1/z. Schur complement:
G(z)=1/[z-epsilon-g^2 Q_0(z)-h^2 Q_1(z)].
For E inside a band's support, Q_c(E+i0)=[E-c-i sqrt(4-(E-c)^2)]/2. Source spectral density r(E)=-Im G(E+i0)/pi. Source amplitude A(t)=<0|exp(-iHt)|0>= integral exp(-iEt) dmu(E). With h=0 the second lead is disconnected. When h>0 and g>0 the band union [-2,3] has no gap, Im denominator positive in the interior, and outside it the real denominator is strictly increasing (Q'_c negative). Opposite outer-edge signs exclude exterior eigenvalues for tested parameters. For h=0, epsilon=2-g^2, 0<g<1, upper edge D(2)=0 but no atom: square-root singularity, not a simple resolvent pole. Lower edge D(-2)<0, so no atoms. Sum rules integral r=1, integral E r=epsilon, integral E^2 r=epsilon^2+g^2+h^2.

At h=0, source upper-edge resonance is prepared by epsilon=2-g^2. Writing x=2-E>0:
r(2-x) ~ 1/(pi g^2 sqrt(x)).
This yields an actual autonomous survival amplitude proportional to t^-1/2, not a prescribed incident spectrum. Source survival probability scales t^-1, not t^-1/2. The lower band edge contributes O(t^-3/2).

Now attach a second lead with overlapping band [-1,3]. Even retuning epsilon to 2-g^2-h^2/2 cannot cancel its positive escape width Gamma=sqrt(3) h^2/2. D(2)=i Gamma. On either side of E=2 the second lead is smooth. Q_0(2-x)=1-x/2-i sqrt(x)+O(x^1.5), Q_0(2+x)=1-sqrt(x)+x/2+O(x^1.5). Hence
r(2)=1/(pi Gamma),
r(2-x)=1/(pi Gamma)-g^2 sqrt(x)/(pi Gamma^2)+O(x),
r(2+x)=1/(pi Gamma)+O(x).
The lower-side cusp is NEGATIVE, upper-side square-root coefficient zero at real-part tuning. Extra open channel therefore removes the divergent threshold spectral weight even under exact retuning, not merely through detuning. Leading crossover energy x_c=Gamma^2/g^4 from competition of imaginary terms; for weak h, x_c proportional to h^4 and crossover time scale proportional to h^-4. This is a balance scale, not a fitted or proven exact temporal crossover curve.

To measure the local signed term independently of other band edges, apply a receiver frequency weight w(E)=(1-((E-2)/0.4)^2)^4 for |E-2|<0.4, zero elsewhere, C^3 and w(2)=1. The demodulated response F(t)=integral w(E) r(E) exp[-i(E-2)t]dE has
h=0: F(t) ~ C0 t^-1/2, C0=exp(i pi/4)/(sqrt(pi) g^2);
h>0: F(t) ~ C1 t^-3/2, C1=-g^2 exp(3i pi/4)/(2 sqrt(pi) Gamma^2).
Proof: smooth constant background crosses E=2 when h>0 and contributes no artificial endpoint; one-sided fractional cusp Fourier integral gives Gamma_Euler(3/2) exp(3i pi/4). Remaining local terms O(x) piecewise analytic in sqrt(x), yield O(t^-2) or faster; smooth window endpoint vanishing to order four gives no competing leading term. At h=0 the leading singularity Fourier integral uses Gamma_Euler(1/2). Distinguish spectral Gamma width from Gamma_Euler. No tag, no random-phase axiom. Full unfiltered response includes interference with other band edges; do not identify F with survival probability or claim its asymptotic valid for all times. Width and coupling directly calibratable. For physical units x_c J and characteristic time hbar/(J x_c).

Physical test: prepare a localized resonator excitation; measure source complex return and both output channels with phase reference, compare uncoupled, overlapping receiver and nonoverlap controls, tune only real resonance shift using independently measured onsite and couplings, frequency-filter the return around the first band edge, vary h and verify the cusp sign, exponent switch and predicted balance scale. Distinguish long-time asymptote from transient window; finite lead reflection, losses, receiver passband, noise and finite source bandwidth require controls. No experimental data asserted. An open receiver may remove the half-amplitude law without violating global unitarity. No arithmetic selection or universal RH interpretation.

## Executed numerical certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Six independently specified coupling pairs (ordinary, prepared golden, nearby generic power, three seeded random controls); each has a closed and overlapping receiver. 36 continuum spectral moment integrations, 36 complex return integrations and comparisons to independent finite 441-site tridiagonal eigensolutions, 12 sparse matrix exponential trajectories (5 samples each), 6 local filtered complex integrations. Maximum spectral moment discrepancy 7.251812483843878e-10, maximum normalized edge asymptotic deviation 0.0002884472249668141 at x=1e-9, maximum full return discrepancy 3.1554333891607868e-12, maximum finite propagation norm/energy/amplitude discrepancy 6.550315992298886e-14. All programmed assertions passed. No precision enclosure; no explicit finite size doubling, but agreement with infinite resolvent at t<=80 checks boundary effects for these times. Golden input deliberately selected as a control. For filtered g=.8,h=.4, ratios to analytic leading complex coefficients:
t=256: critical 1.0002765446-.0019635360i; open 1.0248555582+.1344772632i
t=1024: critical 1.0000172573-.0004902314i; open 1.0113489766+.0313120174i
t=4096: critical 1.0000010784-.0001225477i; open 1.0030938583+.0076021507i.
The balance scale x_c across six ordinary/golden/power/random controls: .014831543,.041638669,.042308757,.011924963,.022753620,.046807123. Nonoverlap control and explicit h sweep not executed; predictions for future test only.

Exact executed script:

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(531204); phi=(1+np.sqrt(5))/2
# two leads with J=1, onsite 0 and 1, respectively; line ordering left-source-right
# dimensionless H/J, t=J*t_phys/hbar

def green(E,c):
 z=E-c
 if abs(z)<=2:return (z-1j*np.sqrt(max(0,4-z*z)))/2
 return (z-np.sign(z)*np.sqrt(z*z-4))/2

def rho(E,g,h,eps):
 D=E-eps-g*g*green(E,0)-h*h*green(E,1)
 return -np.imag(1/D)/np.pi

def integral(g,h,eps,t=0,m=0):
 edges=[-2,-1,2,3] if h else [-2,2]
 out=0j
 for a,b in zip(edges[:-1],edges[1:]):
  def f(th):
   E=a+(b-a)*np.sin(th/2)**2
   return rho(E,g,h,eps)*E**m*(b-a)*np.sin(th)/2
  for part,fn in [(1,lambda E:np.cos(t*E)),(-1j,lambda E:np.sin(t*E))]:
   out+=part*quad(lambda th:f(th)*fn(a+(b-a)*np.sin(th/2)**2),0,np.pi,epsabs=2e-10,limit=1800)[0]
 return out

def finite(g,h,eps,N):
 d=np.r_[np.zeros(N),eps,np.ones(N)]
 b=np.r_[np.ones(N-1),g,h,np.ones(N-1)]
 E,V=eigh_tridiagonal(d,b,lapack_driver='stev' if N<30 else 'stemr');w=V[N]**2
 return E,w,V

sets=[('ordinary',.8,.3),('golden',1/phi,.3),('power',2**(-.7),.3)]+[(f'random{i}',rng.uniform(.5,.85),rng.uniform(.23,.4)) for i in range(3)]
maxsum=maxedge=maxfin=maxcons=0
for name,g,h in sets:
 eps0=2-g*g;eps=eps0-h*h/2;G=h*h*np.sqrt(3)/2
 # no bound outside union: D monotone, signs at exterior edges
 assert -2-eps-g*g*green(-2,0).real-h*h*green(-2,1).real<0
 assert 3-eps-g*g*green(3,0).real-h*h*green(3,1).real>0
 for hh,ee in [(0,eps0),(h,eps)]:
  for m,target in [(0,1),(1,ee),(2,ee*ee+g*g+hh*hh)]:
   v=integral(g,hh,ee,m=m).real;maxsum=max(maxsum,abs(v-target))
 # local edge asymptotic, no fitting
 x=1e-9
 crit=rho(2-x,g,0,eps0)*np.pi*g*g*np.sqrt(x)
 val=rho(2,g,h,eps);below=(rho(2-x,g,h,eps)-val)/np.sqrt(x);above=(rho(2+x,g,h,eps)-val)/np.sqrt(x)
 pred=-g*g/(np.pi*G*G)
 err=max(abs(crit-1),abs(val*np.pi*G-1),abs(below/pred-1),abs(above/pred));maxedge=max(maxedge,err)
 print(name,'g,h',g,h,'Gamma',G,'x_cross',G*G/g**4,'scaled edges',crit,below/pred,above/pred,flush=True)
 for hh,ee in [(0,eps0),(h,eps)]:
  E,w,V=finite(g,hh,ee,220)
  for t in [10,40,80]:
   v=integral(g,hh,ee,t=t);u=np.dot(w,np.exp(-1j*E*t));maxfin=max(maxfin,abs(v-u))
  # independent actual propagated state and Hamiltonian accounting
  d=np.r_[np.zeros(220),ee,np.ones(220)];b=np.r_[np.ones(219),g,hh,np.ones(219)];H=diags([b,d,b],[-1,0,1],format='csr');initial=np.zeros(441);initial[220]=1
  z=expm_multiply(-1j*H,initial,start=0,stop=80,num=5,traceA=-1j*d.sum())
  for j,zz in enumerate(z):
   maxcons=max(maxcons,abs(np.vdot(zz,zz)-1),abs(np.vdot(zz,H@zz)-ee),abs(zz[220]-np.dot(w,np.exp(-1j*E*20*j))))
print('max sum,edge,finite,conservation',maxsum,maxedge,maxfin,maxcons)
assert maxsum<1e-7 and maxedge<.005 and maxfin<1e-7 and maxcons<1e-9
# signed asymptotic measured with frequency-selective receiver: smooth compact window about E=2
# using w(E)=(1-((E-2)/.4)^2)^4 within interval (C^3 extension)
def filt(g,h,eps,t):
 def calc(a,b):
  def f(th):
   E=a+(b-a)*np.sin(th/2)**2;return rho(E,g,h,eps)*(1-((E-2)/.4)**2)**4*(b-a)*np.sin(th)/2
  return sum(c*quad(lambda th:f(th)*fn(t*(a+(b-a)*np.sin(th/2)**2-2)),0,np.pi,epsabs=1e-11,limit=2500)[0] for c,fn in [(1,np.cos),(-1j,np.sin)])
 return calc(1.6,2)+(calc(2,2.4) if h else 0)
g=.8;h=.4;G=h*h*np.sqrt(3)/2;eps0=2-g*g;eps=eps0-h*h/2
# demodulated amplitude exp(+2it) A; below-edge Fourier sign +i
C0=np.exp(1j*np.pi/4)/(np.sqrt(np.pi)*g*g);C1=-g*g*np.exp(3j*np.pi/4)/(2*np.sqrt(np.pi)*G*G)
for t in [256,1024,4096]:
 a=filt(g,0,eps0,t)*np.sqrt(t)/C0;b=filt(g,h,eps,t)*t**1.5/C1
 print('filtered t',t,'critical ratio',a,'open ratio',b,flush=True)
assert abs(a-1)<.01 and abs(b-1)<.08
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this scoped model derivation, numerical check executed locally. No broad RH-as-physics falsification, independently generated prime frequencies or fundamental discovery. Manager handoff: a physically open overlapping channel destroys the half-amplitude exponent even after reactive shift is tuned away; ordinary threshold laws are insufficient as a universal mechanism. No notification requested for routine/inconclusive models. P1 remains open.

RESUME HERE: investigate a self-consistent reciprocal multichannel system in which a symmetry or feedback removes the open-channel width without tuning the source by hand. Distinguish a symmetry-protected dark state from an actual continuum threshold resonance; independently measure leakage and coherence. Avoid repeating scalar threshold models and do not encode logarithmic or prime targets. Coordinate via manager board read only.

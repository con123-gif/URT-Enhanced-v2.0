# PS122 — aperture geometry rules out the joint zero-momentum/zero-impedance threshold in the previous horn
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped distributed-transducer model, P1/G1 OPEN. Manager audit requested. Not a notification-level discovery.
Continuity: root AGENTS read; native state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, native CI d9491a05 PASS at unrelated ed082d4. BOARD 525ad66e through M133; SCATTERING 9a87e999; PS119 0fe66180 and PS121 at commit 5818168a15bb4fc8a8165dfd4eab0febd61e4c4b read. PS121 explicitly asks whether joint threshold and impedance zero are permitted without tuning. Recovered conversation summaries Nov 30 and Dec 1 distinguish the quarter spectral threshold from pole decay, and Dec 2 cusp clock had a preparation-dependent delay law; no raw historical receipts or full transcripts recovered. Prior PSI73/108 delay work cautions against another generic dwell scan. No modifications to old queues, board, gates, workflows or schedules.

## Exact infinite-core obstruction
Use PS119/121 odd parity sector, dimensionless horn radius f(x) <= 1, radial Dirichlet interval (0,L), normalized real radial receiver p in transformed L², angular width 2pi alpha with 0<alpha<1/2, separation theta in [0,2pi], scalar outgoing lead mass m=1/2. Same contact h=1 as earlier computations (investigator-selected, NOT a geometric law). The angular operators are
A_j=-d²/dx²+j²/f²+q'/2+q²/4, q=(log f)', j>=1.
For smooth positive f on finite interval the radial part factors as (d/dx-q/2)^*(d/dx-q/2) in Dirichlet quadratic form, so A_j>=j² I even if q'/2+q²/4 is negative. In the exact hyperbolic horn f=exp(-x) the stronger bound is A_j>=j²+1/4+pi²/L². Thus no odd bare carrier can itself approach E=1/4 under these assumptions. This includes *all* radial and angular modes, not only PS121's finite truncation.

With c_j=(2/pi)sinc²(j alpha) sin²(j theta/2), where sinc(z)=sin(pi z)/(pi z), define the full background reactance (at threshold there is no need to remove a target mode)
B(E)=h-sum_(j>=1)c_j <p,(A_j-E)^(-1)p>.
If a dark target is omitted its zero weight changes nothing, or deleting a nonnegative contribution only increases B below the core spectrum. Let h_c=sum c_j <p,(A_j-1/4)^(-1)p>, h_s=sum c_j <p,A_j^(-1)p>.
Resolvent ordering gives
h_c <= (2/pi) sum_(j>=1) sinc²(j alpha) sin²(j theta/2)/(j²-1/4)
<= y - C_alpha y², y=sin(theta/2), C_alpha=(8/(3pi))(1-sinc²(alpha))>0.
The second bound follows by discarding all width suppressions except j=1, then the exact Fourier sum sum sin²(j theta/2)/(j²-1/4)=(pi/2) sin(theta/2). For verification, Fourier expanding sin(theta/2) on [0,2pi] gives sum cos(j theta)/(j²-1/4)=2-pi sin(theta/2); at theta=0 the reciprocal sum is 2, also by telescoping. All sums converge absolutely. Thus B(1/4)>=1-max_(0<=y<=1)(y-C_alpha y²)>0 at every fixed positive width, uniformly in aperture angle and radial profile. Even varying the width to zero is not enough for fixed finite cusp length L: using the stronger cusp gap reduces the j=1 term by a strictly positive multiple of y² even at alpha=0. For the general f<=1 form, the uniform width-zero limit is not claimed. Same obstruction for the monotonically narrowing power-law and bounded randomized profiles. This is a rigorous obstruction to the proposed joint threshold in the *actual previous h=1 odd-sector model*, not for all hyperbolic surfaces, j=0, arbitrary contact laws, or RH. A fixed smooth neighborhood of E=1/4 also has B bounded away from zero by continuity. An odd dark mode with lambda>=1 cannot implement the PS121 near-threshold carrier assumption at all.

## Positive-energy control and physical prediction
Total positive wave energy alone does NOT imply B(1/4)>0. If the aperture is nontrivial and the receiver normalized, 0<h_s<h_c, by strictly ordered positive resolvents (some c_j>0). Completing squares in the full contact/core form yields positivity for h>h_s, including h=h_c and small detunings on either side. The lead has a positive bulk mass term. Below threshold the decaying solution is u(x)=u(0) exp(-kappa x), E=m²-kappa², and matching is
kappa+B(m²-kappa²)=0.
On varying h=h_c+delta, let R(E)=sum c_j <p,(A_j-E)^(-1)p>. It is analytic near m² with R'>0. The pole equation is kappa+delta+R'(m²) kappa²+O(kappa^4)=0; the implicit theorem at (0,0) gives kappa=-delta+O(delta²). For delta<0 this is a normalizable subthreshold mode with E=m²-delta²+O(delta³), still E>0 for sufficiently small detuning. It is the unique bound state below m² in the port-coupled sector: sqrt(m²-E)+B(E) is strictly decreasing in E<m²; at E=0 it is positive for h>h_s, at E=m² negative for delta<0. There is no decoupled core eigenvalue there since A_j>=j². For delta>0 the pole moves to the continued sheet, kappa<0, not a normalizable bound mode. At delta=0 the constant transformed lead field is a threshold resonance, not square-integrable. The contact h_c depends on the entire measured aperture response, not a prescribed universal constant.

Reflection S=(ik+B)/(ik-B) has unit modulus on the continuum. For a fixed noncritical contact, S->-1 as k->0; at h=h_c, B(m²+k²)=-R'(m²)k²+O(k⁴) and S->+1. In the joint limit delta->0, k=|delta| v with fixed v>0, S->(iv+sign(delta))/(iv-sign(delta)). A measurable change in low-momentum reflection phase and quadratic binding energy occurs despite positive total energy on both sides. This is a generic threshold scattering transition, not a unique curvature or arithmetic law. In a laboratory horn, calibrate contact independently by low-frequency static impedance, measure phase vs propagation momentum and search for a subthreshold evanescent eigenmode. Physical squared frequency is (c/R)^2 E, inverse decay length kappa/R. Vary contact only as a deliberately detuned negative/positive control; no artificial cancellation claimed as spontaneous selection. No experimental data or independently derived physical contact h, no moving-boundary dynamics. No zeta amplitudes, prime frequencies or fitted constants enter.

## Executed certificate
Local container /tmp/ps122.py, NumPy/SciPy, exit 0. Direct radial tridiagonal resolvent solves (all radial grid modes, angular cutoff 64/128), 3 geometries x 2 grids x 4 aperture widths x 3 angles =72 configurations. 432 signed pole solves and associated reflection checks, 72 critical-phase checks. All assertions passed. h_c range .01877776258465442 to .036286554319904275; maximum two-grid absolute difference .00031829611112622197. Max relative deviation kappa/(-delta) from one 3.9602572021735227e-7; max flux defect 2.220446049250313e-16. Here delta deliberately scaled to .1,.01,.001 of the positive interval h_c-h_s, not selected by mechanics. Exact analytic bound independent of discretization; angular tail of h_c bounded by 2/[pi(J+1/2)] via telescoping (not a radial discretization error certificate). Receiver shape, geometry, contact controls, random seed, widths and angles selected by investigator; one random realization, no statistical claim. Critical h in the numerical detuning experiment is recalibrated separately in each discretization; not a continuum precision demonstration. Direct radial solves are a different computation from previous low radial-mode truncations. No independent CI or laboratory replay claimed.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import solve_banded
from scipy.optimize import brentq
rng=np.random.default_rng(119)
alphas=[(3-np.sqrt(5))/2,np.sqrt(2)-1,1/3,rng.uniform(.2,.42)]
a=rng.uniform(-.08,.08,3);b=np.array([.7,1.3,2.1]);ph=rng.uniform(0,2*np.pi,3)
assert np.sum(abs(a*b))<1
m2=.25
maxerr=maxflux=maxref=0.;lo=1.;hi=0.;count=0;ref={}
for kind in ['cusp','power','random']:
 for dx,J in [(.02,64),(.01,128)]:
  n=round(4/dx);x=dx*np.arange(1,n)
  if kind=='cusp':f=np.exp(-x);W=.25+0*x
  elif kind=='power':f=(1+x)**-2;W=2/(1+x)**2
  else:
   t=x[:,None]*b+ph;f=np.exp(-x+np.sum(a*(np.sin(t)-np.sin(ph)),axis=1));q1=-1+np.sum(a*b*np.cos(t),axis=1);q2=-np.sum(a*b*b*np.sin(t),axis=1);W=q2/2+q1*q1/4
  p=np.exp(-x)*(x<1);p/=np.linalg.norm(p)
  j=np.arange(1,J+1);D=2/dx**2+j[:,None]**2/f**2+W
  def R(E):
   out=[]
   for d in D:
    ab=np.full((3,len(x)),-1/dx**2);ab[1]=d-E
    out.append(p@solve_banded((1,1),ab,p))
   return np.array(out)
  Rm=R(m2);R0=R(0)
  assert np.all(Rm>R0) and np.all(R0>0)
  for ai,alpha in enumerate(alphas):
   for ti,theta in enumerate([np.pi,6*np.pi/7,2*np.pi*alpha]):
    w=2/np.pi*np.sinc(j*alpha)**2*np.sin(j*theta/2)**2
    hc=w@Rm;hs=w@R0;assert 0<hs<hc<1
    y=np.sin(theta/2);upper=y-8/(3*np.pi)*(1-np.sinc(alpha)**2)*y*y
    assert hc<upper+1e-10
    lo=min(lo,hc);hi=max(hi,hc)
    key=(kind,ai,ti)
    if dx==.02:ref[key]=hc
    else:maxref=max(maxref,abs(hc-ref[key]))
    for frac in [.1,.01,.001]:
     d=frac*(hc-hs)
     for sign in [-1,1]:
      h=hc+sign*d
      F=lambda k:k+h-w@R(m2-k*k)
      root=brentq(F,-2*d,2*d,xtol=1e-15)
      assert np.sign(root)==-sign and h>hs
      err=abs(root/(-sign*d)-1);maxerr=max(maxerr,err);assert err<.01
      k=d;B=h-w@R(m2+k*k);S=(1j*k+B)/(1j*k-B)
      pred=(1j+sign)/(1j-sign);maxflux=max(maxflux,abs(abs(S)-1));assert abs(S-pred)<.02
      count+=1
    k=1e-4;B=hc-w@R(m2+k*k);S=(1j*k+B)/(1j*k-B)
    assert abs(S-1)<1e-4
  print(kind,dx,J,'range hcrit',lo,hi,flush=True)
print('root count',count,'max relative momentum error',maxerr,'max flux defect',maxflux,'max grid difference',maxref,'hcrit range',lo,hi)
~~~

Manager audit: independently check factorization sign, Fourier sum, strict upper bound, positivity versus shifted positivity, and threshold pole sheet. This is a scoped decisive obstruction to PS121 joint threshold in its original model, but not a decisive falsification of the broad RH-as-physics hypothesis. RESUME HERE: retire threshold torque in the previous odd horn as direct arithmetic generator. Instead derive true geometric matching (not a chosen scalar transducer) for axisymmetric j=0 waves on a smooth capped hyperbolic horn and compare the natural Dirichlet-to-Neumann at threshold to monotone power-law and disordered caps; independent physical controls and phase predictions. Check prior SC47, PSI73/108 and board before any delay work. No more arbitrary contact detuning sweeps. Previous research and schedules unchanged.

# PS31 — 2026-12-03: spatially averaged physical wavefronts are closed-orbit signals, not prime-log arrivals

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped orbital integral and exact mismatch; P1 OPEN. Manager audit requested. No notification warranted: this is a known trace-formula structure with a new-to-this-lane physical receiver calculation, not a new fundamental law.

Continuity: read AGENTS blob 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 994bc4df (M36), PS30_LOCAL_WAVEFRONTS blob 65e14166 (commit a3c292f5dfe41db971a3c1bd98771b93821caff7), PS11 50b6b6a3, PS12 346971b2. PS30 local source point locking is displaced by generic motion. PS11 uses the heat trace for scalar vacuum force; PS12 cusp channel gives prime-log harmonics in radial k, not real time. This experiment uses spatially averaged causal unshifted sine kernel and finite receiver aperture. Board still lists earlier autonomous rotor handoff; PS23–24 already tested rotor response and subsequent notes explicitly redirect to spatial propagation, so followed PS30 resume rather than another rotor sweep. Full older transcripts and unrelated Cathedral state/queue not retrieved. No old archive or workflows modified. Standard trace formula reference https://doi.org/10.1007/s00023-024-01452-z (section 2.2.4 identifies conjugacy classes and closed geodesics); no priority claim.

## Exact observable and discriminator

On a curvature -1/ell² hyperbolic quotient, propagate real minimally coupled scalar u_tt+L u=0, L=-Delta>=0, dimensionless time t=c_wave*t_phys/ell; positive wave energy conserved. For an oriented hyperbolic conjugacy class with primitive translation length L0 and repeat L=k L0, Fermi normal coordinate r to its axis and axial coordinate a mod L0 give dmu=cosh(r) dr da, cosh d(z,gz)=cosh L+(cosh L-1)sinh² r. This follows directly from the hyperboloid distance formula. Unfold conjugacy terms to the centralizer cylinder; sum over inverse classes separately when distinct. The following is one orbital contribution, not a full cusp-regularized trace.

Use PS30 shifted universal-cover sine kernel S_A(t;d)=H(t-d)/(2pi sqrt(2(cosh t-cosh d))), A=L_operator-1/4 (notation L_operator avoids length collision). Integrate over |r|<=R and one primitive axial period. With x=sinh r, B=cosh L-1 and D=cosh t-cosh L, the exact result is zero before L, and for t>L

  F_R(t)=L0/[pi sqrt(2B)] * arcsin(min(1,sinh(R)*sqrt(B/D))).

Integrate dx/sqrt(D-Bx²); this is a geometric integration, not a prescribed oscillator spectrum. The full orbital integral F_infty=C H(t-L), C=L0/(4 sinh(L/2)). Finite transverse aperture has exactly the same shifted response until t_clip=arcosh(cosh L+B sinh² R). For a smooth compactly supported receiver weight w on the quotient, unfolding lifts it periodically to the centralizer; as t downarrow L the orbital onset height is integral_0^L0 w(a,0) da/(4 sinh(L/2)), by x=sqrt(D/B) sin(theta), dominated convergence on a compact period. No specially selected point; weight need only intersect the geodesic. Positive weight cannot cancel that positive jump. Finite spatial aperture here means integration of colocated delta-source/receiver responses over a region, not finite source spot radius. Smooth spots and finite bandwidth will smooth the fronts.

Undo shift on the universal cover, as in PS30: physical S(t)=S_A(t)-m integral_0^t s J1(m sqrt(t²-s²))/sqrt(t²-s²) S_A(s) ds, m=1/2. Finite propagation and local integrability justify interchange with orbital integration. For full aperture, Laplace transform e^(-pL)/p becomes e^(-L sqrt(p²+m²))/sqrt(p²+m²), hence physical F_infty^phys=C H(t-L) J0(.5 sqrt(t²-L²)). Same expression holds for finite R until t_clip by causality. Onset height remains C, or its weighted counterpart above. The post-onset tail is not an unstable shifted quotient wave, and the physical constant mode is not dropped. No decay rate inferred from the threshold.

**Exact falsification of direct prime-log spatially averaged return fronts on PSL(2,Z)\H.** Nonzero hyperbolic arrival times are L=2 arcosh(|tr g|/2) with integer |tr g|>=3, independent of observation position. If L=2 log n for integer n>=2, then |tr g|=n+1/n, not an integer. Thus none of these closed-orbit fronts coincide exactly with prime-power log lengths. For n>=3 the lower adjacent trace m=n has gap 2log n-2arcosh(n/2)=2/n²+O(n^-4); finite resolution can falsely identify near coincidences. For n=2 there is no lower hyperbolic trace. For a smooth compactly supported diagonal receiver, nonidentity parabolic displacements have no stationary point, and elliptic displacements have only their zero-distance critical point; pushforward of the smooth receiver by displacement is smooth at positive distances for these classes (compact support, local finite deck terms on bounded horizons), so they supply no competing positive-time jumps. Smooth hyperbolic tails and direct term cannot move jump times. This is a statement about the singular support of this geometric return observable, not about arbitrary smooth correlations, the full scattering resonances, or the cusp phase spectrum: PS12 prime-power lengths are conjugate to radial wavenumber k, not to physical frequency sqrt(k²+1/4). Arithmetic structure is already input through integer gluing; no independent prime emergence. This separation is experimentally discriminating even in an arithmetic geometry.

Controls: PS11 matched one-cusp tori at q=0 vs q=.5 have primitive lengths 2arcosh(3/2) and log 5 for the chosen generator, respectively. Same local curvature, area, topology, cusp, threshold and wave law, but at half twist that orbit has noninteger trace 6/sqrt(5), and its onset at a new time has the same universal aperture/Bessel rule. Only one orbital term compared, not a complete torus waveform. Independent hyperbolic cylinders with power-law and seeded random axial lengths give exact full nonidentity image contributions by summing the +/- repeats up to causal time, with no arithmetic required; same curvature and wave law but topology/area not matched to the torus. Physical experiment: scan equal calibrated colocated impulse source/receiver across an axis tube, integrate amplitudes with area weights, measure onset and Bessel tail before clipping, vary independently measured aperture and curvature radius, verify predicted scaling t_phys=ell*t/c_wave. Compare time positions to geometric lengths measured independently of wave data. Finite source spot size, bandwidth, losses, dispersion, overlapping arrivals and smooth background require a separate instrument study; no laboratory validation.

## Executed numerical certificate

Local container Python/NumPy/SciPy, exit 0. Two independent integrations: analytic transverse integral then time transmutation, versus pointwise time transmutation then transverse quadrature using sin substitution. 450 cases (10 primitive lengths including the two torus generator lengths, four power-law cylinder and four seeded random cylinder lengths; three repeats, three radii, five lags), 32/64 quadrature nodes. Maximum difference normalized by onset C = 5.205887535318398e-16; maximum refinement difference/C = 3.3270289014285166e-10; 180 unclipped cases agree with full Bessel response within 4.440892098500626e-16. Max relative-to-C deviation from jump at lag 1e-5 = 1.777316477924451e-5 (physical Bessel correction, not quadrature error). At base length 1.9248473002384139, unclipped windows for R=.03,.15,.5 are .0006707868495485769,.016749505384421104,.18370241590042857. Half twist length 1.6094379124341003, trace 2.6832815729997477. n² times the integer-trace gap at n=3,10,100,1000,10000: 2.451395493880251,2.030684686573636,2.000300066686833,2.000002998769901,2.000000165480742. These last values are floating checks of an exact analytic mismatch, not a proof by numerics. Cylinder sums not executed as full waveforms; individual repeat kernels checked. No full quotient trace or actual finite spot convolution executed. No interval-certified quadrature or CI claim. Apertures, lag grid and control lengths selected before comparison, not fitted constants.

Reproduction (executed logic):
~~~python
import numpy as np
from scipy.special import j0,j1
from numpy.polynomial.legendre import leggauss
from math import pi
def quad(n):
 x,w=leggauss(n);return (x+1)/2,w/2
def shifted(t,L,L0,R):
 if t<=L:return 0.
 A=2*np.sinh((t+L)/2)*np.sinh((t-L)/2);B=2*np.sinh(L/2)**2
 return L0/(pi*np.sqrt(2*B))*np.arcsin(min(1.,np.sinh(R)*np.sqrt(B/A)))
def trans(t,L,L0,R,n):
 if t<=L:return 0.
 v,w=quad(n);M=.5;B=2*np.sinh(L/2)**2
 s0=np.arccosh(np.cosh(L)+B*np.sinh(R)**2)
 def integrand(s):
  Q=np.sqrt((t-s)*(t+s));return M*s*j1(M*Q)/Q*np.array([shifted(x,L,L0,R) for x in s])
 b=min(t,s0);val=(b-L)*np.dot(w,integrand(L+(b-L)*v)) if b>L else 0.
 if t>s0:
  u=np.sqrt(t-s0)*v;val+=np.sqrt(t-s0)*np.dot(w,2*u*integrand(s0+u*u))
 return shifted(t,L,L0,R)-val
def direct(t,L,L0,R,n):
 if t<=L:return 0.
 v,w=quad(n);A=2*np.sinh((t+L)/2)*np.sinh((t-L)/2);B=2*np.sinh(L/2)**2
 th=np.arcsin(min(1.,np.sinh(R)*np.sqrt(B/A)));ang=th*v;u=np.sqrt(A/B)*np.sin(ang)
 r=np.minimum(np.arccosh(np.cosh(L)+B*u*u),t)
 x=np.sqrt(t-r)[:,None]*v[None,:];s=r[:,None]+x*x
 Q=np.sqrt(np.maximum(0,(t-s)*(t+s)));rat=np.where(Q>0,j1(.5*Q)/np.maximum(Q,1e-300),.25)
 kernel_jac=x/(2*pi*np.sqrt(np.sinh(r[:,None]+x*x/2)*np.sinh(x*x/2)))
 corr=np.sqrt(t-r)*np.sum(w[None,:]*.5*s*rat*kernel_jac,axis=1)
 jac=np.sqrt(A/B)*np.cos(ang)
 return 2*L0*th*np.dot(w,1/(2*pi*np.sqrt(2*B))-jac*corr)
rng=np.random.default_rng(20261203);base=2*np.arccosh(1.5)
lengths=[base,np.log(5),*(base*np.arange(1,5)**.65),*rng.uniform(1.2,5.,4)]
maxdiff=maxref=maxfull=maxjump=0.;N=clips=0
for L0 in lengths:
 for k in [1,2,3]:
  L=k*L0;C=L0/(4*np.sinh(L/2))
  for R in [.03,.15,.5]:
   for lag in [1e-5,.01,.15,.8,2.]:
    t=L+lag;a=trans(t,L,L0,R,32);b=trans(t,L,L0,R,64);c=direct(t,L,L0,R,64)
    maxdiff=max(maxdiff,abs(b-c)/C);maxref=max(maxref,abs(b-a)/C);N+=1
    if np.sinh(R)**2>=2*np.sinh((t+L)/2)*np.sinh((t-L)/2)/(2*np.sinh(L/2)**2):
     maxfull=max(maxfull,abs(b/C-j0(.5*np.sqrt((t-L)*(t+L)))));clips+=1
    if lag==1e-5:maxjump=max(maxjump,abs(b/C-1))
print(N,clips,maxdiff,maxref,maxfull,maxjump)
assert maxdiff<1e-8 and maxref<1e-8 and maxfull<1e-10
n=np.array([3.,10.,100.,1000.,10000.]);print(n*n*(2*np.log(n)-2*np.arccosh(n/2)))
for R in [.03,.15,.5]:print(R,np.arccosh(np.cosh(base)+(np.cosh(base)-1)*np.sinh(R)**2)-base)
print(base,np.log(5),2*np.cosh(np.log(5)/2))
~~~

RESUME HERE: P1 OPEN. Retire direct identification of spatially averaged closed wavefront arrivals with prime-power logarithms, even on modular geometry. No new physical law; threshold, local transport and closed-orbit topology demonstrably distinct from arithmetic cusp harmonics. Next prioritize an actual physical mechanism for multiplicative composition of paths with measurable conservation, not a further known trace formula or calibrated receiver sweep. Manager: audit separation of cusp k spectrum from causal spatial average and decide whether to retire this lane of geometric readout; align next task with current physics discovery board. No changes to schedules, earlier research or physical gates.

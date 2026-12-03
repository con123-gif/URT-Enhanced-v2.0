# PS30 — 2026-12-03: local hyperbolic return wavefronts and displacement-sensitive arithmetic multiplicities

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact shell identity, wavefront prediction and executed model quadratures; P1 OPEN. For manager audit, not a claim of fundamental law or an RH result. Continuity: read root AGENTS (8db0201d), CONTINUITY_PROTOCOL (61459cfd), BOARD (27d4a1a3, M35), SCATTERING (9a87e999), PS10 (fc82c2db), PS11 (50b6b6a3), PS12 (346971b2), PS13, PS17–22 headers, PS29 (bbfabaa1), PS29_LOCAL_ACTUATORS (commit c3fa17431c8bbdb76ccb31e55ddcab0b56c829fa), directory listing. PS9–10 concern cusp horocycle returns and global gluing; PS11 closed-orbit trace; PS29 finite local inversion. This is distinct: local source/receiver finite-time wavefronts of the continuum positive scalar wave operator, and perturbing only source location, not metric, material or global gluing. Board still lists prior rotor task already attempted PS23–24; latest directive and PS29 resume prioritize spatial propagation. Earlier full transcripts and all old Cathedral state/logs not recovered; no changes to old files, gate, board, workflows or schedule. No literature priority claim: arithmetic hyperbolic circle counts are known, see Chatzakos, Kurlberg, Lester, Wigman, On the distribution of lattice points on hyperbolic circles, https://arxiv.org/abs/2009.10546 (abstract checked); Petridis/Risager local average, https://doi.org/10.1007/s00209-016-1749-z (abstract checked). Physical receiver formulation below is a scoped model prediction.

## Independent dynamics and local observable

Take curvature radius ell, unit wave speed c_wave in physical units, dimensionless t=c_wave*t_phys/ell. Spatial quotient PSL(2,Z)\H with ds²=(dx²+dy²)/y²; real scalar wave u_tt+L u=0, L=-Delta>=0 with its natural self-adjoint orbifold realization. E=(1/2) integral (u_t²+|grad u|²)dmu conserved for finite-energy initial data. Delta impulse is a distributional Green probe, not itself finite energy; finite smooth localized initial velocity and receiver are the physical approximation, with separately calibrated source/detector responses. No zeta amplitudes, primes or RH in the PDE. The continuum spectral threshold 1/4 does not exclude the zero constant mode; do NOT replace L by L-1/4 in actual quotient dynamics.

By local finiteness of deck transforms in a bounded ball and finite propagation speed, the sine propagator kernel S_L(t;z,z) is a sum of H² sine kernels at r_g=d(z,gz) for g in PSL, up to the finite causal horizon. This is an exact distributional periodization for the invariant scalar field, with the orbifold measure normalization (at i the stabilizer contributes twice, not divided out); a finite patch at a cone point is a different experiment from a point probe. No boundary reflection sign for this invariant scalar choice. At each nonzero arrival r, the leading front of a single image is H(t-r)/(2pi sqrt(2 sinh r) sqrt(t-r)), plus O(sqrt(t-r)). Derive from flat two-dimensional wave front 1/(2pi sqrt(t²-r²)) and radial transport factor U=(r/sinh r)^1/2, satisfying 2 U'/U=1/r-coth r. Equivalently use the exact shifted universal-cover kernel H(t-r)/(2pi sqrt(2(cosh t-cosh r))) and undo the shift below. Earlier wavefront terms are smooth near this isolated positive arrival. Thus if N_z(r)=#g at exactly r, the dimensionless front measurement is

   lim_(h downarrow 0) pi sqrt(2 sinh r)/sqrt(h) * integral_r^(r+h) S_L(t;z,z) dt = N_z(r).

The contribution of any bounded earlier tail is O(sqrt(h)) after this scaling. This is an ideal *amplitude* observable, not a squared-intensity law. Same gain and sign for each returning image follow from the scalar deck-invariant kernel, not an assumed random phase. Real apparatus requires finite source/receiver width, bandwidth, losses, dispersion, and calibration; no such hardware tested. At t=0 formula inapplicable.

At z=i, for g=[[a,b],[c,d]], det=1, 2 cosh r_g=S=a²+b²+c²+d². Let u=a+d,v=b-c,x=a-d,y=b+c. Then u²+v²=S+2, x²+y²=S-2, and u=x mod 2,v=y mod 2. Conversely these two circle equations and parities give one integer determinant-one matrix. For S even each pair has the same forced coordinate parity (both odd or both even); for S odd each pair has one odd coordinate and one even, exactly half the combinations obey matching parity. Quotient by g~-g (no fixed matrix) gives the exact deck-multiplicity formula, writing R2(j)=#ordered signed integer pairs summing in squares to j, R2(0)=1:

   N_i(arcosh(S/2))=R2(S-2)R2(S+2)/2 for even S>=2,
                    R2(S-2)R2(S+2)/4 for odd S>=3.

At S=2 it gives the two stabilizer elements; positive fronts only use S>2. S is integer, and empty shells are frequent: S±2 must both be sums of two squares. The classical sum-of-two-squares criterion imposes parity of valuations at primes 3 mod 4. Hence local front counts can express a precise arithmetic multiplicative restriction without programming a zeta amplitude, but the modular identifications already supply integer matrices. This is not arithmetic emerging from generic physical laws, nor is it the prime-only logarithmic spectrum. In fact it is an additive shifted correlation of R2 functions, not the earlier cusp totient count. The count formula itself is established arithmetic, not a novelty claim.

## Independently test spatial displacement, same system

For z=x+iy let B_z=[[sqrt(y),x/sqrt(y)],[0,1/sqrt(y)]] sending i to z. The entries of B_z^-1 g B_z are a-cx, (b+(a-d)x-cx²)/y, cy, d+cx. Thus its squared Frobenius norm is 2 cosh r_g(z). For path x=eps,y=1+kappa eps and nonzero r0,

   d r_g/d eps at 0 = [(a-d)(b-c)+kappa(c²-b²)]/sinh(r0).

This is an observable first-order peak splitting independent of any frequency fit. Globally |r_g(z)-r_g(i)|<=2 delta where delta=d(z,i) by triangle inequality and isometry. So every shell diameter is <=4 delta, independently of length and group. Integer grid spacing between adjacent S up to Smax is >=1/sqrt(Smax²-4); sufficient no-overlap condition is 4 delta < 1/sqrt(Smax²-4), before instrument broadening. Long return times worsen resolution exponentially since S~exp(r). Generic displacements split the fixed-center coincidences, but inverse pairs g,g^-1 have equal lengths at every z; other exact symmetries may remain. No assertion of complete simple generic spectrum. Physical prediction: measure colocated source/receiver arrival peaks at i and at independently measured offsets, compare splitting slopes and calibrated leading amplitudes; no change in bulk curvature, conserved energy or continuum threshold. This probes geometry beyond the one-port transfer function.

Control: flat rectangular torus return lengths L sqrt(n²+alpha² m²), with power-law counting growth, translation invariant; hyperbolic cylinder generated by one axial translation of length L, at perpendicular offset r0 has cosh d_n=1+cosh²(r0)(cosh(nL)-1), same local curvature but different global topology and area. For L=arcosh(3/2) (match first positive modular length), the on-axis cylinder has integer 2cosh(nL) by recurrence A_(n+1)=3 A_n-A_(n-1), A_0=2,A_1=3. Thus even exact integer shell locking is not a sufficient diagnostic of modular arithmetic. L chosen as a matched control, not a selected fundamental frequency. Its multiplicities only two on nonzero shells, unlike the modular count. Generic randomized torus aspect and cylinder offsets are further controls, not area/topology matched. Random receiver offsets on original modular quotient *are* exact same metric controls.

## Executed continuum wave quadrature and exact finite orbit counts

Local Python /tmp/ps30.py (NumPy/SciPy), exit zero. Enumerate all PSL matrices with S<=2048, not a word-depth sample: choose a>0 or a=0,b=1 as canonical sign; a>0 d=(1+bc)/a integral, otherwise b=1,c=-1 and arbitrary d. Bounds |entries|<=floor(sqrt(Smax)) are complete. Independently enumerate R2 by two integer coordinates. Exact assertions for all 2047 S from 2 through 2048: 6114 matrices, 209 occupied shells (including zero), 1838 empty, maximum count 96 at S=1158. For fixed nonzero cohort S<=512, 1544 deck terms, 70 different arrival times at center. This cohort is fixed across offsets, NOT an exact fixed-time horizon after movement. At eps=.002, .02, .1, numerical distinct arrival counts 788,788,780 (merge tolerance 1e-9, not certified distinct); maximum shell split .0085262342,.0849656236,.4178687243 versus bounds .0085268851,.0849849413,.4186330935. At eps=1e-6 the max derivative residual 2.2335e-6; independent complex Mobius action distance check max residual 2.931e-14. Fraction of fixed cohort with 2cosh(r) within .02 of an integer fell from 1 to .09197,.05570,.04663 for those three offsets. Four seeded random receiver positions yield fractions .05959,.03821,.04987,.03756 and 788 numerical arrival clusters each. This arbitrary .02 statistic is descriptive not a fitted physical constant or p-value. Six flat torus controls (aspects 1,1.5 and four seeded draws) yield 74–136 return paths within the center horizon, near-integer fractions .1622–.2941. Six hyperbolic cylinder offsets (0,.3 and four random draws) give 12 paths, on-axis fraction 1, off-axis fractions 0 or 1/6. Counts differ due to distinct areas/topologies; not a statistical test for classification.

Actual continuum single-image unshifted sine kernel computed as follows. Let A=L-1/4 on H², m=1/2. The exact constant-potential transmutation is

  S_(A+m²)(t)=S_A(t)-m integral_0^t s J1(m sqrt(t²-s²))/sqrt(t²-s²) S_A(s) ds.

Can verify by Laplace transformation in t: the elementary Bessel transform integral_s^infty e^(-pt) J0(m sqrt(t²-s²))dt=e^(-s sqrt(p²+m²))/sqrt(p²+m²) (p>0), differentiated in s, gives integral_s^infty e^(-pt) m s J1(...)/sqrt(t²-s²)dt=e^(-ps)-e^(-s sqrt(p²+m²)). Inserting into the convolution yields resolvent (p²+m²+A)^-1. On H² S_A has kernel H(t-r)/(2pi sqrt(2(cosh t-cosh r))); use r>0 and stable sinh factorization, substitute s=r+u² and t=r+v² to remove endpoint singularities. This does NOT evolve an unstable shifted quotient; actual L positive. For 208 positive occupied radii, h=.01,.0001,.000001, 32- and 64-node nested Gauss quadratures give maximum per-image normalized front-limit discrepancy .0071713291, .000071850075, .0000007185144 respectively; maximum relative quadrature refinement discrepancy 5.19e-16 (not an interval bound). 1248 single-image integrated kernel quadratures, plus 20 scalar spectral transmutation checks including A=-.25; all assertions pass. Multiplying by exact shell count gives contribution of current arrival; this did not simulate prior-tail subtraction, finite aperture, or a full waveform, especially for closely spaced late arrivals. No lab validation and no instrument sensitivity budget. Relative refinement does not prove all continuum assumptions; kernel formula is analytic. Controls and eps/h/threshold selected by investigator, no fit to arithmetic outputs.

Reproduction (same executed logic, reduced print statements):

~~~python
import numpy as np
from math import isqrt
from collections import Counter
from scipy.special import j1
from numpy.polynomial.legendre import leggauss
Smax=2048; M=isqrt(Smax); mats=[]
for a in range(M+1):
 for b in range(-M,M+1):
  for c in range(-M,M+1):
   if a:
    if (1+b*c)%a:continue
    ds=[(1+b*c)//a]
   elif b==1 and c==-1:ds=range(-M,M+1)
   else:continue
   for d in ds:
    if a*a+b*b+c*c+d*d<=Smax:mats.append((a,b,c,d))
g=np.array(mats,dtype=np.int64); S=np.sum(g*g,axis=1);assert np.all(g[:,0]*g[:,3]-g[:,1]*g[:,2]==1)
r2=Counter(x*x+y*y for x in range(-isqrt(Smax+2),isqrt(Smax+2)+1) for y in range(-isqrt(Smax+2),isqrt(Smax+2)+1) if x*x+y*y<=Smax+2)
C=Counter(S);pred={s:r2[s-2]*r2[s+2]//(2 if s%2==0 else 4) for s in range(2,Smax+1)}
assert all(C[s]==pred[s] for s in pred)
print(len(g),len(C),Smax-1-len(C),max(C.items(),key=lambda x:x[1]))
cohort=(S>2)&(S<=512); a,b,c,d=g[cohort].T; s=S[cohort];t0=np.arccosh(s/2);kappa=.37
v=((a-d)*(b-c)+kappa*(c*c-b*b))/np.sinh(t0)
def times(x,y):
 return np.arccosh(np.maximum(1,((a-c*x)**2+((b+(a-d)*x-c*x*x)/y)**2+(c*y)**2+(d+c*x)**2)/2))
def measure(x,y):
 t=times(x,y); delta=np.arccosh(1+(x*x+(y-1)**2)/(2*y)); split=max(np.ptp(t[s==j]) for j in np.unique(s)); q=np.abs(2*np.cosh(t)-np.rint(2*np.cosh(t))); clusters=1+np.count_nonzero(np.diff(np.sort(t))>1e-9)
 assert max(abs(t-t0))<=2*delta+1e-10
 return len(t),clusters,split,4*delta,np.mean(q<.02)
for eps in [1e-6,.002,.02,.1]:
 t=times(eps,1+kappa*eps); print(eps,measure(eps,1+kappa*eps),max(abs((t-t0)/eps-v)))
print(measure(0,1));rng=np.random.default_rng(20261203)
for x,y in zip(rng.uniform(.02,.1,4),rng.uniform(.95,1.12,4)):print(x,y,measure(x,y))
z=.1+1.037j; w=(a*z+b)/(c*z+d); direct=np.arccosh(1+abs(z-w)**2/(2*z.imag*w.imag))
print(max(abs(direct-times(z.real,z.imag))))
assert max(abs(direct-times(z.real,z.imag)))<1e-10
L=np.arccosh(1.5); Tmax=np.arccosh(256); cut=int(np.ceil(Tmax/L)); n=np.arange(-cut,cut+1); nx,ny=np.meshgrid(n,n);mask=(nx!=0)|(ny!=0); nx,ny=nx[mask],ny[mask]
def control(label,t):
 t=np.sort(t[(t>0)&(t<=Tmax)]); q=np.abs(2*np.cosh(t)-np.rint(2*np.cosh(t))); print(label,len(t),1+np.count_nonzero(np.diff(t)>1e-9),np.mean(q<.02))
for aspect in [1.,1.5,*rng.uniform(1.1,2,4)]:control('flat torus '+str(aspect),L*np.sqrt(nx**2+(aspect*ny)**2))
for r in [0.,.3,*rng.uniform(.1,.7,4)]:control('hyperbolic cylinder '+str(r),np.arccosh(1+np.cosh(r)**2*(np.cosh(n*L)-1)))
m=.5
def nodes(n):
 z,w=leggauss(n);return (z+1)/2,w/2
def int_front(r,h,n):
 v,w=nodes(n); u=np.sqrt(h)*v; t=r+u*u
 def shifted_times_jac(u):
  return u/(2*np.pi*np.sqrt(np.sinh(r+u*u/2)*np.sinh(u*u/2)))
 base=shifted_times_jac(u)
 U=u[:,None]*v[None,:]; ss=r+U*U
 Q=np.sqrt(np.maximum(0,(u[:,None]**2-U*U)*(t[:,None]+ss)))
 kernel=m*ss*j1(m*Q)/Q
 correction=u*np.sum(w[None,:]*kernel*shifted_times_jac(U),axis=1)
 return np.sqrt(h)*np.dot(w,base-2*u*correction)
rs=np.arccosh(np.array(sorted(C.keys()))[1:]/2)
for h in [1e-2,1e-4,1e-6]:
 out=np.array([int_front(r,h,32) for r in rs]); ref=np.array([int_front(r,h,64) for r in rs]); normalized=out*np.pi*np.sqrt(2*np.sinh(rs))/np.sqrt(h)
 print(h,len(rs),max(abs(normalized-1)),max(abs(out-ref)/abs(ref)))
 assert max(abs(out-ref)/abs(ref))<1e-10 and max(abs(normalized-1))<2*h
v,w=nodes(64)
for A in [-.25,0,.1,1,10]:
 for t in [.1,1,3,10]:
  def sine(A,t):
   if A==0:return t
   if A<0:return np.sinh(np.sqrt(-A)*t)/np.sqrt(-A)
   return np.sin(np.sqrt(A)*t)/np.sqrt(A)
  ss=t*v;Q=np.sqrt(t*t-ss*ss); val=sine(A,t)-t*np.dot(w,m*ss*j1(m*Q)/Q*sine(A,ss))
  assert abs(val-sine(A+m*m,t))<1e-10
print('20 scalar spectral transmutation controls succeeded')
~~~

RESUME HERE: P1/G1 OPEN. This exact local arithmetic observable is not spontaneous arithmetic; global arithmetic identification and special probe placement remain input. Retire integer arrival locking as sufficient evidence (matched cylinder counterexample) and generic one-port inversion sweeps. Next determine whether a *spatially averaged* finite-aperture two-point receiver retains any multiplicative shell correlation without selecting the modular symmetry center, versus same-curvature nonarithmetic covers; use actual finite-aperture wave convolution and control for background/density, or stop if only known hyperbolic lattice point asymptotics. No repeat fixed-source orbit counting or rotor. Manager audit requested for point-source normalization and resolution bound. No user notification warranted.
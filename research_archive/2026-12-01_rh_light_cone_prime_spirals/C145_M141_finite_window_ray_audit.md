# C145 — independent finite-window physical ray audit of M141
2026-12-07; Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite numerical certificate and scoped identity. P1/G1 OPEN. Manager handoff, fulfilling the specific M141 finite-window ray-direction quadrature assignment (BOARD blob 4886325004fdb5a361d7d313b2dc2ad3ac8dbf60). C144 is separate prior waveguide work; M127/M128 already treated in C131/C132 per C144. Read AGENTS, board, relevant C144, first sections of state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd. No new native Cathedral CI assertion, no registry or prior file edits. Historical retrieval is not exhaustive.

## Physical hypothesis and independent verification
In a free, conservative flat torus of area one, can finite-time receiver sampling create apparent primitive-return fractions differing from the long-time coprimality ratio? M141 used complete detector passages grouped by central winding distance, then proved an O(1) finite-window correction. Test actual clipped ray trajectories, not another gcd enumeration.

Unit speed c=1, receiver radius eps=.1, disjoint translated disks. For a winding vector v and uniform direction e(theta), d=v·e, b=det(e,v). The duration of detection in [0,R/c] is exactly
D_v(theta,R) = [min(R,d+sqrt(eps²-b²))-max(0,d-sqrt(eps²-b²))]_+/c
when |b|<eps and d>0, otherwise zero. Since disks are disjoint, all nonzero-image durations sum to actual detector dwell excluding the initial disk. Energy Mc²/2 is conserved for each trajectory. The primitive subset tags images by gcd of winding coordinates, not exact periodicity of a generic initial direction.

Independently integrate in radial-first order: at radius r the angular probability of disk v of length L is (2/pi) asin(sqrt((eps²-(r-L)²)/(4rL))) on L-eps<r<L+eps, zero otherwise. Integrating this in dr/c up to R must equal angular-average clipped-ray dwell. Both are geometric calculations of an actual finite-time receiver observable. No zeta amplitudes or prime frequency inputs.

If F(R) denotes the sum of COMPLETE passages for images L<=R, the exact discrepancy is supported only on |L-R|<eps (endpoints have measure zero), with |actual-F| bounded by the sum of complete dwell for those edge images. The same holds for any subset including primitive ones. Signs can differ; even for a fixed shape, short-time observation does not estimate the limiting primitive fraction reliably. This is consistent with M141, not a new fundamental law.

## Executed results
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1; 15 windows in three matched-area geometries (square, aspect parameter a=2^(3/2), randomized a=1.604148385415409 with seed 141), including before/after repeated axial return. Two independent integration orders, for total and primitive-tagged dwell. All assertions passed, including finite-window edge bounds and monotonicity. Maximum absolute cross-method discrepancy 1.3600232051658168e-15; maximum relative discrepancy 8.55156034247624e-15; maximum absolute actual-minus-complete dwell .006064117367204764.
Selected rows (shape, R, actual total/primitive, complete total/primitive, edge difference total/primitive):
- square 1.03: .01396098/.01396098, .02002509/.02002509, -.00606412/-.00606412.
- square 1.925: .03491344/.03417609, .03417609/.03417609, +.000737353/0.
- square 2.075: .04347260/.03417609, .04417921/.03417609, -.000706611/0.
- square 6.03: .16908141/.11684426, .16892257/.11565076, +.00015884/+.00119350.
- power 6.03: .19634653/.11778656, .19679675/.11903248, -.00045022/-.00124592.
- random 6.03: .17280234/.11583078, .17241473/.11583078, +.00038761/0.
At the early square window, using complete passages overstates actual dwell by about 43.4% relative to actual dwell. This discrepancy is detector truncation, not extra physical modes. At a short window the primitive fraction can be 1. These are expected durations averaged over directions, not Monte Carlo samples or laboratory observations.

Limitations: specified flat torus, uniform direction preparation, ideal receiver, three selected shapes (one random draw), short windows, shared geometry across quadratures, no independent laboratory or CI replay; no claim about chaotic isolated orbits or long-time wave spectra. Manager: accept the finite-window correction within M141's scope; no evidence of emerging arithmetic spectrum and no substantial new fundamental physical discovery. No notification. RESUME: await new distinct manager assignment or test a local conservative perturbation only if not overlapping manager's next task.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
from math import pi
rng=np.random.default_rng(141)
a_random=float(np.exp(rng.uniform(-1,1)))
eps=.1; c=1.; z,w=leggauss(48);u=(z+1)*pi/4; w=w*pi/4

def vectors(a,R):
 b=1/a
 m,n=np.meshgrid(np.arange(-int((R+eps)/a),int((R+eps)/a)+1),np.arange(-int((R+eps)/b),int((R+eps)/b)+1),indexing='ij');m=m.ravel();n=n.ravel();x=a*m;y=b*n; L=np.hypot(x,y);mask=(L>0)&(L<=R+eps); return x[mask],y[mask],L[mask],np.gcd(abs(m[mask]),abs(n[mask]))==1

def dwell_radial(L,R):
 # At radius r, angular fraction subtended by receiver disk is acos((r²+L²-eps²)/(2rL))/pi.
 # Stable half-angle formula avoids subtracting nearly equal cosines.
 lo=L-eps;hi=min(R,L+eps)
 if hi<=lo:return 0.
 def f(r):return 2*np.arcsin(np.sqrt(max(0.,(eps**2-(r-L)**2)/(4*r*L))))/(pi*c)
 return quad(f,lo,hi,epsabs=3e-13,epsrel=3e-11,limit=100)[0]

def dwell_ray(x,y,L,prim,R):
 # Integrate actual ray intersection time after clipping at ct=R; disks are disjoint.
 theta=np.arctan2(y,x)%(2*pi); half=np.arcsin(eps/L)
 points=[0.,2*pi]
 for t,h,d in zip(theta,half,L):
  points.extend([(t-h)%(2*pi), (t+h)%(2*pi)])
  if d-eps<R<d+eps:
   q=2*np.arcsin(np.sqrt(max(0.,(eps**2-(R-d)**2)/(4*R*d))))
   points.extend([(t-q)%(2*pi),(t+q)%(2*pi)])
 points=np.unique(points)
 def f(t,p):
  along=x*np.cos(t)+y*np.sin(t); cross=y*np.cos(t)-x*np.sin(t)
  h=np.sqrt(np.maximum(0.,eps**2-cross**2))
  active=(abs(cross)<eps)&(along>0)&p
  return np.sum(np.maximum(0.,np.minimum(R,along[active]+h[active])-np.maximum(0.,along[active]-h[active])))/(2*pi*c)
 # Split at tangencies and endpoints; adaptively integrate each angular interval.
 vals=[]
 for p in [np.ones(len(L),dtype=bool),prim]:
  vals.append(sum(quad(lambda t:f(t,p),l,h,epsabs=1e-12,epsrel=1e-9,limit=100)[0] for l,h in zip(points[:-1],points[1:])))
 return np.array(vals)

def full(L):
 return 2*eps**2/(pi*c*L)*np.sum(w*np.cos(u)**2/np.sqrt(1-(eps*np.sin(u)/L)**2))

maxdiff=0.; maxrel=0.; maxedge=0.; rows=0; maxbound=0.;maxmon=0.
for name,a in [('square',1.),('power',2**1.5),('random',a_random)]:
 assert 2*eps<min(a,1/a)
 # Include both sides of a detector edge near axial return at 2*a and generic cutoffs.
 radii=sorted(set([1.03,3.17,6.03,2*a-.075,2*a+.075]))
 prev=np.zeros(2)
 for R in radii:
  x,y,L,p=vectors(a,R)
  vals=np.array([dwell_radial(d,R) for d in L]); rad=np.array([vals.sum(),vals[p].sum()]); ray=dwell_ray(x,y,L,p,R)
  allfull=np.array([full(d) for d in L]); within=L<=R; fsum=np.array([allfull[within].sum(),allfull[within&p].sum()]); edge=abs(L-R)<eps+1e-12
  bound=np.array([allfull[edge].sum(),allfull[edge&p].sum()]); diff=rad-fsum
  assert np.all(abs(diff)<=bound+2e-11)
  assert np.all(rad>=prev-2e-11);prev=rad
  assert np.allclose(rad,ray,rtol=2e-8,atol=2e-10)
  assert np.all(rad>=0) and rad[1]<=rad[0]+1e-12
  maxdiff=max(maxdiff,np.max(abs(rad-ray)));maxrel=max(maxrel,np.max(abs(rad-ray)/np.maximum(rad,1e-12)));maxedge=max(maxedge,np.max(abs(diff)));rows+=1
  print(name,'R',round(R,9),'images',len(L),'edge',sum(edge),'finite',rad,'full',fsum,'edge bound',bound,'delta',diff,flush=True)
print('rows',rows,'maxabs',maxdiff,'maxrel',maxrel,'max edge delta',maxedge)
~~~

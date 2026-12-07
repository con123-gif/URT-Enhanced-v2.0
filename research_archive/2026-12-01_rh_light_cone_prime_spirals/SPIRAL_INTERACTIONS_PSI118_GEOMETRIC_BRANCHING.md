# PSI118 — geometric branching and independently variable periodic-ray lengths
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped geometric derivation and local certificate; P1/G1 OPEN. Manager handoff. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 3525a638 (M131), owned main tail PSI21, PSI117 commit 1330f7d0fe5b18d9b92b57533826fc737de05979 read. Board searches billiard/branching/periodic orbit: M75 stationary collision clocks and M131 piston distinct. Auxiliary archives and full transcripts not exhaustively retrieved. Latest native CI 0d38108e PASS at f018ec5 05:55 UTC unrelated. Literature: Gaspard and Alonso Ramirez, Phys Rev A 45, 8383 (1992), https://doi.org/10.1103/PhysRevA.45.8383 (abstract checked); three-disk escape and Ruelle resonances established, no priority claim.

Three static equal-radius hard disks, centers c_i, radius r. Assume each center's distance to the segment joining the other two exceeds 2r and pair distances exceed 2r. Unit-speed elastic particle, kinetic energy conserved (fixed walls exchange momentum, not work). Branching describes possible itineraries of different initial rays, not physical splitting. No prime or zeta labels, prescribed recurrence lengths, or fits.

For any cyclic word w of m>=2 unequal adjacent labels, minimize L=sum_i |x_(i+1)-x_i| over the product of corresponding closed disks. Compactness and convexity give existence and sufficient first-order conditions. The sum of the two unit vectors toward neighbors at any minimizer cannot vanish: otherwise the point lies in the convex hull of the other disks, excluded by no-eclipse (including both neighbors on one disk). Thus each point is on its boundary and its outward normal equals the normalized sum by KKT; both directions have equal positive normal cosine, the specular reflection condition. Segments avoid the endpoint disks by convexity, and the third by no-eclipse. Conversely physical periodic orbits satisfy these sufficient conditions. If two minimizers differ, their midpoint is a minimizer with at least one coordinate strictly inside a disk, contradiction. Unique orbit for each itinerary up to starting point. Primitive cyclic words correspond to primitive oriented orbits (reversal counted separately unless cyclically equivalent).

A=J_3-I_3 has eigenvalues 2,-1,-1, so tr A^m=2^m+2(-1)^m. Primitive oriented cycle count P_m=(1/m)sum_(d|m) mu(d) tr A^(m/d), by counting rooted repeats. P_m~2^m/m independently of geometry. With a=min center distance-2r and b=max center distance+2r, ma<=L<=mb. Physical time T=L/v at speed v. Primitive count N(T) obeys sum_(m<=vT/b)P_m<=N(T)<=sum_(m<=vT/a)P_m, giving exponential growth-rate bounds v log2/b<=liminf log N(T)/T<=limsup<=v log2/a. No claim of exact entropy or prime asymptotic. Generic exponential primitive proliferation is not identification of log primes.

Radius discriminator: write x_i=c_(w_i)+r n_i, |n_i|<=1. Unique minimizer depends continuously on r (compactness/uniqueness). Comparing minima using old/new optimizers bounds finite difference above/below by partial differences, yielding dL/dr=-2 sum_i cos(theta_i)<0, theta_i outgoing angle to normal. dT/dr=(dL/dr)/v. Two-bounce periods exactly 2(|c_i-c_j|-2r)/v; ratios generally change on scalene triangles despite unchanged grammar and energy.

Phase diagnostic (unit weights, not actual wave trace): F(k)=sum_w exp(ikL_w) at fixed m. (1/(2K))int_(-K)^K |F|²=P_m+sum_(w!=u) sinc(K(L_w-L_u)). Only exactly equal lengths persist at K->infty. Time reversal and symmetry supply degeneracy. For m=2 equilateral off-diagonal limit exactly 6, scalene distinct sides exactly 0 despite P_2=3. Thus branch count alone cannot specify signed cancellation. Actual wave trace requires stability, amplitude, Maslov phase and detector calibration; k is inverse length.

Executed Python/NumPy container /tmp/psi118.py exit 0. 127 primitive words per geometry m=2..9 counts [3,2,3,6,9,18,30,56], 1905 solved cycles incl. finite-difference radii +/-1e-5, max reflection error 1.279e-13, max radius derivative error 3.646e-10. 1.5 million rays, common seed 118, uniform initial disk and boundary angle, uniform sine outgoing angle. Final max speed squared residual 3.775e-15. Initial ray code failed speed assertion; corrected unit normals, snapped contact position to boundary and excluded immediately previous convex disk (cannot physically re-hit before another reflection). Original thresholds unchanged. Counts are at least n subsequent hits, not time escape rates. Each equal-energy ray retains energy even after escape. Sparse long-bounce counts; no asymptotic fit.

Results: two-bounce lengths; m=9 length range; ordered off-diagonal pairs numerically within 1e-10 (not proved exact); finite off-diagonal sum K=10000; survivor counts from 300000:
- Equilateral r=.12: [1.52,1.52,1.52]; [6.94054907,7.07268397]; 488; 529.42748; [23121,2887,374,45,6,1,0].
- Equilateral r=.22: [1.12,1.12,1.12]; [5.23263193,5.47955654]; 488; 492.67934; [42779,10810,2737,730,199,45,12,4].
- Golden sides 1,1,phi r=.12: [2.75606798,1.52,1.52]; [7.58871611,11.29351641]; 152; 174.88724; [19979,2025,218,28,5,0].
- Power coordinate sqrt(2) r=.12: [1.52,2.45938769,2.59245830]; [7.95426853,11.16784653]; 56; 55.99162; [17868,1740,163,17,1,0].
- Random r=.12: [1.52,2.54753131,2.31065207]; [7.85717167,10.93607351]; 56; 55.34674; [18109,1777,203,15,2,0].
Equilateral variation changes first-hit energy fraction .07707 to .14260 without changing grammar. No special arithmetic behavior.

Replay (same operations, thresholds, seeds; simplified printing):
```python
import numpy as np
from itertools import product
from math import sqrt,pi
def words(m):
 for w in product(range(3),repeat=m):
  if any(w[i]==w[i-1] for i in range(m)):continue
  if any(m%d==0 and w==w[:d]*(m//d) for d in range(1,m)):continue
  if w==min(w[j:]+w[:j] for j in range(m)):yield w
def cycle(c,r,w):
 C=c[np.array(w)];x=C.copy()
 for it in range(300):
  u=np.roll(x,-1,axis=0)-x;ell=np.linalg.norm(u,axis=1);u/=ell[:,None]
  f=u-np.roll(u,1,axis=0);n=f/np.linalg.norm(f,axis=1)[:,None];y=C+r*n
  if np.max(abs(x-y))<2e-14:x=y;break
  x=y
 else:raise RuntimeError('iteration')
 u=np.roll(x,-1,axis=0)-x;ell=np.linalg.norm(u,axis=1);u/=ell[:,None];n=(x-C)/r;v=np.roll(u,1,axis=0)
 err=np.max(abs(v-2*np.sum(v*n,axis=1)[:,None]*n-u));cos=np.sum(u*n,axis=1)
 assert err<1e-10 and min(cos)>0
 return ell.sum(),-2*cos.sum(),err
def rays(c,r,seed,N=300000):
 rng=np.random.default_rng(seed);j=rng.integers(0,3,N);prev=j.copy();a=rng.uniform(0,2*pi,N);n=np.column_stack((np.cos(a),np.sin(a)));s=rng.uniform(-1,1,N)
 v=n*np.sqrt(1-s*s)[:,None]+s[:,None]*np.column_stack((-n[:,1],n[:,0]));x=c[j]+r*n;counts=[];err=0
 for k in range(8):
  d=c[None,:,:]-x[:,None,:];b=np.einsum('ijk,ik->ij',d,v);disc=b*b-np.sum(d*d,axis=2)+r*r;t=b-np.sqrt(np.maximum(disc,0))
  t[(disc<0)|(t<1e-9)]=np.inf;t[np.arange(len(x)),prev]=np.inf
  j=np.argmin(t,axis=1);dt=t[np.arange(len(x)),j];hit=np.isfinite(dt);x=x[hit]+dt[hit,None]*v[hit];v=v[hit];j=j[hit]
  n=x-c[j];n/=np.linalg.norm(n,axis=1)[:,None];x=c[j]+r*n;prev=j;v-=2*np.sum(v*n,axis=1)[:,None]*n
  counts.append(len(x))
  if len(x):err=max(err,float(np.max(abs(np.sum(v*v,axis=1)-1))))
  if not len(x):break
 assert err<1e-8 and all(a>=b for a,b in zip(counts,counts[1:]))
 return counts,err
phi=(1+sqrt(5))/2;rng=np.random.default_rng(118)
profiles=[('eq1',np.array([[0.,0.],[1.,0.],[.5,sqrt(3)/2]]),.12),('eq2',np.array([[0.,0.],[1.,0.],[.5,sqrt(3)/2]]),.22),('golden',np.array([[0.,0.],[phi,0.],[phi/2,sqrt(1-phi**2/4)]]),.12),('power',np.array([[0.,0.],[1.,0.],[.4,2**.5]]),.12),('random',np.array([[0.,0.],[1.,0.],[rng.uniform(.3,.7),rng.uniform(.7,1.4)]]),.12)]
W={m:list(words(m)) for m in range(2,10)}
assert [len(W[m]) for m in range(2,10)]==[3,2,3,6,9,18,30,56]
for name,c,r in profiles:
 for i in range(3):
  a,b=c[(i+1)%3],c[(i+2)%3];d=b-a;t=np.clip((c[i]-a)@d/(d@d),0,1);assert np.linalg.norm(c[i]-a-t*d)>2*r
 maxerr=maxder=0.;data={}
 for m,ws in W.items():
  ls=[]
  for w in ws:
   L,der,err=cycle(c,r,w);p=cycle(c,r+1e-5,w)[0];q=cycle(c,r-1e-5,w)[0]
   maxder=max(maxder,abs((p-q)/2e-5-der));maxerr=max(maxerr,err);ls.append(L)
  data[m]=np.array(ls)
 assert maxder<1e-6
 l=data[9];delta=l[:,None]-l[None,:];exact=np.sum(abs(delta)<1e-10)-len(l)
 print(name,data[2],min(l),max(l),exact,np.sum(np.sinc(10000*delta/pi))-len(l),maxerr,maxder,rays(c,r,118))
```
Physical test: calibrated static disks, fixed speed, independent timing of short periodic trajectories and equal-energy ray preparations. Change radius without changing grammar, measure derivative and survival. No laboratory validation, independent audit or CI for this calculation. Geometry externally fixed, paths generated by optical extremization; chosen controls, one random draw. No RH-specific law. RESUME HERE: retire static itinerary counts as arithmetic evidence, investigate reciprocal moving scatterers selecting recurrence ratios with full energy ledger. Manager audit requested for minimizer uniqueness and radius derivative. No changes to previous research, gates, schedules or shared board. No routine notification.

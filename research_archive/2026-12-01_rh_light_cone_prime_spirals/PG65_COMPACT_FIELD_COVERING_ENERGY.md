# P-G65 — 2026-12-04 — compact-field covering composition and energy discrimination

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped energy bound and smooth-sector obstruction); P1/G1 OPEN. Manager handoff in this file. Root AGENTS, state and protocol excerpts, continuity protocol, BOARD M65 (blob db127a7e6086265b4473adb0c286b92da9180331), PRIME_GEOMETRY (c633efb86fb11afc81cf054021b7eac90838d17e) topic hits and tail, PG64 commit 13c9c8f75f8543b4973689e32549d6b59d8bd46b diff header read. Earlier P-G14 holomorphic vortex coverings already have multiplicative map degree but additive flux energy and no factorization history; prior hyperbolic return coverings and nodal-domain counts also not dynamical prime generators. This new scoped experiment concerns an independently observable energy floor and coupled smooth compact fields on a flat torus, not a new covering identity. Full prior transcripts and all auxiliary archives not retrieved. Retire PG64 tuned scattering as sufficient arithmetic mechanism per M65. No edits to manager board, old project, gates, workflows or schedules.

## Local physical model

Two compact phases theta=(theta1,theta2) with each angle mod 2pi on a rectangular periodic sheet. Dimensionless coordinates x,y in [0,2pi); physical lengths 2pi L0/sqrt(r), 2pi L0 sqrt(r), r>0. Time in L0/c, common phase stiffness kappa and inertia giving wave speed c in the linear isotropic medium; energies below normalized by kappa(2pi)^2/2, with common constant area. Let theta=W (x,y)^T+u with W integer 2x2 and smooth real periodic lift u. Local derivative-coupled Hamiltonian
H=average[|theta_t|^2+F+lambda F^2/2], F=r|theta_x|^2+r^(-1)|theta_y|^2, lambda>=0 dimensionless (physical quartic length coefficient divided by L0^2). Equations theta_tt=sum_i partial_i [(1+lambda F) r_i partial_i theta], r_i=(r,1/r). Periodic integration proves energy conservation; independent shifts conserve mean momenta. This is a chosen effective phase-only medium, not a derivation of a material or fundamental field law.

The winding matrix consists of four period integrals of dtheta/(2pi), constant under any smooth time-dependent compact phase evolution (differentiate and integrate the exact derivative dtheta_t). Degree n=(2pi)^(-2) integral det(Dtheta) dxdy=det W, using periodicity and cancellation of the exact two-form du1 wedge du2. It is an independently measurable signed Jacobian integral, not a prime factor assignment. For n>0 all n are admissible (e.g. diag(n,1)); for negative n reverse orientation. Composition of prepared maps multiplies degrees, W(g composed with f)=Wg Wf. Pointwise multiplication of U(1) phases instead adds W, with determinant cross terms. Smooth time evolution cannot implement composition that changes degree; even degree-preserving changes of W are prohibited. This holds for arbitrary local smooth dynamics, not just the Hamiltonian above. Phase slips, zeros of amplitudes, defects or extra topology require a different model; no claim about them.

## Exact energy discriminator and why it is not prime selection

Set W=[[a,b],[c,d]], columns w1,w2. Periodicity gives average F=r|w1|^2+|w2|^2/r+average[r|u_x|^2+|u_y|^2/r]. The static minimum in a fixed W sector is the affine configuration by positivity and Jensen, with H_min=f(F0), F0=r(a^2+c^2)+(b^2+d^2)/r, f(v)=v+lambda v^2/2. The same ordering holds for any strictly increasing convex f, including power law f(v)=v^p, p>=1. There is a universal lower bound F0>=2n:
F0-2n=(sqrt(r)a-d/sqrt(r))^2+(sqrt(r)c+b/sqrt(r))^2.
At r=1 equality iff d=a,b=-c, i.e. the integer conformal maps, n=a^2+c^2. The number of such matrices is the number of ordered signed representations of n as a sum of two squares. By the classical sum-of-two-squares theorem (Durham Number Theory III, section 3, https://www.maths.dur.ac.uk/users/jack.g.shotton/Teaching/number-theory/notes.html), equality iff primes 3 mod 4 have even exponents. Hence the physical energy floor is attained for 5 and 9 and 49 but not 3 or 6, despite no primality input to the PDE. This is inherited Gaussian-integer geometry, not universal primality selection. On the conformal subset composition multiplies F0/2 and degree (complex integer multiplication), but costs energy rather than being a conserved dynamical operation. For irrational r^2 equality is impossible for n>0: equality implies d=ra,b=-rc; r irrational, hence a=c=0 (indeed irrational r suffices); alternatively orthogonal integer columns with norm ratio r^2 would require rational r^2. Static gap is positive for each n since bounded energy admits finitely many W; no uniform gap in n claimed. At r=1 a nonzero gap in F0 is an integer at least one. These are ensemble minima over disconnected sectors; a single smooth autonomous trajectory does not explore those sectors.

Independent wave observable: linearize about an affine state. For Fourier wavevector k=(kx,ky) in Z², K(k)=(1+lambda F0)(r kx²+ky²/r)I+2lambda vv^T, v=r kx w1+ky w2/r. Squared frequencies are eigenvalues of K, positive for k!=0, with the two branches homogeneous of degree two in k. Thus frequencies along rays are ordinary acoustic linear harmonics, not log n or zeta modes. There is no arithmetic factorization-driven phase cancellation or half-critical energy line. Neither the energy floor nor the integer topology provides such a law.

## Executed certificate (local Python/NumPy, not CI or lab)

Enumerated 4,100,625 integer matrices (including rejected determinants), all degree minima 1..128 for eight r values. Exact bound used: for each n construct a=floor(sqrt n), c=1,d=round(n/a),b=ad-n; any matrix better than its F0 has every entry bounded by sqrt(F0/min(r,1/r)); common B=22 for the tested r. Equality counts matched direct integer sum-of-squares counts for every degree; 54 of 128 attain floor. At r=2^(1/4) smallest observed gap 0.002448824201749744 (finite range only). Other six controls' smallest gaps 0.00222222222223, 0.00253521126763, 0.000172018055324, 0.00205360925816, 0.00113643554855, 0.000595078229217. At r=1 samples (degree, excess, multiplicity): (2,0,4),(3,1,0),(4,0,4),(5,0,8),(6,1,0),(7,1,0),(9,0,4),(10,0,8),(11,1,0),(12,1,0),(13,0,8),(15,1,0),(25,0,12),(49,0,4),(65,0,16),(127,1,0),(128,0,4).

Executed 32 autonomous finite-difference Hamiltonian trajectories on 20² lattice, quartic interaction and linear controls, randomized Fourier initial phases with power-decaying coefficients, fixed winding lifts, two timesteps. Maximum relative energy error 3.6212360543519395e-7; triangulated degree drift 1.7763568394002505e-15; timestep refinement difference in mean square periodic displacement 1.3027520396325623e-7. All programmed assertions passed. The degree computation uses oriented triangles of piecewise-linear lifts, not an uncorrected forward difference determinant; topology conservation is built into fixed lift and cannot be called emergent. No spatial grid convergence check or amplitude-phase-slip dynamics executed. Code reproduced below.

```python
import numpy as np
from math import isqrt,pi
rng=np.random.default_rng(651204)
NQ=128
rs=[1.,2**.25,.72,1.42,*rng.uniform(.75,1.4,4)]
U=[]
for n in range(1,NQ+1):
 a=isqrt(n);d=round(n/a);b=a*d-n;U.append((a*a+1,b*b+d*d))
U=np.array(U)
B=int(np.ceil(np.sqrt(max(np.max(r*U[:,0]+U[:,1]/r)/min(r,1/r) for r in rs))))
V=np.arange(-B,B+1); c,d=np.meshgrid(V,V,indexing='ij'); c=c.ravel();d=d.ravel()
mins=np.full((len(rs),NQ+1),np.inf);count=np.zeros(NQ+1,dtype=int); checks=0
for a in V:
 for b in V:
  q=a*d-b*c; sel=(q>=1)&(q<=NQ)
  qq=q[sel]; x=a*a+c[sel]**2;y=b*b+d[sel]**2
  for j,r in enumerate(rs):np.minimum.at(mins[j],qq,r*x+y/r)
  np.add.at(count,qq,(x+y==2*qq).astype(int));checks+=len(q)
q=np.arange(1,NQ+1);target=np.array([sum(a*a+b*b==n for a in range(-isqrt(n),isqrt(n)+1) for b in range(-isqrt(n),isqrt(n)+1)) for n in q])
assert np.array_equal(count[1:],target)
assert np.array_equal(mins[0,1:]==2*q,target>0)
assert np.all(mins[:,1:]>=2*q-1e-10)
assert np.all(mins[1,1:]>2*q+1e-10)
print('B',B,'matrix checks',checks,'conformal degrees',sum(target>0),'minimum irrational gap',min(mins[1,1:]-2*q),'random min gaps',[float(min(row[1:]-2*q)) for row in mins[2:]])
print('samples',[(int(n),float(mins[0,n]-2*n),int(count[n])) for n in [2,3,4,5,6,7,9,10,11,12,13,15,25,49,65,127,128]])
def run(W,r,lam,N,dt,seed):
 h=2*pi/N; x=np.arange(N)*h;X,Y=np.meshgrid(x,x,indexing='ij');R=np.random.default_rng(seed)
 u=np.array([sum(.04/(1+j*j)*np.cos(j*X+(j%3+1)*Y+R.uniform(0,2*pi)) for j in range(1,5)) for a in range(2)])
 p=np.array([sum(.02/(1+j*j)*np.sin((j%3+1)*X+j*Y+R.uniform(0,2*pi)) for j in range(1,5)) for a in range(2)])
 def grad(u):return W[:,0,None,None]+(np.roll(u,-1,axis=1)-u)/h,W[:,1,None,None]+(np.roll(u,-1,axis=2)-u)/h
 def calc(u,p):
  gx,gy=grad(u);F=r*np.sum(gx*gx,axis=0)+np.sum(gy*gy,axis=0)/r
  fx=(1+lam*F)*r*gx;fy=(1+lam*F)*gy/r
  force=(fx-np.roll(fx,1,axis=1)+fy-np.roll(fy,1,axis=2))/h
  E=np.mean(np.sum(p*p,axis=0)+F+lam*F*F/2)
  cross=lambda a,b:a[0]*b[1]-a[1]*b[0]
  diag=gx+np.roll(gy,-1,axis=1)
  Q=np.mean((cross(gx,diag)+cross(diag,gy))/2)
  return force,E,Q
 f,E0,Q0=calc(u,p);err=qe=0.;frames=[]
 for i in range(round(1.6/dt)):
  p+=dt*f/2;u+=dt*p;f,_,_=calc(u,p);p+=dt*f/2
  if (i+1)%round(.2/dt)==0:
   _,E,Q=calc(u,p);err=max(err,abs(E/E0-1));qe=max(qe,abs(Q-Q0));frames.append(np.mean(u*u))
 assert err<1e-5 and qe<1e-10 and abs(Q0-round(np.linalg.det(W)))<1e-10
 return np.array(frames),err,qe
err=qe=conv=0.; runs=0
for W in [np.array([[2,-1],[1,2]]),np.array([[3,0],[0,1]]),np.array([[3,0],[0,3]]),np.array([[2,1],[1,4]])]:
 for r,lam in [(1.,0.),(1.,.05),(2**.25,.05),(float(rng.uniform(.75,1.4)),.12)]:
  a,e1,q1=run(W,r,lam,20,.01,7);b,e2,q2=run(W,r,lam,20,.005,7)
  err=max(err,e1,e2);qe=max(qe,q1,q2);conv=max(conv,np.max(abs(a-b)));runs+=2
assert conv<1e-6
print('runs',runs,'max relative energy error',err,'max degree drift',qe,'max time refinement observable error',conv)
```

## Physical discrimination and handoff

Prepare two separately phase-resolved compact fields on a periodic rectangular wave platform, with independently calibrated linear stiffness, nonlinear gradient response and geometry. Measure four winding integrals, signed degree, static energy, and small-amplitude acoustic dispersion independently. In an isotropic square, the affine winding matrices for degree 5 or 9 can reach the predicted energy floor; degree 3 cannot. An irrational calibrated aspect r eliminates exact saturation, with finite experimental precision limiting discrimination for large degree; the phase-only approximation must be checked against slips and amplitude fluctuations. No assumption of relaxation between distinct winding matrices; each must be prepared independently. No laboratory realization established. No fitted constants; r, lambda, grid, initial spectra and W chosen as controls, not derived constants. No physical spacetime identification or fundamental RH law. No substantial new fundamental discovery or decisive broad falsification, so no notification.

Next: if pursuing topology, introduce amplitude dynamics allowing local phase slips, and determine whether conservation of independently measurable flux or charge can permit a multiplication event without external preparation or hidden winding assignment. Distinguish from prior holomorphic map composition; if no such observable exists in the model, retire that model as a sufficient arithmetic mechanism. Independent audit requested of winding integrals, energy bound, dispersion and discrete degree readout.
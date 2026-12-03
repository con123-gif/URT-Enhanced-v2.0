# PS42 — autonomous angular deformation: exact channel protection and measured release flux
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped selection rule and finite numerical model; P1 OPEN. Manager independent audit requested. No routine user notification.

Continuity: root AGENTS read; separate AGENTS absent (404). CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c; BOARD through M48 blob 50fe37dcfcb796c135b959f90c0cdc6b04ee6f81; SCATTERING.md 9a87e9996518b22effdd7c7beec0081ad5611d57; PS40 fe3431e483ceaab869b8a5bc19fbdbc02f80f5ed; PS41 at commit 0c8d294a171065a66717e7afced379c0c55debaf. Follow PS41's explicit continuation rather than board's older frozen relative rotor assignment (reported done PS8/22/24). Historical transcripts and unrelated Cathedral ledgers not exhaustively recovered. Prior evidence, gates and schedules unchanged. Background: Hsu et al., Bound states in the continuum, Nature Reviews Materials 1, 16048 (2016), https://doi.org/10.1038/natrevmats.2016.48 ; established symmetry-protected BIC physics, not a novelty claim.

## Exact physical selection rule
Use intrinsic cylindrical surface metric dx²+R(x,theta,Q)² dtheta², R=exp(a f(x)+Q(t) b(x,theta)), b=f(x) cos(r theta), r positive integer, compact f. x=x_phys/ell, t=c t_phys/ell, radius measured in ell, energy in E0. Ideal scalar wave and one mechanical shape coordinate (not moving-wall fluid or full elastic PDE). Hamiltonian
H=P²/(2I)+I Omega² Q²/2+1/2 integral [p²/R+R u_x²+u_theta²/R] dx dtheta.
Canonical u_t=p/R, p_t=partial_x(R u_x)+partial_theta(R^-1 u_theta); Qdot=P/I,
Pdot=-I Omega² Q+1/2 integral b[p²/R-R u_x²+u_theta²/R] dx dtheta.
Exact energy balance follows by differentiating H, subject to regular solutions and vanishing exterior flux. Wave flux along x is -R u_t u_x, along theta is -u_t u_theta/R; local wave power from motion is -Qdot b[p²/R-R u_x²+u_theta²/R]/2. Mechanical work cancels spatially integrated wave power. No external prescribed Q trajectory.

For every Q, the wave operator and the canonical mass commute with rotation theta -> theta+2pi/r. The Fourier subspaces m congruent to j modulo r are invariant for the wave with any given Q(t), because R and R^-1 contain only angular harmonics divisible by r. This continues to hold along the self-consistent trajectory: the scalar mechanical equation changes Q but never the angular symmetry of the coefficients. Assuming uniqueness of regular wave solutions, no forbidden-sector amplitude can emerge from zero. For real initial cos(m theta) data the invariant union is the two classes +m and -m. The zero angular channel is therefore identically absent if r does not divide m, even for nonadiabatic deformation and energy exchange. If r divides m, coupling is allowed, not guaranteed (additional reflection symmetry or cancellations can forbid it). For several prescribed deformation coordinates with angular indices r_j, replace r by gcd(r_j) as a common symmetry; not a claim of generic coupling sufficiency.

Flat exterior thresholds are omega²=m². PS41's axisymmetric m=1 trapped eigenvalue lies strictly between zero and one; it is embedded in the full m=0 continuum. For static sufficiently small Q and r>=2 the union of classes excludes m=0 and its lowest exterior threshold is >=1. The isolated eigenvalue(s) within those sectors remain below their threshold by continuity of the positive quadratic forms under bounded smooth compact geometry changes. In motion, frequency sidebands can enter higher channels: exact exclusion of m=0 does NOT imply absence of all leakage, an infinite lifetime, a resonance width, or a zeta critical line. This is a symmetry invariant, not a spectral-gap inference. Composite r=4 protects m=1 exactly as prime r=2,3; no arithmetic selection. The angular symmetry family is built into the geometry; it is not generated independently by the dynamics.

For r=1 and m=1, Q0=P0=0 with pure cos(theta) displacement and momentum is an invariant axisymmetric-geometry solution, since the quadratic wave force has angular orders 0,2 and its projection on cos(theta) vanishes. Rotation by pi maps Q to -Q and initial displacement to its negative; combine with wave sign reversal to get the same initial wave and opposite Q0. The zero-channel exterior energy is even in Q0. For a finite-dimensional discretization at fixed finite observation time smooth dependence and vanishing zero-channel amplitude at Q0=0 imply exterior zero-channel energy O(Q0²), with leading coefficient not necessarily nonzero. This is a finite-time result, not an asymptotic resonance width.

## Executed physical model experiment
Local Python NumPy/SciPy. Conservative node/edge energy discretization on x in [-32,32], periodic theta, Dirichlet x endpoints. Coarse dx=.25, ntheta=24, dt=.025; refined dx=.125, ntheta=48, dt=.0125. T=24. Positive compact envelope f=(1-(x/2)^2)_+^3 times exp(-(x/2)^2), unity (power control), or 1+sum c_j cos((j+1)pi x/2+.23j), seeded random coefficients [ .00933517,.04644490,-.04028904,.05768630 ]. a=.35, I=1, Omega=.35. Prepare grid-native axisymmetric m=1 bound eigenvector, then set Q0=.16 (or amplitude control), P0=0, wave momentum zero, normalize initial potential to .1. Thus prepared trapped mode is not an eigenmode of the deformed geometry; no claim of spontaneous excitation or spontaneous choice of deformation symmetry. Autonomous subsequent Q,P from the reciprocal Hamiltonian, not a prescribed sinusoid. Finite angular grid resolves r=1,2,3,4 and each divides both angular grid sizes, so selection is also exact on the lattice; roundoff tests validate implementation, not independent evidence of the analytical rule.

Measure mean angular displacement b0 and velocity w0 in flat exterior. Discrete E_ext = pi dx sum(w0² + edge strain²) on the two exteriors, assigning cut edge to exterior. Independently integrate outward flux 2pi(w0[jl+1] e[jl] - w0[jr] e[jr]), cuts at x=±8, e[j]=(b0[j+1]-b0[j])/dx. This follows by differentiating discrete node/edge exterior energy; fixed end velocity zero. Compare independently calculated energy and trapezoidal flux ledger. This is the zero channel only, not total radiation; global angular-average energy diagnostic inside variable R is not a true orthogonal energy partition there.

21 integrations: 12 coarse profile/order cases, 6 fine r=1,2 cases, 3 coarse amplitude controls. All assertions passed. Max sampled relative total-energy drift 1.3103432446e-4 (fine max 3.25982056e-5); max exterior ledger discrepancy 1.10330825e-7 (fine max 2.80039214e-8). Max forbidden-channel diagnostic 7.95168173e-31. Table gives final E_ext (absolute E0 units):
profile | r1 coarse | r1 fine | r2 fine | r3 coarse | r4 coarse
exp | .001146286441 | .001158958118 | 1.654e-31 | 3.884e-32 | 2.540e-32
power | .001193920770 | .001207213031 | 1.462e-31 | 3.410e-32 | 4.023e-32
random | .001256952944 | .001271554115 | 1.527e-31 | 5.170e-32 | 3.490e-32
All r1 fine vs coarse differences <1.2% relative to fine. Exp r1 at Q0=0,.04,.08,.16: E_ext=4.09e-32, .0000724461804851, .000289146703413, .00114628644110. Ratio E_ext/Q0² for nonzero cases approximately .04528,.04518,.04478; consistent with finite-time quadratic prediction, not a fitted rate. Exp r1 Q ranges [-.15077,.16] coarse, r2 [-.09138,.16], r3 [-.15923,.16], r4 [-.15921,.16]; reciprocal motion differs by symmetry. Coarse bound lambda .833714572 (exp), .815021922 (power), .812076593 (random). Fine .837062395,.818280478,.815319236. No convergence proof, no detector reflection assessment beyond domain/time choice, no CI, no laboratory validation. Numerical results do not establish linewidth or all-mode radiation. Only zero channel measured by flux ledger; finite box and finite time. Prepared geometry and modes chosen for mechanism discrimination, not preregistered.

## Reproduction (executed local Python)
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from math import pi
rng=np.random.default_rng(421203); co=rng.uniform(-.08,.08,4)
def run(kind,r,Q0,dx=.25,nt=24,dt=.025,T=24.):
 x=np.linspace(-32,32,round(64/dx)+1);dx=x[1]-x[0];dth=2*pi/nt;th=np.arange(nt)*dth;vol=dx*dth
 z=x/2;f=np.maximum(1-z*z,0)**3
 if kind=='exp':f*=np.exp(-z*z)
 if kind=='random':f*=1+sum(c*np.cos((j+1)*pi*z+.23*j) for j,c in enumerate(co))
 a=.35;R0=np.exp(a*f);B=f[:,None]*np.cos(r*th)[None,:];base=a*f[:,None];I=1.;Om=.35;Q=Q0;P=0.
 m2=4*np.sin(pi/nt)**2/dth**2;edge=(R0[1:]+R0[:-1])/2;ri=R0[1:-1]
 diag=(edge[:-1]+edge[1:])/(dx*dx*ri)+m2/ri**2;off=-edge[1:-1]/(dx*dx*np.sqrt(ri[:-1]*ri[1:]))
 lam,v=eigh_tridiagonal(diag,off,select='i',select_range=(0,0));lam=lam[0];assert 0<lam<m2
 u=np.zeros((len(x),nt));u[1:-1]=v[:,0,None]/np.sqrt(ri[:,None])*np.cos(th);p=np.zeros_like(u)
 def geom(Q):
  R=np.exp(base+Q*B);return R,R*B
 def pot(u,R,D):
  A=(R[1:]+R[:-1])/2;C=(R+np.roll(R,-1,axis=1))/2;du=np.diff(u,axis=0);dv=np.roll(u,-1,axis=1)-u
  kx=vol/dx**2;kt=vol/dth**2
  E=.5*(kx*np.sum(A*du**2)+kt*np.sum(dv**2/C))
  gu=np.zeros_like(u);w=kx*A*du;gu[1:]+=w;gu[:-1]-=w
  w=kt*dv/C;gu+=np.roll(w,1,axis=1)-w;gu[[0,-1]]=0
  gq=np.sum(.25*kx*du**2*(D[1:]+D[:-1]))-np.sum(.25*kt*(dv/C)**2*(D+np.roll(D,-1,axis=1)))
  return E,gu,gq
 R,D=geom(Q);u*=np.sqrt(.1/pot(u,R,D)[0])
 def H(Q,P,u,p):
  R,D=geom(Q);return pot(u,R,D)[0]+.5*np.sum(p*p/(vol*R))+.5*P*P/I+.5*I*Om**2*Q**2
 H0=H(Q,P,u,p);testp=.07*vol*R*u
 qg=pot(u,R,D)[2]-.5*np.sum(testp**2*D/(vol*R**2))+I*Om**2*Q
 qfd=(H(Q+1e-5,P,u,testp)-H(Q-1e-5,P,u,testp))/2e-5;assert abs(qg-qfd)<1e-8
 jl=np.argmin(abs(x+8));jr=np.argmin(abs(x-8))
 def obs(Q,P,u,p):
  R,D=geom(Q);vel=p/(vol*R);b=u.mean(1);w=vel.mean(1);e=np.diff(b)/dx
  ex=pi*dx*(np.sum(w[:jl+1]**2)+np.sum(w[jr+1:]**2)+np.sum(e[:jl+1]**2)+np.sum(e[jr:]**2))
  flux=2*pi*(w[jl+1]*e[jl]-w[jr]*e[jr])
  all0=pi*dx*(np.sum(w*w)+np.sum(e*e))
  return ex,flux,all0
 def step(Q,P,u,p,h):
  Q+=.5*h*P/I;R,D=geom(Q)
  _,g,gq=pot(u,R,D);p-=.5*h*g;P-=.5*h*(gq+I*Om**2*Q)
  vel=p/(vol*R);u+=h*vel;P+=.5*h*vol*np.sum(vel*vel*D)
  _,g,gq=pot(u,R,D);p-=.5*h*g;P-=.5*h*(gq+I*Om**2*Q)
  Q+=.5*h*P/I;return Q,P
 n=round(T/dt);dt=T/n;maxerr=0.;max0=0.;integ=0.;ex0,oldF,_=obs(Q,P,u,p);qmin=qmax=Q
 for i in range(n):
  Q,P=step(Q,P,u,p,dt);ex,F,all0=obs(Q,P,u,p);integ+=.5*dt*(F+oldF);oldF=F;max0=max(max0,all0);qmin=min(qmin,Q);qmax=max(qmax,Q)
  if i%20==0 or i==n-1:maxerr=max(maxerr,abs(H(Q,P,u,p)/H0-1))
 ledger=abs(ex-ex0-integ);assert maxerr<.002 and ledger<1e-5
 if r>1:assert max0<1e-24
 if r==1 and Q0!=0:assert ex>1e-6
 return [kind,r,Q0,dx,nt,dt,lam,ex,integ,ledger,max0,maxerr,qmin,qmax]
rows=[]
for k in ['exp','power','random']:
 for r in [1,2,3,4]:
  z=run(k,r,.16);rows.append(z);print(z)
for k in ['exp','power','random']:
 for r in [1,2]:
  z=run(k,r,.16,.125,48,.0125);rows.append(z);print(z)
for q in [0.,.04,.08]:
 z=run('exp',1,q);rows.append(z);print(z)
print('FINAL',len(rows),max(z[9] for z in rows),max(z[11] for z in rows),max(z[10] for z in rows if z[1]>1),co)
~~~

Physical discriminator: prepare a trapped angular mode in a surface waveguide, independently calibrate inertia and shape stiffness, then release a deformable r-fold mode. Compare r=1 vs r=2,3,4 with the same initial potential energy and shape amplitude; measure mean angular outgoing flux, local deformation and total mechanical work. Under exact r-fold symmetry zero-channel flux vanishes for r not dividing m, including composite r. Fabrication asymmetry can break protection, and other open sideband channels must be measured separately. This is a generic symmetry effect; it does not explain RH.

RESUME HERE: manager audit symmetry class argument and local flux sign. Next: add at least two mechanically free angular shape coordinates with independent stiffness and initial seeds; derive whether wave backreaction can spontaneously destabilize a protected symmetry subspace, rather than prescribe a symmetry-breaking deformation. Compare composite and prime angular orders and generic controls at matched initial energy; distinguish invariant subspace from transverse stability. No substantial new arithmetic-specific discovery or decisive falsification of broad RH-as-physics warrants notification.
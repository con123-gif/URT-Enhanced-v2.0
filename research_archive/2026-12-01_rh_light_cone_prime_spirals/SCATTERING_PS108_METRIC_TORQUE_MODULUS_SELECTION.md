# PS108 — 2026-12-06 — wave torque on the actual punctured-torus moduli family

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the leading static eigenbranch derivative and exact reduced adiabatic potential results; P1 OPEN. No claim of new fundamental law. Manager M119 assignment: metric eigenbranch torque. One new specialist note; no old gate, workflow, registry, board or schedule changes.

Preflight: AGENTS.md, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595 (head), protocol ca67d897, continuity 61459cfd, BOARD 5c6376de (M119), unrelated CI summary 164cf4c1 at 17:13:14Z; PS103 (d1efc6fc839f9a03098ba6544581edbc9fcb26da), PS104 (b48222bb99b5300cbac79530256f68857a19d732), PS107 (46ce9248cca2f6d0324183c77c062ec3369ed63f). Recovered Nov 30 and Dec 1 discussions explicitly distinguishing curvature threshold from resonance decay and rejecting curvature alone, plus Dec 1 causal energy identity; no prior modulus torque derivation found. Full history, auxiliary archive and physical log not exhaustively searched. PS103 already derives the harmonic norm at fixed modulus and notes conformal dependence. This work takes its actual derivative along the equal-curvature Teichmuller family and solves the leading wave-induced shape selection problem rather than repeating fixed-metric holonomy sweeps.

## Actual static spectral force, no zeta input

Let tau=x+iy, y>0, be the marked conformal torus, punctured at the origin, with its complete constant-curvature -1 uniformizing metric. Its area W=2pi by Gauss-Bonnet for every tau. In unit-period coordinates (u,v) on the compactification, z=u+tau*v; the flat metric matrix is [[1,x],[x,x*x+y*y]] with determinant y*y. Its conformally invariant Dirichlet matrix is

G(tau)= [[x*x+y*y,-x],[-x,1]]/y.

For fixed small holonomy angles eps*(a,b) around the two marked cycles, take the harmonic form eps*(a du+b dv). It is harmonic for the hyperbolic metric by conformal invariance and has bounded pointwise norm decaying in the cusp. No independently specified primes, zeros, or drive amplitudes from zeta. The covariant static scalar form on this metric is K(tau,eps) with flat kinetic matrix G and mass form w_tau, integral W. The PS103 simple isolated zero-mode perturbation extends to every fixed tau. The term linear in the harmonic form annihilates the constant. Thus

lambda_0(tau,eps*a,eps*b) = eps^2 q(tau)/(2pi) + O(eps^4),
q(tau) = a^2*y + (a*x-b)^2/y.

For tau=.5+i sqrt(3)/2 this is PS103's (a^2-ab+b^2)/(pi sqrt(3)) coefficient. Essential spectrum remains [1/4,infinity) on every metric and for trivial cusp holonomy. The pole associated to this bound state is not a zeta-zero resonance.

Static metric force follows from covariant action, not a postulated preference for a shape. For a real scalar mode amplitude Q, with the usual complex field equivalent obtained by splitting into real components, use L=1/2 (mass norm of time derivative minus covariant Dirichlet energy). At a frozen metric and mass-normalized eigenfunction f, differentiating the eigenvalue equation gives

d lambda = <f,dK f> - lambda <f,dM f>.

In geometric coordinates, dK is the variation of sqrt(det g)*g^(ij) in the covariant gradient bilinear (holding the period connection fixed in the chosen marking), and dM is variation of sqrt(det g). This is the spatial stress and kinetic mass variation combined; treating only the stiffness term would generally be incorrect. At constant eigenfunction, the mass derivative integrates to zero (fixed area), and the leading coefficient is directly the conformally invariant period energy. The leading derivative with respect to a smooth modulus direction is d lambda=eps^2 dq/(2pi)+O(eps^4), locally away from degenerations. For this differentiable remainder assume a smooth marked uniformizing family on a common form domain in a neighborhood, with the standard cusp identified isometrically near infinity (the family of cusps has fixed width after coordinate identification); then local isolated simple-eigenbranch perturbation applies to the forms, as in PS103. The static coefficient itself needs only conformal invariance and fixed-modulus perturbation, not uniform remainder estimates. No finite-eps uniform global bound near degeneration is claimed.

At fixed Q, leading generalized restoring force is -(Q^2/2) d lambda in normalized wave units; the derivative of the instantaneous eigenbasis is NOT included as a dynamical force. For an adiabatically transported isolated real oscillator with conserved action J>0, physical omega=(c_wave/ell)*sqrt(lambda), its averaged energy is J*omega, giving the leading force

F_wave = -J (c_wave/ell) |eps| /sqrt(2pi) d sqrt(q).

This force is conditional on slow variation relative to the soft frequency and spectral separations. Near eps=0 the adiabatic regime shrinks (PS105). Multiple modes below refer to independent scalar species or fixed independent boundary/gauge sectors with distinct period vectors; they are not different states of a single common gauge connection unless a physical realization provides these sectors. No assumption of dynamically conserved individual actions at arbitrary speed.

## Exact selection obstruction and controls (leading potential)

Use the invariant shape metric ds^2=(dx^2+dy^2)/y^2 as a chosen reduced kinetic metric; no assertion that this is the true dynamical metric of gravitating Teichmuller degrees of freedom. It is proportional to the standard hyperbolic metric on marked moduli coordinates. Direct differentiation gives

q_x=2a(ax-b)/y, q_y=a^2-(ax-b)^2/y^2,
y^2*(q_x^2+q_y^2)=q^2.

Thus the norm of d sqrt(q) in this metric is exactly sqrt(q)/2 for any nonzero period vector. No finite modulus is stationary for one excited independent period mode at leading order. In particular, even the arithmetic equianharmonic geometry experiences a nonzero leading force; the result does not depend on arithmetic or on a chosen angular coordinate. The force-to-energy ratio in this metric is 1/2. It is a static eigenfrequency gradient prediction, not a claim of a new universal physical force normalization (the physical modulus inertia is undetermined).

For multiple independent occupied modes, divide by the common factor (c_wave/ell)|eps|/sqrt(2pi), and write U=sum_i J_i sqrt(q_i), all J_i>0. Using the Christoffel symbols of ds^2 gives Hess(q_i)=q_i*g and |d log q_i|_g=1. Consequently Hess(sqrt(q_i))=sqrt(q_i)*(g/2-d log q_i tensor d log q_i/4), bounded below by sqrt(q_i)*g/4. U is strictly geodesically convex. If at least two vectors are independent, U is proper: bounded q_i implies bounded trace of G since two independent vectors span R^2, and det G=1 then bounds G away from degeneracy; the marked tau coordinates of G form a homeomorphism. Therefore the minimum exists uniquely in the marked upper half-plane.

Two independent vectors provide an explicit solution. Positive det G=1 gives q_1 q_2 - (theta_1^T G theta_2)^2 = det(theta_1,theta_2)^2. Hence U >= 2 sqrt(J_1 J_2 |det(theta_1,theta_2)|), equality iff vectors are G-orthogonal and J_1 sqrt(q_1)=J_2 sqrt(q_2). These specify a unique positive determinant-one G in their basis, so the bound is attained. For the two primitive axis period vectors this is exactly tau=i*J_2/J_1. Equal action gives the square shape, not the equianharmonic shape; power-law and random actions give a continuum of shapes. This includes uncountably many nonarithmetic surfaces since arithmetic lattices up to conjugacy are countable (not necessary for the counterexample to selection of the modular torus; no arithmetic classification of individual numerical controls asserted). The three equal-action vectors (1,0),(0,1),(1,1) instead have zero summed gradient at tau=.5+i sqrt(3)/2 (their q values all equal 2/sqrt(3)); uniqueness follows above. Unequal actions in the same three sectors generically move the stationary shape. The arithmetic candidate here is selected only with a symmetric prepared mode population. These statements concern fixed marking: if the marking is changed, periods must transform with it. The square and equianharmonic points are not modular-equivalent.

Conservative reduced dynamics H=1/2*(y^2*(p_x^2+p_y^2))+U is another conditional model, not derived Einstein dynamics. In u=log(y), p_u=y*p_y, H=1/2*(exp(2u)*p_x^2+p_u^2)+U. Exact Hamiltonian energy conservation and invertibility preclude an asymptotically attracting equilibrium with an open basin in this finite isolated system; in particular trajectories at higher energy cannot converge in phase space to the minimum-energy fixed point. A positive Hessian guarantees only local restoring stiffness, not attraction. Changing initial occupation, and allowing radiation or nonadiabatic interactions, can change these conclusions. No physical inertia scale or occupation distribution was derived. No logarithmic prime spectrum emerges in this calculation.

## Executed controls

Local container, NumPy/SciPy; 15 BFGS minimizations from three starts per case, 50 independent centered finite-difference gradient checks and corresponding invariant norm tests, five reduced moduli Hamiltonian trajectories with 2001 samples each to t=40. All programmed assertions passed. No direct hyperbolic PDE wave evolution or finite-holonomy eigenbranch calculation in this run; the analytic leading coefficient is for the genuine hyperbolic moduli family; numerical results exercise only its reduced adiabatic potential. The controls are chosen independently and not fitted. The power control uses J_i proportional to i^(-2) for two sectors; the random controls use seeded uniform actions. Numerical settings, initial displacement and unit kinetic prefactor are investigator-selected, not physical predictions of constants.

case | stationary x | stationary y | U_min | max relative energy drift | last-half RMS invariant displacement
---|---|---|---|---|---
equal triad | .5000000000164 | .8660254037762 | 3.2237097954706 | 3.075e-12 | .2054286224
equal axes | 0 | 1 | 2 | 1.587e-12 | .1877324301
power axes | 0 | .2500000000012 | 1 | 1.068e-11 | .5046857877
random axes | 0 | .8118947659317 | 2.5719495524316 | 2.336e-12 | .2112730899
random triad | .5743792044737 | .9919399916488 | 2.1930527176563 | 2.359e-12 | .1906311977

Maximum minimized gradient 3.098e-11; max exact two-axis minimizer coordinate error 4.903e-12; max finite-difference gradient discrepancy 1.746e-10; max norm identity error 4.441e-16. No rigorous numerical enclosures, trajectory convergence study or independent replay. Finite-time RMS displacement is illustrative, not a theorem of long-time persistence of displacement alone.

## Replay (executed locally, not CI)

~~~python
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import solve_ivp

def spec(x,y,theta):
 a,b=theta.T; d=a*x-b
 q=a*a*y+d*d/y
 qx=2*a*d/y; qy=a*a-d*d/y**2
 return q,qx,qy

def objective(z,theta,J):
 x,u=z; y=np.exp(u); q,qx,qy=spec(x,y,theta)
 f=np.sqrt(q); val=J@f
 return val, np.array([J@(qx/(2*f)),J@(y*qy/(2*f))])

def potential(z,theta,J):return objective(z,theta,J)[0]

rng=np.random.default_rng(108)
axis=np.eye(2);tri=np.array([[1.,0.],[0.,1.],[1.,1.]])
cases=[('hex',tri,np.ones(3)),('square',axis,np.ones(2)),('power',axis,np.array([1.,.25])),('random_actions',axis,rng.uniform(.4,1.6,2)),('random_tri',tri,rng.uniform(.4,1.6,3))]
maxgrad=0.; maxerr=0.; maxenergy=0.; maxfd=0.; maxhess=0.; results={}
for name,th,J in cases:
 sols=[]
 for start in [[0,0],[.8,-.6],[-.7,.5]]:
  opt=minimize(objective,start,args=(th,J),jac=True,method='BFGS',options={'gtol':1e-10}); z=opt.x; val,g=objective(z,th,J); assert np.linalg.norm(g)<2e-7
  sols.append(z); maxgrad=max(maxgrad,np.linalg.norm(g))
 assert max(np.linalg.norm(z-sols[0]) for z in sols)<2e-6
 z=sols[0]; x,u=z; y=np.exp(u); v,g=objective(z,th,J)
 if len(th)==2:
  target=np.array([0,np.log(J[1]/J[0])]); maxerr=max(maxerr,np.linalg.norm(z-target)); assert np.linalg.norm(z-target)<2e-6
  assert abs(v-2*np.sqrt(J[0]*J[1]))<1e-10
 if name=='hex': assert np.linalg.norm(z-[.5,np.log(np.sqrt(3)/2)])<2e-6
 for _ in range(10):
  zz=rng.uniform(-1,1,2); xx,uu=zz; yy=np.exp(uu); q,qx,qy=spec(xx,yy,th)
  maxhess=max(maxhess,np.max(abs(yy**2*(qx*qx+qy*qy)/q**2-1)))
  _,gg=objective(zz,th,J); e=1e-5; fd=np.array([(potential(zz+e*d,th,J)-potential(zz-e*d,th,J))/(2*e) for d in np.eye(2)])
  maxfd=max(maxfd,np.max(abs(fd-gg)))
 def rhs(t,state):
  xx,uu,px,pu=state; _,gg=objective(state[:2],th,J); ex=np.exp(2*uu)
  return [ex*px,pu,-gg[0],-ex*px*px-gg[1]]
 state0=np.r_[z+np.array([.2,.2]),.0,.0]
 sol=solve_ivp(rhs,[0,40],state0,t_eval=np.linspace(0,40,2001),rtol=2e-11,atol=2e-12,method='DOP853');assert sol.success
 energies=np.array([potential(s[:2],th,J)+.5*(np.exp(2*s[1])*s[2]**2+s[3]**2) for s in sol.y.T]); err=np.max(abs(energies/energies[0]-1));maxenergy=max(maxenergy,err)
 dist=np.arccosh(np.maximum(1,1+((sol.y[0]-x)**2+(np.exp(sol.y[1])-y)**2)/(2*np.exp(sol.y[1])*y)))
 print(name,'J',J.tolist(),'x,y',x,y,'energy min',v,'energy err',err,'dist range',dist.min(),dist.max(),'late rms',np.sqrt(np.mean(dist[1000:]**2)))
 results[name]=(x,y)
assert maxfd<1e-7 and maxhess<1e-12 and maxenergy<1e-8
print('max gradient',maxgrad,'max exact min error',maxerr,'max fd error',maxfd,'max gradient identity err',maxhess,'max energy error',maxenergy)
~~~

Physical test: build a variable-modulus charged scalar waveguide, maintain curvature radius ell, area 2pi ell^2, calibrate two handle Wilson phases and wave action. Measure the lowest frequency squared versus marked x,y at fixed period angles and independently infer its slope; physical squared frequency gradient is (c_wave/ell)^2 eps^2 dq/(2pi). Compare an excited single primitive cycle (nonzero slope at equianharmonic shape) with two axis sectors (stationary ratio of shape height to measured action ratio tends to one) and symmetric three-sector population (stationary hexagonal shape). Changing population while preserving total action need not preserve shape. No gravitational or physical modulus law supplied; measuring actual force additionally requires independent stress calibration, and time-dependent metric introduces moving-basis terms.

Manager audit request: verify period basis and metric derivative, Hessian and norm identity, equality conditions for two-mode bound, and threefold critical point; distinguish static analytic prediction from chosen reduced dynamics and fixed action preparation. This is a decisive obstruction only to the *specified* single-mode or preparation-independent adiabatic selection mechanism, not to the broader RH-as-physics hypothesis or all metric-wave interactions. No notification-level discovery. RESUME HERE: test the next nonadiabatic correction to metric force (moving mass/eigenbasis), or use genuine deformed hyperbolic cusp FEM to measure finite-eps torque on equal-curvature metrics, rather than further static action sweeps. P1 remains open.

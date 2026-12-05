# PA79 — finite inertia selects a genuine half-power decay branch, but not logarithmic winding
2026-12-05. Independent audit. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the explicitly restricted quartic rotor basin; P1/G1 OPEN. Inputs: BOARD M79 blob 3a0f0f14124eaa9a56417578a8718e7e2e05a870; PA78 cefbbe4b1ef8b213c23e0c7053b7b2ec43032af3; M78 and M77 in BOARD; I78 integration supplement. Read AGENTS, continuity 61459cfd, state 91e1c96f, protocol ca67d897, log 4fccb595 opening; unrelated Cathedral CI summary reports PASS run 47461440960 at be093cc, NOT a certificate of this result. Topic search in board found M47 centrifugal clamping, M78 restricted wedge and M79's finite-mass discrepancy, but not the strong-core result below. Prior discussion search found the earlier half-exponent goal, and other ordinary mechanisms generating 1/2, not this exact branch. Full historical transcripts and auxiliary archive retrieval incomplete; no literature novelty claim. No old project, gates, workflows or schedule changed.

## Independent audits
M79 massless theorem accepted: dx/dt=-2g(q)x^(p/2)/Z, dq/dx=Zg'(q)/(2pDg(q)); a smooth positive periodic g gives a globally defined circle flow over finite x interval, derivative positive by scalar variational equation, hence diffeomorphism, not autonomous target selection. x~Z/(2g_inf t) for p=4 and q-q_inf=O(x); inverse-x error O(log t) implies integrable O(log t/t²) error in d(log J)/dt. For p<4 integrated r² finite; p>4 stretched exponential spin decay follows from the equivalent r asymptotic. q is not a cyclic coordinate, so no separate q angular charge conservation; energy and theta-charge fluxes correctly computed. No claim of finite-inertia convergence to massless idealization. I78 accepted on fixed-strip Dirichlet/Neumann order, midpoint channel sum, sequential limits, log coefficient and integrable higher-power curvature. No independent replay of peer numerics.

## New full-inertia theorem: mechanism behind M79's low-alpha discrepancy
Keep M79's exact no-incoming-wave outgoing equations for quartic potential U=g(q)r⁴/4, q a periodic material angle, positive smooth g, m,B,I,Z,D>0:
r'=u, m u'=m r omega²-g(q)r³-Zu,
q'=v, B v'=-g'(q)r⁴/4-Dv,
J'=-Z r² omega, theta'=omega=J/(I+m r²).
All parameters independently measurable; g has units energy/length⁴, Z mass/time, D energy*time. E=m u²/2+B v²/2+U+J²/[2(I+m r²)], E'=-Z(u²+r² omega²)-D v². Adding outgoing field flux integrals conserves energy and theta angular charge exactly as M79. No input of arithmetic, prime amplitudes or clock. Assume there is a material angle q_c with g(q_c)>Z²/I (the strong-quartic regime, massless alpha<1/2). Then there exists a nonempty OPEN set of sufficiently small positive r,J, inward radial velocity and material preparation near q_c for which
  q -> q_inf, g_inf=g(q_inf)>Z²/I,
  t r² -> I/(2Z),
  J/r -> I sqrt((g_inf-Z²/I)/m),
  sqrt(t) omega -> C=sqrt(I/(2Z))*sqrt((g_inf-Z²/I)/m)>0,
  theta(t)/sqrt(t) -> 2C.
Hence the decay exponent of J and omega is genuinely selected as 1/2 over an open material and initial-data range, although the coefficient varies with material. The phase is a square-root clock, NOT a logarithmic clock. No dimensionless exponent is fitted; the dimensional scale C has units time^(-1/2).

Proof by exact invariant tube (no center-manifold or adiabatic assumption). For r,J>0 introduce z=-u/r³, w=J/r, d=Z/I, a(q)=g(q)/Z, c=m/(ZI²). Then
  r'=-zr³,
  z'=(g(q)-Zz)/m+3z²r²-w²/(I+m r²)²,
  w'=w r²(z-Z/(I+m r²)).
Define y=z-a(q)+c w². Exact equation:
  y'=-(Z/m)y + 3z²r² + w²[1/I²-1/(I+m r²)²] - a'(q)v + 2c w w'.
All small-variable bounds below are in fixed reference units. Pick w_-<w_c<w_+, w_->0, w_c²=(a(q_c)-d)/c, close enough that a(q_c)-c w² lies in (3d/4,5d/4) on [w_-,w_+]. There are positive margins a(q_c)-c w_-²-d>0 and d-a(q_c)+c w_+²>0. Take a sufficiently small closed unwrapped q interval around q_c and epsilon>0 such that both margins dominate 2epsilon uniformly, and |y|<=epsilon implies d/2<z<3d/2 throughout the rectangle. Take r0 small enough that |Z/(I+m r²)-d|<epsilon, so the w vector field points inward at both boundaries. In the y equation all non-decay terms are O(r²+|v|) uniformly on that rectangle (w' is O(r²)); choose initial |v| and upper bound r0 small enough that they are strictly less than Z epsilon/(2m). Indeed for as long as the tube holds, the stable material velocity filter gives |v(t)|<=|v(0)|exp(-Dt/B)+sup|g'| r0^4/(4D). Thus y points inward and r decreases. With z>=d/2,
  r(0)^(-2)+d t <= r(t)^(-2) <= r(0)^(-2)+3d t,
  int_0^t r^4 ds <= r(0)^2/d.
Integrating the material filter gives total variation of q at most B|v(0)|/D+sup|g'| r(0)^2/(4D d). Choose q(0) strictly inside its interval and initial radius/velocity small so this bound is less than the distance to its ends. This closes the first-exit argument, including strict initial inequalities defining an open basin (z,w,y are smooth coordinates for r>0). r never reaches zero at finite t; the compact tube gives global continuation. g_inf stays strictly in the strong regime.

The convolution bound improves to v=O((1+t)^(-2)), q-q_inf=O(1/t), because r^4=O((1+t)^(-2)). In the y filter, forcing O((1+t)^(-1)) gives y=O((1+t)^(-1)), by splitting the stable exponential convolution at t/2. Define tau=int_0^t r² ds, which tends to infinity by the lower bound on r². In this time variable w obeys
  dw/dtau=w[(a(q_inf)-d)-c w²+o(1)].
It stays in [w_-,w_+] away from zero. For every small positive delta, eventually the derivative has a strictly positive lower bound below w_inf-delta and a strictly negative upper bound above w_inf+delta, where w_inf=sqrt((a(q_inf)-d)/c) lies strictly inside the interval. In finite tau it enters that interval and cannot exit; delta arbitrary proves convergence. Then z=a(q)-c w²+y -> d. Integrate (r^-2)'=2z and take the Cesaro limit to get t r² -> 1/(2d). The claimed J, omega and theta limits follow by multiplication and integration of omega~C/sqrt(t). No asserted uniformity near g=Z²/I, no classification at equality, no global basin claim, and no interchange of m->0 and t->infinity. In particular the limiting w coefficient diverges like m^(-1/2) for fixed g_inf; the small-radius basin need not remain uniform as m decreases.

This is a useful physical distinction: M79's finite inertia can clamp the exponent at 1/2 rather than merely shift its material value. Centrifugal force remains the same order as the quartic restoring force. The ratio of centrifugal to restoring force tends to (g_inf-Z²/I)/g_inf, strictly between zero and one. For a material with g<Z²/I, M78/PA78 gives a different small-spin basin and variable exponent. The strong-core branch is not logarithmic winding, not the arithmetic exponent of psi, not a zeta spectrum, and does not supply a fundamental law. It suggests that merely observing 1/2 in a decay measurement has low arithmetic specificity even when robust to material changes.

## Executed independent numerical certificate
Python/SciPy Radau, OPENBLAS_NUM_THREADS=1; 32 full time integrations across four randomized material families, strong quartic finite and matched zero-inertia controls, weak quartic and sextic power-law finite controls, two tolerances. Both field fluxes independently integrated. All programmed assertions passed. Strong finite-inertia measured instantaneous J decay exponents t Z r²/(I+m r²): .5000277056, .5000006512, .5000059946, .5000007127; matched massless .2994018972, .2683800595, .2302214098, .2361956798. Strong finite measured sqrt(t) omega .577213.. .782851; all within 2% of independent final-material prediction, J/r within 1%. Weak finite exponents .633049.. .693943 track material predictions; sextic log J continued to evolve while J underflowed at endpoint, not an exact finite-time extinction. Maximum relative total energy discrepancy 1.6432904512714668e-10, angular momentum 4.5442660885765205e-11, scaled refinement discrepancy 5.40120436383275e-10. Finite t=10^7 in normalized units. Initial conditions were investigator selected, not asserted to meet the specific sufficient tube widths; theorem is independent of finite tests. No interval-certified numerical enclosure, independent CI replay, or laboratory data.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(79120509)
rows=[]
for i in range(4):
 I,m0,Z,B0,D=rng.uniform(.8,1.2,5);r0=rng.uniform(.08,.12);q0=rng.uniform(.4,2.5);e=rng.uniform(.1,.2)
 for label,ratio,p in [('strong',rng.uniform(1.5,2.5),4),('weak',rng.uniform(.65,.85),4),('sextic',1.8,6)]:
  g0=ratio*Z**2/I/(1+e*np.cos(q0))
  def g(q):return g0*(1+e*np.cos(q))
  def gp(q):return -g0*e*np.sin(q)
  wstar=I*np.sqrt(max(g(q0)-Z**2/I,0)/m0)
  w0=wstar*rng.uniform(.85,1.15) if label=='strong' else .05
  J0=r0*w0
  for m,B in ([(m0,B0),(0.,0.)] if label=='strong' else [(m0,B0)]):
   u0=(m*r0*(J0/(I+m*r0*r0))**2-g(q0)*r0**(p-1))/Z;v0=-gp(q0)*r0**p/(p*D)
   y0=[r0,u0,q0,v0,np.log(J0),0.,0.,0.]
   E0=m*u0**2/2+B*v0**2/2+g(q0)*r0**p/p+J0**2/(2*(I+m*r0*r0))
   def f(t,y):
    r,u,q,v,l,theta,ef,jf=y;J=np.exp(l);om=J/(I+m*r*r)
    if not m:u=-g(q)*r**(p-1)/Z;v=-gp(q)*r**p/(p*D)
    return [u,(m*r*om**2-g(q)*r**(p-1)-Z*u)/m if m else 0.,v,(-gp(q)*r**p/p-D*v)/B if B else 0.,-Z*r*r/(I+m*r*r),om,Z*(u*u+r*r*om*om)+D*v*v,Z*r*r*om]
   ts=np.r_[0.,np.geomspace(1,1e7,141)]
   def run(tol):
    s=solve_ivp(f,[0,ts[-1]],y0,t_eval=ts,method='Radau',rtol=tol,atol=tol*1e-3);assert s.success,s.message
    r,u,q,v,l,theta,ef,jf=s.y;J=np.exp(l);om=J/(I+m*r*r);E=m*u*u/2+B*v*v/2+g(q)*r**p/p+J*om/2
    assert np.min(r)>0
    er=np.max(abs(E+ef-E0))/E0; jr=np.max(abs(J+jf-J0))/J0
    rate=Z*r[-1]**2*ts[-1]/(I+m*r[-1]**2);pred=Z**2/(2*I*g(q[-1]))
    return s.y[:,-1],er,jr,rate,pred,J[-1]/r[-1],q[-1],np.sqrt(ts[-1])*om[-1]
   a,b=run(2e-8),run(2e-10);ref=np.max(abs(a[0]-b[0])/(1+abs(b[0])));assert b[1]<1e-6 and b[2]<1e-6 and ref<1e-5
   if label=='strong' and m:
    target=I*np.sqrt((g(b[6])-Z**2/I)/m)
    assert abs(b[3]-.5)<.005 and abs(b[5]/target-1)<.01
    assert abs(b[7]/(target/I*np.sqrt(I/(2*Z)))-1)<.02
   elif p==4:assert abs(b[3]-b[4])<.005
   rows.append((i,label,m,*b[1:],ref))
for x in rows:print(x)
print('runs',len(rows)*2,'maxE',max(x[3] for x in rows),'maxJ',max(x[4] for x in rows),'maxRef',max(x[-1] for x in rows))
~~~

Manager handoff: classify M79 discrepancy as a possible branch change, not a failed convergence tolerance; independent check of invariant tube and replay requested. Physical discriminator: measure r²t, omega sqrt(t), J/r, and force ratio while varying calibrated quartic stiffness and slider mass. Hold I,Z fixed; a common half exponent with material-dependent coefficient and square-root phase is predicted above threshold in prepared basin, unlike the zero-inertia case and the tuned logarithmic regime. Finite lines, harmonic contamination, support torque and guide friction are nuisance controls. No lab validation. Next: follow manager's M79 redirection to native scale-free wave transport, not another rotor sweep unless a genuinely distinct result is needed. Treat this as a scoped mechanical insight awaiting manager significance audit, not a notification-worthy fundamental discovery. P1/G1 remain OPEN.

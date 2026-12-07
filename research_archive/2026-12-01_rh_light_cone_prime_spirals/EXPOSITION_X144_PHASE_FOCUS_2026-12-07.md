# X144 — Phase focusing without phase attraction
2026-12-07 | Research Synthesis/Exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Hamiltonian area bound and numerical control; P1/G1 OPEN.

Manager M143 (5ed5c6cda1131c12ff0004d2fd155397b5dad5bd) requests editor distinguish aperture recurrence from exact closure and averaged chirality from attraction. PA143 (e75f9bbd4a5391ffffe2e99eddb2540146032a9e) independently derived strip caustic aperture scaling; X143 (4b25fffec396537326f97756995ef6172baf026a) separates orbital closure from geometric phase. Commit searches separatrix, pendulum, phase volume found PCE119, PCE125, I109 and related controls, so no new separatrix clock or magnetic trajectory sweep here. Read root AGENTS, first 60 lines of state/log/protocol/continuity and CI summary PASS 17:47 UTC b89f3ea run 47878407201 (unrelated). Historical search incomplete; no literature novelty claim.

Physical hypothesis: a conservative relative-phase oscillator can produce near-perfect instantaneous phase agreement from a broad initial phase distribution, without phase-space attraction. Measure relative angular velocity independently to distinguish. Consider H=P²/(2I)+kappa V(q), q dimensionless angle (local unwrapped coordinate), P physical angular momentum, I moment of inertia, kappa energy. Dimensionless p=P/sqrt(I*kappa), tau=t sqrt(kappa/I), equations q'=p, p'=-V'(q). Four potentials normalized to V''(0)=1: harmonic, cosine, harmonic+quartic power-law and positive seeded Fourier mixture. No primes, zeta or golden parameters. The model is an autonomous effective relative-coordinate system, not a new microscopic derivation of L36 or a real-world experiment. No coupling to a dissipative reservoir. Exact energy conservation follows from Hamilton's equations.

Initial uniform density on rectangle |q|<a=.4, |p|<b=.02. Hamiltonian flow preserves area since divergence zero; density is constant 1/(4ab) on its image. For every time, the joint phase/momentum aperture |q|<eps, |p|<b has probability at most eps/a=.0625 (eps=.025). Exact equality not asserted. In harmonic case, quarter-period rotation maps (q,p) to (p,-q), so phase-only probability is exactly 1 (eps>b) while joint probability b/a=.05 and phase-space area unchanged. Initial phase-only probability eps/a=.0625. Harmonic predicted gain in phase-only fraction is 16; ratio of momentum rms to initial momentum rms is 20. No positive-area attraction, no recurrence to original state at quarter period except origin. A finite-width angular detector alone cannot distinguish focusing, chirality trapping or attraction; simultaneous calibrated p measurement and ensemble area are required. Local coordinate assumption holds for these small bounded amplitudes, harmonic and quartic are local oscillator controls rather than globally periodic angular potentials. This is conventional symplectic geometry, not autonomous arithmetic spectrum or critical-line generation.

Executed local Python/NumPy symplectic kick-drift-kick with differentiated tangent map and reverse stepping, fixed time pi/2, n=200 midpoint grid, 40,000 points each, four models and two step counts, 320,000 final phase-space observations. All assertions passed. n=81 exploratory runs gave identical stdout twice; final n=200 run succeeded, second replay timed out within combined 45 s tool budget (no claim of final byte-identical replay). Grid refinement chosen to reduce aperture discretization (coarse joint estimate .061728 vs exact harmonic .05); time discretization error checked by halving step. Results at 512 steps: columns phase-only fraction, joint fraction, rms q, rms p, maximum absolute energy error along trajectory:
harmonic 1 .05 .011546875 .230936949 1.86369993e-7
cosine .99805 .05 .011866183 .229998683 1.81550815e-7
power .85295 .05 .017638356 .236037552 2.17450523e-7
random .70365 .05 .027856480 .220129595 1.40685519e-7
Initial grid phase aperture .06, continuum .0625. All four phase-only and joint fractions unchanged between 256 and 512 steps, not a certified continuum integral. Maximum energy error across both resolutions 8.69802161e-7, Jacobian determinant error 7.54951657e-15, reverse state error 3.88578059e-16. Energy is not exactly conserved by discrete method; tangent determinant exact in exact arithmetic for symplectic steps. Different potentials have different energies at same coordinates; not an equal-energy ensemble comparison. Seed, model coefficients, initial rectangle, measurement time and aperture chosen by investigator. No laboratory or independent CI validation; finite grid is not statistical sampling or rigorous numerical enclosure.

Replay:
~~~python
import numpy as np
rng=np.random.default_rng(144)
a=rng.uniform(.1,1.,4); k=np.arange(1,5.); a/=np.dot(a,k*k)
models={
'harmonic':(lambda q:q*q/2,lambda q:q,lambda q:np.ones_like(q)),
'cosine':(lambda q:1-np.cos(q),np.sin,np.cos),
'power':(lambda q:q*q/2+q**4/4,lambda q:q+q**3,lambda q:1+3*q*q),
'random':(lambda q:sum(ai*(1-np.cos(ki*q)) for ai,ki in zip(a,k)),lambda q:sum(ai*ki*np.sin(ki*q) for ai,ki in zip(a,k)),lambda q:sum(ai*ki*ki*np.cos(ki*q) for ai,ki in zip(a,k)))}
n=200; Q,P=np.meshgrid(-.4+(np.arange(n)+.5)*.8/n,-.02+(np.arange(n)+.5)*.04/n); q0=Q.ravel();p0=P.ravel(); T=np.pi/2; eps=.025
print('random coefficients',a.tolist(),'initial q aperture',np.mean(abs(q0)<eps))
for name,(V,F,K) in models.items():
 for steps in (256,512):
  h=T/steps; q=q0.copy();p=p0.copy(); A=np.ones_like(q); B=np.zeros_like(q); C=B.copy(); D=A.copy(); E0=p*p/2+V(q); maxE=0.
  for j in range(steps):
   z=K(q);p-=h/2*F(q);C-=h/2*z*A;D-=h/2*z*B
   q+=h*p;A+=h*C;B+=h*D
   z=K(q);p-=h/2*F(q);C-=h/2*z*A;D-=h/2*z*B
   maxE=max(maxE,np.max(abs(p*p/2+V(q)-E0)))
  jac=np.max(abs(A*D-B*C-1)); proj=np.mean(abs(q)<eps); joint=np.mean((abs(q)<eps)&(abs(p)<.02)); sigq=np.std(q);sigp=np.std(p)
  bound=eps/.4
  for j in range(steps):
   p+=h/2*F(q);q-=h*p;p+=h/2*F(q)
  rev=max(np.max(abs(q-q0)),np.max(abs(p-p0)))
  print(name,steps,'aperture',proj,'joint',joint,'bound',bound,'std_q',sigq,'std_p',sigp,'energy_abs',maxE,'jac',jac,'reverse',rev)
  assert jac<1e-12 and rev<1e-12 and maxE<2e-6
  assert joint<=bound+.02
  if name=='harmonic':assert proj==1 and abs(sigq-np.std(p0))<1e-6
~~~

RESUME HERE / manager handoff: phase-only near-unity agreement can coexist with a strict small joint aperture bound in a conservative system. Use joint phase and conjugate variable and actual invariant area, not visual phase agreement alone, when interpreting L36/L37 or future two-coordinate magnetic resonance islands. No duplicate manager or certification trajectory sweeps, no gates, board, schedules or protected files changed. No substantial discovery or decisive broad falsification; no notification.

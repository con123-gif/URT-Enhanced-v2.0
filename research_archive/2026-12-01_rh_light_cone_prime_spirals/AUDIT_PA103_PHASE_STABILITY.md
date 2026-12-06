# PA103 — 2026-12-06 — independent resource-action audit: equal-energy phase-dependent stability

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified mechanical counterexample and local certificate. P1/G1 OPEN. No fundamental discovery or decisive broad falsification; no notification. Manager handoff below.

## Continuity
Root AGENTS a45bff80, BOARD 4aeb9bfb (latest M102 and M103 sections), continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897 (leading excerpts for long Cathedral documents), prior PA101 file 659aabad and commit f15e81c17cc347cf1f029922c758a6fcc7470406 inspected. Main AUDIT.md tail is historical PA13; PA101 uses standalone owned file. No exhaustive auxiliary inventory, full historical conversations or CI receipt recovered. User-supplied cone, prime spiral and threshold records used only as motivation, no arithmetic amplitudes or fitted constants. Distinct from PA99 conserved-charge obstruction, M103 adiabatic averaging, and earlier reported FPUT parametric threshold PA97: here same energy, same actions, same geometry and native frequencies, but phase alone reverses stability of an invariant resource allocation. Conventional Hill/Mathieu physics, no novelty claim. Old gates, workflows, board, prior files and schedules unchanged.

## Independent M102 and M103 audit
M102: reciprocal force P'=-k'(X)d^2/2 and H_wave'=k'(X)X'd^2/2 are correct. If strictly increasing means merely k'>=0, it need not imply k'(0)>0; the global conclusion requires a nonzero overlap of strain with strictly positive k' (or stronger assumption k'>0 everywhere). Counterexample k(X)=1+0.4 tanh(X^3), strictly increasing, positive bounded, k'(0)=0, X=P=0 invariant even with nonzero strain by uniqueness. For manager tested monotone tanh, power and positive mixtures k'>0 at finite X, so result holds. Finite time even/odd analytic expansion and leading weak recoil coefficient correct. No pulse replay.

M103: independently differentiate E_i to get omega_i omega_i' q_i^2, and I_i'=I_i(omega_i'/omega_i)cos(2theta_i) under stated cosine convention. In slow time, theta_i'=omega_i/epsilon -(omega_i'/2omega_i)sin(2theta_i) (sign from differentiating q); correction bounded. Positive b and fixed H imply bounded q,p,w and w_tau; omega_tau and omega_tautau bounded on fixed slow interval, with constants depending on N,b,g,H and duration, not epsilon. For positive initial actions, differential inequality prevents vanishing on finite slow interval. Integrating cos(2theta_i) by parts using the fast phase derivative pays O(epsilon) with amplitudes having bounded slow derivatives; only the phase's leading term is differentiated, not uncontrolled higher fast derivatives. Averaged-force residual has uniformly O(epsilon) primitive on every subinterval; integrate the equation then use local Lipschitz bounds/Gronwall on bounded states. Accept finite slow-time averaging, not long-time stability. Strict concavity and vertex cost comparison correct. Vertex quadratic coefficients as stated. Negative coefficient gives unstable direction, positive definite Hessian stable averaged equilibrium. Time reversal alone does not rule out monotonic behavior on a specially prepared restricted set; no global asymptotic attractor follows from energy minimization. No manager trajectory rerun.

## Exact physical counterexample: stable averaged allocation can be unstable in full model
Take N=2, x=(cos alpha,sin alpha), geometry inertia M, g>0. Exact equations from M103's Hamiltonian:
 M alpha'' = g sin(alpha)cos(alpha)(q1^2-q2^2),
 q1''=-(b1+g cos^2(alpha))q1,
 q2''=-(b2+g sin^2(alpha))q2.
The Hamiltonian is positive and conserved. alpha=alpha'=0 is invariant for any oscillator preparation. Choose b2=b1+g=omega^2. On this orbit q1=A cos(omega t), q2=B cos(omega t+phi), A,B>0. First-order angular perturbation y decouples exactly from oscillator perturbations (first derivatives of stiffness vanish). In dimensionless time z=omega t,
 y_zz+[a+Re(C exp(2iz))]y=0,
 a=g(B^2-A^2)/(2M omega^2),
 C=g(B^2 exp(2i phi)-A^2)/(2M omega^2).
This is the actual angular tangent dynamics, not externally imposed forcing: the pump is an invariant solution of the reciprocal Hamiltonian. Both phases have identical actions I1=omega A^2/2 and I2=omega B^2/2, hence identical total energy and averaged allocation potential. Positive a means strictly stable averaged vertex in M103. Phase cannot be removed by a common time translation: only C's argument, not |C|, is removable. A single phase shift thus changes the actual stiffness modulation magnitude at fixed mean stiffness and energy.

Explicit parameters g=M=1, b1=1, b2=2, A^2=7/2, B^2=9/2. Then a=1/4. In-phase phi=0 gives |C|=1/4; quadrature phi=pi/2 gives |C|=2. These are chosen dimensionless test values, not universal constants or fitted arithmetic values. Exact rigorous stability classification uses classical periodic Hill band theorem (NIST DLMF https://dlmf.nist.gov/28.29 and https://dlmf.nist.gov/28.17). After a time translation, operator L=-d_z^2 - R cos(2z) with R=|C| has spectrum bands bounded by periodic and antiperiodic eigenvalues. First band lies strictly between the periodic ground and first antiperiodic eigenvalue; first gap between first and second antiperiodic eigenvalues.

R=1/4: periodic ground <=0 by constant test function. Antiperiodic ground >=1-R=3/4 by free Fourier lower bound. Thus a=1/4 strictly inside first band and all angular tangent solutions bounded.

R=2: antiperiodic ground <=0 by normalized cos z trial, derivative energy 1 and potential expectation -1. On orthogonal complement of cos z, decompose into sin z component s and high odd harmonics h. Diagonal sin energy 2, high block >=9-2=7, coupling norm 1 since cos(2z)sin z=(sin 3z-sin z)/2. Quadratic form >=2|s|^2+7||h||^2-2|s|||h|| >= |s|^2+6||h||^2. Min-max therefore gives second antiperiodic eigenvalue >=1. Hence a=1/4 strictly in first gap, a real reciprocal pair of Floquet multipliers has one magnitude >1. The stable/unstable contrast is exact, not inferred from numerical traces. It is a counterexample to promoting averaged static minimum into finite-inertia dynamical stability. It does not contradict the finite slow-time theorem because M is fixed and not assumed large. In-phase bounded transverse linear perturbations do not prove nonlinear orbital stability; quadrature growth is linear and cannot persist after pump depletion.

Physical test: constrained two-mode elastic linkage with matched native frequencies at the invariant vertex; independently measure g,M and amplitudes, prepare the same energies with relative phase 0 versus pi/2, apply a small known angular displacement, measure angular displacement and velocity after each stiffness period pi/omega, along with oscillator energies and total mechanical energy. Predict stable bounded angular tangent motion versus exponential linear growth until backreaction becomes appreciable. The ratio of the measured period-map eigenvalues is dimensionless, and the physical growth rate is omega log(rho)/pi in inverse time. Compare detuned stiffness and random phase controls. The apparatus and phase preparation are investigator-selected, no claim of spontaneous synchronization, arithmetic spectrum, or laboratory verification.

## Executed local certificate
Python NumPy/SciPy DOP853 in container, seed 10317, 29 phase cases each at two tolerances (58 tangent integrations), 12 full nonlinear integrations with perturbations 1e-3,1e-4,1e-5, 12 detuned finite-horizon controls at two tolerances (24 integrations), total 94. All assertions passed. In-phase trace -0.0654271223, radius 1; quadrature trace -4.09597627, radius 3.83523613 per stiffness period. 17/29 selected phases unstable by trace; not a probability estimate. Max period determinant error 4.929390229335695e-14, max period-map refinement difference 1.7639223415244487e-11. Max full nonlinear normalized endpoint vs linear tangent error 1.3886871564561254e-5, energy relative discrepancy 9.992007221626409e-16 (solver sampled states, not certified interval bound). Detuned four-reference-period finite singular gains 1.7506–252.468; not Floquet multipliers or asymptotic claims. Detuned controls held displacement amplitudes fixed, so second action/energy changes; not matched-energy controls. Power-ratio controls sqrt(1.5),sqrt(.75), four randomized ratios. Max detuned refinement difference 6.999414381425595e-9, determinant deviation <=6e-12 approximately. No size scaling or independent CI replay. Equal-frequency contrast is proof above; finite detuned gains merely controls.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(10317)
a=.25; R=2.; A=np.sqrt(3.5); B=np.sqrt(4.5)
def mat(phi,ratio=1.,nperiod=1,rtol=2e-11):
 def rhs(t,z):
  c=(B**2*np.cos(ratio*t+phi)**2-A**2*np.cos(t)**2)/2
  return (np.array([[0,1],[-c,0]])@z.reshape(2,2)).ravel()
 sol=solve_ivp(rhs,(0,nperiod*np.pi),np.eye(2).ravel(),method='DOP853',rtol=rtol,atol=rtol/100,max_step=.15)
 assert sol.success
 return sol.y[:,-1].reshape(2,2)
phis=np.r_[0,np.pi/2,np.linspace(0,np.pi/2,17)[1:-1],rng.uniform(0,np.pi,12)]
rows=[]
for phi in phis:
 x=mat(phi); y=mat(phi,rtol=2e-13); rows.append([phi,np.trace(y),np.linalg.det(y),np.max(abs(x-y)),max(abs(np.linalg.eigvals(y)))])
rows=np.array(rows)
print('endpoints phase,trace,det,ref,rho',rows[:2]); print('max determinant',max(abs(rows[:,2]-1)),'max refinement',max(rows[:,3])); print('unstable',sum(abs(rows[:,1])>2),'of',len(rows)); print('sweep',rows[2:17,:2]);assert abs(rows[0,1])<2 and rows[1,1]<-2;assert max(abs(rows[:,2]-1))<1e-10 and max(rows[:,3])<1e-8
def full(phi,delta,rtol):
 def rhs(t,z):
  th,v,q1,p1,q2,p2=z;c=np.cos(th);s=np.sin(th)
  return [v,s*c*(q1*q1-q2*q2),p1,-(1+c*c)*q1,p2,-(2+s*s)*q2]
 z0=[delta,0,A,0,B*np.cos(phi),-np.sqrt(2)*B*np.sin(phi)]
 def E(z):
  th,v,q1,p1,q2,p2=z;return .5*(v*v+p1*p1+p2*p2+(1+np.cos(th)**2)*q1*q1+(2+np.sin(th)**2)*q2*q2)
 sol=solve_ivp(rhs,(0,np.pi/np.sqrt(2)),z0,method='DOP853',rtol=rtol,atol=rtol/100,max_step=.06)
 assert sol.success
 z=sol.y[:,-1];return np.array([z[0],z[1]/np.sqrt(2)])/delta,max(abs(E(sol.y)/E(np.array(z0))-1))
errs=[]; energies=[]
for phi in [0,np.pi/2, .4, 1.0]:
 ref=mat(phi,rtol=2e-13)[:,0]
 for d in [1e-3,1e-4,1e-5]:
  z,e=full(phi,d,2e-13); err=np.max(abs(z-ref));errs.append(err);energies.append(e);assert err<1e-4
print('max nonlinear tangent discrepancy',max(errs),'energy',max(energies))
for ratio in [np.sqrt(1.5),np.sqrt(.75),*rng.uniform(.8,1.2,4)]:
 for phi in [0,np.pi/2]:
  x=mat(phi,ratio,4);y=mat(phi,ratio,4,2e-13); print('detuned',ratio,phi,'gain',np.linalg.norm(y,2),'det',np.linalg.det(y),'ref',np.max(abs(x-y)))
  assert np.max(abs(x-y))<1e-5 and abs(np.linalg.det(y)-1)<1e-6
~~~

RESUME HERE / manager handoff: M103 averaged minimizers accepted only on their stated scale. Correct M102 strict-increase wording to k'>0 along nonzero strain, or assume positive slope at initial position. Do not infer wave-action equilibration from static resource allocation. Next audit actual intermode exchange and check whether phase-resolved energy currents survive generic detuning without a prepared phase relationship. No broad physical-law claim; no changes to any protected paths or schedules.

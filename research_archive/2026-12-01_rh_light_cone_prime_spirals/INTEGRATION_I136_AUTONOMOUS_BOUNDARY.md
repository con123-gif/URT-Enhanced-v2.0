# I136 — autonomous reciprocal boundary-link feedback (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped invariant-sector obstruction, pending manager audit. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (initial portions), BOARD 8939bc66 (M137 accepts I135 and assigns dynamic boundary link), I135 6537d31e, manuscript 68729a5d, obligations 071ce661. CI summary 30d761c3 unrelated PASS at 91412a6 run 47810142065, not a replay. Directory listing empty, full historical/auxiliary retrieval incomplete. I134 static loading, I135 distributed threshold, I133 interference adjacent; here reciprocal force on autonomous material link rather than prescribed motion or metric torque. No claim of literature priority.

## Model and exact obstruction

Dimensionless canonical time tau=E0 t_phys/S; field action S sum|a|², mechanical coordinate x dimensionless, conjugate momentum S p. Hamiltonian in units E0:
H=w sum|a|² + delta |a0|² + 2g(x) Re(conj(a0)a1) + 2 sum_(j>=1) Re(conj(aj)a_(j+1)) + (p²+Omega² x²)/2.
Bulk J=1 defines energy unit; g(x)=g0+kappa tanh(x), w=5, kappa=.4, Omega=.7 in experiment. These are chosen illustrative material coefficients, not derived universal constants. With bounded g and tested delta, w dominates row sums, hence positive H. Equations i a'=partial H/partial conj(a), x'=p, p'=-Omega² x-2g'(x)Re(conj(a0)a1). The rotating frame removes common w; total H and action conserved. Mechanical power in units E0²/S is -2g' Re(conj(a0)a1) p, bare receiver action rate 2g Im(conj(a0)a1) (bare onsite energy rate multiply w+delta). Distinguish force from transport.

For delta=0 and rotating-frame initial even sites real, odd sites imaginary, every real bipartite hopping sends this real subspace into itself under -i C: even derivatives real and odd derivatives imaginary. Uniqueness implies every real bond coherence vanishes identically, regardless of g(x), also for any differentiable real hopping dependence on a finite set of reciprocal canonical coordinates. Thus field generalized forces from links vanish identically even when imaginary coherences carry nonzero action. All mechanical coordinates follow their uncoupled Hamiltonian; for x=p=0 initial, g stays exactly g0. For moving x the link follows its free motion, not spectral feedback. In particular a noncritical g0 cannot adjust itself to sqrt(2) by this mechanism; critical link remains critical only if prepared at that value and resting. This is an exact counterexample to autonomous critical selection from real hopping and conservation alone for the I135 receiver-only preparation, not a global no-go for detuning, other phases, dissipative feedback or arithmetic physics. Finite chain proof extends to bounded half-line hopping by standard Banach-space ODE uniqueness (bounded smooth local vector field).

Detuned receiver delta !=0, x(0)=p(0)=0, a=e0: rotating frame a0=1-i delta tau+O(tau²), a1=-i g0 tau-g0 delta tau²/2+O(tau³). Therefore Re(conj(a0)a1)=delta g0 tau²/2+O(tau³), x=-kappa delta g0 tau^4/12+O(tau^6); evenness of x follows real Hamiltonian and time reversal with real initial field and p=0. Detuning reverses only leading displacement, not entire trajectory since g(x) not even. Prepared in-phase a0=a1=1/sqrt(2) gives immediate force -kappa, a separate symmetry-breaking control.

Bench discriminator: independently calibrate link response g(x), mechanical inertia/spring and onsite detuning, excite only boundary resonator at mechanical rest. Simultaneously measure link displacement, signed action/energy current and in-phase coherence. Compare several g0, matched action, plus moving-link and +/-detuning controls. Prediction: nonzero transport but zero link force in ideal resonant bipartite case; detuned initial displacement quartic with independently calibrated coefficient. Phase control has different initial energy, not a matched energy control; detuning also changes initial energy, so compare symmetry, not efficiency. Finite damping, onsite disorder, residual phases, non-bipartite paths, mechanical damping, detector bandwidth and deviations from real hopping can lift exact null. No time-varying spectral law inferred.

## Executed local experiment

Container Python NumPy/SciPy DOP853, 16 integrations (N=80,160, eight profiles, tau=0..24 samples .01 apart, tolerance 2e-10/2e-12, max step .075), final exit 0. First run failed an unjustified full-trajectory detuning mirror assertion; corrected to independently derived early coefficient, reran all. Full nonmirror difference .0131058187192 demonstrates why that assertion was wrong. No other assertion relaxed. Both sizes yield same displayed peak displacements/forces/fluxes to printed precision:
uniform g0=1: 0,0,.92085903255
inverse-square interface g0=.25: 0,0,.12115488003
seeded random g0=.565674627195913: 0,0,.44836289543
critical g0=sqrt(2): 0,0,1.35591319783
moving p0=.3: .42857142850,0,1.00511996016
detuned +.4: .19066565511,.09500757281,.90523435356
detuned -.4: .19278536105,.09495271648,.90778138836
in-phase: .63356888410,.4,.35635971707.
Max sampled H drift 9.734435479913373e-13; norm drift 1.9473311851925246e-13; mechanical work ledger discrepancy 1.9712913542219157e-6 (trapezoid). At tau=.02 measured x/tau^4 = -.0133319738178 and +.0133319736645 vs exact leading +/- .0133333333333. One seed, selected parameters, one solver, two finite sizes not timestep convergence, shared governing derivative for ledger, no independent CI/lab or full spectral measurement. Critical and noncritical links selected deliberately; no evidence of autonomous arithmetic selection.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp,cumulative_trapezoid
rng=np.random.default_rng(136);g_rand=float(rng.uniform(.4,1.7));kappa=.4;Omega=.7;w=5.;t=np.linspace(0,24,2401)
for N in (80,160):
 for name,g0,delta,phase,p0 in [('uniform',1.,0.,False,0.),('inverse_square',.25,0.,False,0.),('random',g_rand,0.,False,0.),('critical',np.sqrt(2),0.,False,0.),('moving',1.,0.,False,.3),('detuned_plus',1.,.4,False,0.),('detuned_minus',1.,-.4,False,0.),('phase',1.,0.,True,0.)]:
  def rhs(t,y):
   a=y[:N];x,p=y[N:].real;g=g0+kappa*np.tanh(x);gp=kappa*(1-np.tanh(x)**2);h=np.zeros_like(a);h[:-1]+=a[1:];h[1:]+=a[:-1];h[0]=delta*a[0]+g*a[1];h[1]+=(g-1)*a[0];return np.r_[-1j*h,p,-Omega**2*x-2*gp*np.real(np.conj(a[0])*a[1])]
  a=np.zeros(N,complex);a[0]=1
  if phase:a[:2]=1/np.sqrt(2)
  s=solve_ivp(rhs,(0,t[-1]),np.r_[a,0.,p0],t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853',max_step=.075);assert s.success
  a=s.y[:N];x,p=s.y[N:].real;g=g0+kappa*np.tanh(x);gp=kappa*(1-np.tanh(x)**2);bond=np.real(a[0].conj()*a[1]);norm=np.sum(abs(a)**2,axis=0);mech=(p*p+Omega**2*x*x)/2;H=w*norm+delta*abs(a[0])**2+2*g*bond+2*np.real(np.sum(a[1:-1].conj()*a[2:],axis=0))+mech;force=-2*gp*bond;work=cumulative_trapezoid(force*p,t,initial=0);err=max(abs(H-H[0]));ledger=max(abs(mech-mech[0]-work));assert err<1e-7 and max(abs(norm-1))<1e-7 and ledger<5e-5
  peak=max(abs(x));flux=2*g*np.imag(a[0].conj()*a[1])
  if not delta and not phase:
   assert max(abs(force))<1e-11 and max(abs(x-p0/Omega*np.sin(Omega*t)))<1e-8
  else:assert peak>1e-3
  if name=='detuned_plus': plus=x.copy(); ratio=x[2]/t[2]**4; target=-kappa*delta*g0/12;assert abs(ratio/target-1)<.005
  if name=='detuned_minus': assert abs((x[2]/t[2]**4)/(-kappa*delta*g0/12)-1)<.005; print('nonmirror difference',max(abs(x+plus)))
  print(N,name,g0,peak,max(abs(force)),max(abs(flux)),err,max(abs(norm-1)),ledger,x[2]/t[2]**4 if delta else None)
print('all assertions passed')
~~~

RESUME HERE: manager audit I136 invariant subspace, sign and units, detuned Taylor law, model scope and failed mirror control. I107 pending. If assigned next, distinguish detuning force from genuine autonomous attraction by measuring time-averaged link motion and initial-state dependence in a symmetry-broken model; avoid duplicating scattering moving metric, critical-threshold compliant contact or manager bulk nonlinear chain. No substantial fundamental physical discovery or decisive broad falsification. Preserve all prior project, board, workflows, gates and schedules.

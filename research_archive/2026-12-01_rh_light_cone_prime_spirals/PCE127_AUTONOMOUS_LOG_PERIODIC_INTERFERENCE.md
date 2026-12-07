# PCE127 — autonomous two-pass logarithmic interference
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-passage amplitude identity; numerical evidence for the log-periodic approximation, not a uniform asymptotic theorem. P1/G1 remain OPEN. Manager audit requested.

Preflight: root AGENTS.md a45bff80; prior PCE126_AUTONOMOUS_SEPARATRIX_ENERGY_TRANSFER.md blob 5ba02302 (commit f547babbce03f8d068b64262fa028940032c3ae7), BOARD.md opening blob 525ad66e, CONE_ENERGY.md opening 66f5f61a, docs/RESEARCH_STATE.md opening 91e1c96f, RESEARCH_LOG.md opening 4fccb595, RESEARCH_PROTOCOL.md opening ca67d897, CONTINUITY_PROTOCOL.md opening 61459cfd. Native CI summary bad093da reports PASS on ca5dcfd (run 47769654976, 07:34 UTC), not on this work. Nested AGENTS.md absent (404). Current conversation and prior lane handoff inspected; not exhaustive historical transcripts, board tail, literature or registry. User's dedicated physics directive supersedes native queue assignment; no changes to old gates, workflows, registry or other specialists' files.

## Physical mechanism and signed energy
Continue PCE126's autonomous nondimensional Hamiltonian H=p²/2+1-cos(q)+(P²+w²x²)/2+eps*x*(1+cos(q)), with q'=p, p'=-(1-eps*x)sin(q), x'=P, P'=-w²x-eps*(1+cos(q)). w>0. Define rotating oscillator amplitude Z=(P+i*w*x)exp(-i*w*t); differentiation gives EXACTLY Z'=-eps*(1+cos(q))*exp(-i*w*t). Thus for successive positive rotations from q=-pi to pi to 3pi, with Z initially zero, Z_end=B1+B2, each B_j the integral of Z' over its actual passage. Exact final oscillator energy:
E2=|B1+B2|²/2=E1+|B2|²/2+Re(conj(B1)*B2).
In particular the sign of energy exchange is not fixed by the positive pulse, positive total oscillator energy, or exact conservation of H. If |B2|=|B1| and opposite phase, oscillator energy returns to zero, whereas in phase it is quadrupled. The exact identity is valid for any finite passage, with full backreaction included; equality conditions need not be attained exactly in the nonlinear dynamics. No externally timed pulses.

For weak coupling, use PCE126's separatrix pulse 2 sech²(t) centered at each q=0 mod 2pi crossing t_j. Its Fourier integral is real positive C(w)=2*pi*w/sinh(pi*w/2), A=C²/2. Approximate B_j=-eps*C*exp(-i*w*t_j). Hence E2/(eps² A) approximately 4 cos²(w*(t2-t1)/2). This approximation is numerically tested below, not inferred from conservation. The time difference is also emergent. Prepare at q=-pi with p=sqrt(2*delta), x=P=0, delta=8 eps² A. At the intermediate saddle q=pi, coupling vanishes and the residual pendulum excess energy d=p²/2=delta-|B1|²/2 exactly. Uncoupled rotation period at excess d>0 is
Trot(d)=4/sqrt(2*(2+d))*K(2/(2+d))
where K(m)=int_0^(pi/2) (1-m sin² u)^(-1/2)du (parameter convention). Derived directly by integration of dq/sqrt(2*(2+d-1+cos q)) over a full turn. K(1-r)~log(4/sqrt(r)) as r→0, so Trot(d)=log(32/d)+o(1). This is an exact uncoupled asymptotic. Replacing the coupled center-to-center duration by Trot(d) is an approximation, as is d~7 eps² A. No uniform theorem in joint eps→0 and long dwell time is asserted. The advance prediction without measured phase or saddle momentum is
E2/(eps² A) approximately 4 cos²[(w/2)*log(32/(7 eps² A))].
It yields repeated destructive and constructive responses at fixed w, driven by changing coupling and initial energy together. Successive extrema of the same kind have eps ratio exp(-pi/w), initial excess-energy ratio exp(-2pi/w). These ratios vary continuously with the independently calibrated frequency ratio w, not fixed golden or prime scales. This is a conventional separatrix interference mechanism; no literature novelty claim, no RH inference. In units where pendulum frequency is Omega0, w=Omega_osc/Omega0, physical intervals are nondimensional intervals/Omega0, and delta is measured in the pendulum energy unit. No dimensional log of a physical energy.

## Executed experiment
Local container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pce127.py. 60 full nonlinear trajectories (15 frequencies, 4 eps values), 4 targeted additional runs, and 100,000 seeded random-phase controls. Final script exit 0. Controls: uniform frequency grid, geometric power grid, independent uniform random grid. Initial excess energy deliberately scales with A; this selects the rotating regime and is not an independent prediction of preparation. Predictions do not enter ODE. Each trajectory completed two forward rotations. Maximum absolute total energy drift over grid 2.533e-12. For eps=.004,.002,.001,.0005, respectively:
- max normalized complex pulse discrepancy: 2.896224e-4,7.789485e-5,2.321412e-5,5.935442e-6;
- max center-to-center time discrepancy from Trot(d): 8.015088e-5,2.812137e-5,8.941263e-6,2.596888e-6;
- max absolute normalized energy error of measured-clock prediction: .00118668,.00024528,.0000729782,.0000234936;
- max absolute normalized energy error of saddle-clock prediction: .00120752,.00027126,.0000733691,.0000245176;
- max absolute normalized energy error of advance log-clock prediction: .00182385,.00050558,.000100181,.0000398436.
Across grid normalized E2 range 1.640676e-5 to 3.9763001. Per-eps means 1.873164,2.264439,2.081106,1.954071. Uniform independent random phase gives exact mean 2 variance 2, MC mean 1.9996960944 variance 2.0007132309. This is a reduced phase-randomized baseline, not randomized full Hamiltonian trajectories.

At w=1, choose eps=sqrt(32/(7A))*exp(-phase/(2w)) in advance, with phase=2m*pi or (2m+1)*pi. Observed normalized energies for m=3 constructive/destructive: 4.000000328147202 at eps=8.93727388935e-5 and 1.991393324864e-11 at eps=1.85787670985e-5. m=4: 3.999999990644329 at eps=3.86214623355e-6 and 5.20682441208e-6 at eps=8.02861322836e-7. Respective absolute H drift / delta: 5.91e-7,1.35e-5,.000314,.007163. The first execution included m=5, constructive eps=1.6689847166e-7: ratio 3.99687586, phase error .0559013 rad, but drift/delta=.17109677 failed the 1% relative excess-energy test; destructive m=5 was never executed. Final replay restricts m=3,4 rather than falsely certifying that unresolved regime. Tiny destructive residuals are numerical observations, not certified bounds or exact zeros; sensitivity to saddle dwell and numerical error is substantial. No asymptotic extrapolation beyond tested regime.

Physical experiment: calibrate pendulum energy, oscillator frequency and coupling independently; prepare oscillator at rest and pendulum just above barrier at the specified excess energy. Measure oscillator displacement/momentum at successive saddles, compare against independently predicted coupling extrema and random phase baseline. Test w different from 1; geometric spacing must move with w. The coupled model and parameter ranges, energy factor, profile/seed, sample sizes and tolerances are investigator choices without fit to data. No lab test, independent audit, fresh CI, or robust multi-return statistics yet. The result discriminates geometric spacing caused by ordinary separatrix dynamics from a fixed prime or golden hierarchy, but does not disprove a broad RH physical-law hypothesis.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipkm1
rng=np.random.default_rng(127)
profiles={'uniform':np.linspace(.5,3,5),'power':.5*6**np.linspace(0,1,5),'random':rng.uniform(.5,3,5)}
def A(w):return 2*np.pi**2*w*w/np.sinh(np.pi*w/2)**2
rows=[]
for name,ws in profiles.items():
 for w in ws:
  for eps in (.004,.002,.001,.0005):
   delta=8*eps**2*A(w)
   def rhs(t,y):
    q,p,x,P=y;return [p,-(1-eps*x)*np.sin(q),P,-w*w*x-eps*(1+np.cos(q))]
   def ev(a,terminal=False):
    def e(t,y):return y[0]-a
    e.direction=1;e.terminal=terminal;return e
   sol=solve_ivp(rhs,(0,200),[-np.pi,np.sqrt(2*delta),0.,0.],events=[ev(0),ev(np.pi),ev(2*np.pi),ev(3*np.pi,True)],rtol=2e-12,atol=2e-14,method='DOP853',max_step=.15)
   assert sol.success and all(len(t)==1 for t in sol.t_events)
   q,p,x,P=sol.y;H=p*p/2+1-np.cos(q)+(P*P+w*w*x*x)/2+eps*x*(1+np.cos(q));drift=max(abs(H-H[0]))
   t1,ts,t2,te=[t[0] for t in sol.t_events];ys=sol.y_events[1][0];ye=sol.y_events[3][0]
   z1=(ys[3]+1j*w*ys[2])*np.exp(-1j*w*ts);z2=(ye[3]+1j*w*ye[2])*np.exp(-1j*w*te)
   scale=eps*np.sqrt(2*A(w));u1=z1/scale;u2=(z2-z1)/scale
   pulse=max(abs(u1+np.exp(-1j*w*t1)),abs(u2+np.exp(-1j*w*t2)))
   d=ys[1]**2/2;period=4/np.sqrt(2*(2+d))*ellipkm1(d/(2+d));tau=t2-t1
   measured=abs(z2/scale)**2;pred=4*np.cos(w*tau/2)**2;blind=4*np.cos(w*period/2)**2;independent=4*np.cos(w*np.log(32/(7*eps**2*A(w)))/2)**2
   rows.append((name,w,eps,drift,pulse,abs(tau-period),measured,pred,blind,independent,tau))
   assert drift<1e-9 and pulse<.05
for eps in (.004,.002,.001,.0005):
 a=np.array([r[3:] for r in rows if r[2]==eps]);print('eps',eps,'n',len(a),'drift/pulse/time max',np.max(a[:,:3],axis=0),'energy errors measured clock / saddle clock / prior clock',np.max(abs(a[:,3,None]-a[:,4:7]),axis=0),'energy range',min(a[:,3]),max(a[:,3]),'random-phase mean',2.,'measured mean',np.mean(a[:,3]))
assert max(abs(r[6]-r[7]) for r in rows)<.12
assert max(abs(r[6]-r[9]) for r in rows)<.2
w=1.0
for m in (3,4):
 for phase in (2*m*np.pi,(2*m+1)*np.pi):
  eps=np.sqrt(32/(7*A(w)))*np.exp(-phase/(2*w));delta=8*eps**2*A(w)
  def rhs(t,y):
   q,p,x,P=y;return [p,-(1-eps*x)*np.sin(q),P,-w*w*x-eps*(1+np.cos(q))]
  sol=solve_ivp(rhs,(0,200),[-np.pi,np.sqrt(2*delta),0.,0.],events=[ev(0),ev(np.pi),ev(2*np.pi),ev(3*np.pi,True)],rtol=3e-13,atol=3e-15,method='DOP853',max_step=.1)
  assert sol.success and all(len(t)==1 for t in sol.t_events)
  q,p,x,P=sol.y;H=p*p/2+1-np.cos(q)+(P*P+w*w*x*x)/2+eps*x*(1+np.cos(q));ratio=(P[-1]**2+w*w*x[-1]**2)/(2*eps**2*A(w));target=4*np.cos(phase/2)**2
  drift=max(abs(H-H[0]));print('target',target,'eps',eps,'ratio',ratio,'phase err',w*(sol.t_events[2][0]-sol.t_events[0][0])-phase,'drift',drift,'drift/delta',drift/delta)
  assert abs(ratio-target)<.015 and drift/delta<.01
ph=rng.uniform(0,2*np.pi,100000);control=4*np.cos(ph/2)**2
print('phase control mean/var',control.mean(),control.var());assert abs(control.mean()-2)<.02 and abs(control.var()-2)<.02
~~~

RESUME HERE: test multi-pass self-consistent separatrix map (complex kick and amplitude-dependent rotation time); derive whether persistent recurrence is structurally stable versus generic detuning, using independent energy/phase preparations and compare full trajectories before invoking prime statistics. Avoid smaller eps without improved saddle-relative accuracy. Ordinary log-periodic interference is not an RH-specific discovery; no user notification warranted. Manager audit requested via this note.

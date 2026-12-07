# PCE126 — autonomous separatrix energy transfer as a non-arithmetic threshold control
2026-12-07. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the linear-response formula; OPEN for a uniform nonlinear crossing theorem and P1/G1. Manager audit requested through this lane-owned note.

Preflight: root AGENTS.md, PCE125_NONLINEAR_CYCLE_DETUNING.md (prior commit da9a93e21d7fbc6fac355555cccb9c9be46d14d4), BOARD.md opening, CONE_ENERGY.md opening (66f5f61a), docs/RESEARCH_STATE.md opening (91e1c96f), RESEARCH_LOG.md opening (4fccb595), RESEARCH_PROTOCOL.md opening (ca67d897), CONTINUITY_PROTOCOL.md opening (61459cfd). Native CI summary ee8fa416, run 47764784380, reports PASS on edd299e at 06:55 UTC, not this experiment. Current conversation and prior handoff inspected, not exhaustive older transcripts, board tail, registry or literature. Nested AGENTS.md returned 404. User's separate physics directive controls scope; no native Cathedral operator claim, no old gate/registry/workflow changes. Single new file, no forced writes.

## Physical question
Does autonomous conservative coupling near a separatrix generate a special discrete frequency ratio? PCE125 obtained a logarithmically diverging pendulum period in a homogeneous invariant ring, with no arithmetic input. Here use one pendulum and a second harmonic mode (a small-amplitude surrogate for another cycle, not an exact reduction of the previous gauge lattice). This makes the first transfer event analytically tractable. The experiment tests transmission through a barrier versus reflection, not sustained synchronization or recurrence statistics.

Nondimensional autonomous Hamiltonian
H = p²/2 + 1 - cos(q) + (P² + w² x²)/2 + eps*x*(1+cos(q)).
q is a cycle angle, x a normalized oscillator coordinate, p,P conjugate momenta, w>0. A physical realization can use a pendulum and a displacement-dependent torsional potential. Set the pendulum small-amplitude frequency and potential scale to one using independent units; w is the frequency ratio and eps the coupling in those units, not predicted constants. No external drive. Hamilton's equations:
q'=p; p'=-(1-eps*x) sin(q); x'=P; P'=-w² x-eps*(1+cos(q)).
H is conserved exactly. Completing the square in x gives H >= p²/2 + 1-cos(q) - 2 eps²/w², so at fixed finite H the momenta and x remain bounded. Coupling breaks separate oscillator energy conservation; there is no asserted linear-momentum conservation in this angle/displacement model.

At eps=0, the separatrix q_s(t)=4 arctan(exp(t))-pi, p_s(t)=2 sech(t), H_p=2. Its pulse 1+cos(q_s)=2 sech²(t) is fixed by conservative dynamics, not chosen as an arithmetic forcing. With incoming unexcited oscillator, first-order displacement x=eps X, X''+w² X=-2 sech² t. The outgoing free harmonic energy coefficient A(w)=lim_(t->infty)(X'^2+w²X²)/2 is exactly
A(w) = (1/2) |int_R 2 sech²(t) exp(i w t) dt|²
     = 2 pi² w² / sinh²(pi w/2).
Proof: variation of constants gives the sine and cosine quadratures; their squared sum is the free energy expression, with convergence from integrability of sech². Set z=exp(2t) in the Fourier integral to obtain 4 int_0^infty z^(iw/2)/(1+z)^2 dz = 4 Gamma(1+iw/2) Gamma(1-iw/2) = 2 pi w/sinh(pi w/2), using the beta integral and gamma reflection. Hence A is positive and strictly decreasing: d(log A)/dw=2/w-pi*coth(pi w/2)<0 since y coth(y)>1. A(0+)=8; A(w)~8 pi² w² exp(-pi w) as w->infty. This is a continuum frequency-selective transfer law, not a discrete resonance hierarchy. The exponential factor comes from the analytic pulse shape. The result is exact for the linear response on the uncoupled separatrix, not an exact scattering law for finite eps.

At any actual crossing q=pi the coupling vanishes and exact energy conservation requires
delta = p_cross²/2 + E_osc,cross,
where delta=H-2 and E_osc=(P²+w²x²)/2. Thus delta >= E_osc,cross is necessary. The leading-response prediction is a first-pass transmission/reflection threshold near delta=eps² A(w); neither necessity alone nor the linear response proves sufficiency or a uniform nonlinear threshold theorem. For finite fixed time, standard smooth ODE dependence justifies expansion in eps from unperturbed preparation. The joint infinite-time/weak-coupling limit is nonuniform because the pendulum dwells near the saddle. This limitation is essential.

## Executed experiment
Local container Python/NumPy/SciPy, /tmp/pce126.py, OPENBLAS_NUM_THREADS=1, exit 0. 15 finite-window quadratures and 90 full autonomous trajectories, 3 coupling strengths, 2 energy preparations for each of 15 frequencies (uniform, geometric power grid and seeded uniform random controls). Start at q_s(-12), x=P=0, p=sqrt(p_s(-12)^2+2 delta), so H=2+delta; stop at first q=pi crossing or first p=0 downward crossing. A(w) used only to prepare deliberately bracketing energies delta/(eps² A)=0.5 and 1.5, not in the ODE. All 45 low-energy preparations reflected and all 45 high-energy preparations crossed. Maximum relative difference of event oscillator energy from eps² A was 2.0441733068032875e-05; maximum absolute total energy drift 1.4925838343060605e-12; maximum quadrature relative discrepancy 7.46125272677034e-10. Mean/max relative transfer errors by eps: .002: 4.402280150728189e-06 / 2.0441733068032875e-05; .001: 1.2358096718549187e-06 / 4.832750320815649e-06; .0005: 3.4430118182419517e-07 / 1.531310985791734e-06. All assertions passed; no interval certification.

Uniform grid w=.5,1.125,1.75,2.375,3 yields A=6.539719814892466,3.0938084952789544,.998555261616629,.2563436898064592,.05735526330262816. The transfer falls by over a factor of 100 without introducing a special frequency. At eps=.0005, event times in the same order for reflection: 5.4635705952,6.2033417450,7.3129596073,8.6249798291,10.0153003809; transmission: 4.9223867773,5.6658452777,6.7844357340,8.1166089855,9.5516995762. Times use integration coordinates beginning at -12, not elapsed time from preparation or periodic return times. They cannot be interpreted as zeta frequencies.

Physical test: independently calibrate w, eps and energy scale; prepare near-barrier kinetic energy and initially unexcited second mode, record crossing versus turning and oscillator energy from displacement and momentum. Compare continuous detuning at fixed coupling and independent material profiles; vary eps and initial energy. Damping, thermal seed energy, finite preparation time, imperfect coupling shape and observation bandwidth will change the comparison. This is a classical separatrix/oscillator response, no literature novelty claim and no laboratory evidence. Investigator selected the surrogate model, dimensional scales, pulse coupling, profiles, seed, initial bracketing factors, sample sizes and solver tolerances without fitting. No uncoupled or arbitrary waveform alternative was numerically run, and no long-time multi-cycle transport was tested. No fresh CI or independent audit.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
rng=np.random.default_rng(126)
profiles={'uniform':np.linspace(.5,3,5),'power':.5*6**(np.linspace(0,1,5)), 'random':rng.uniform(.5,3,5)}
L=12.; q0=4*np.arctan(np.exp(-L))-np.pi; p0=2/np.cosh(L)
def A(w):return 2*np.pi**2*w*w/np.sinh(np.pi*w/2)**2
maxquad=maxH=maxrel=0.; counts=0; errors={}; rows=[]
for name,ws in profiles.items():
 for w in ws:
  integral=quad(lambda t:2/np.cosh(t)**2*np.cos(w*t),-L,L,epsabs=1e-13,epsrel=1e-13)[0]
  maxquad=max(maxquad,abs(integral**2/2/A(w)-1));assert abs(integral**2/2/A(w)-1)<1e-7
  for eps in (.002,.001,.0005):
   for factor in (.5,1.5):
    delta=factor*eps*eps*A(w)
    y0=[q0,np.sqrt(p0*p0+2*delta),0.,0.]
    def rhs(t,y):
     q,p,x,P=y;return [p,-(1-eps*x)*np.sin(q),P,-w*w*x-eps*(1+np.cos(q))]
    def cross(t,y):return y[0]-np.pi
    def turn(t,y):return y[1]
    cross.terminal=turn.terminal=True;cross.direction=1;turn.direction=-1
    sol=solve_ivp(rhs,(-L,50),y0,events=(cross,turn),rtol=2e-12,atol=2e-14,method='DOP853',max_step=.2)
    assert sol.success and sum(map(len,sol.t_events))==1
    q,p,x,P=sol.y;E=(P*P+w*w*x*x)/2;H=p*p/2+1-np.cos(q)+E+eps*x*(1+np.cos(q));err=np.max(abs(H-H[0]));maxH=max(maxH,err);assert err<2e-10
    ratio=E[-1]/(eps*eps*A(w));rel=abs(ratio-1);maxrel=max(maxrel,rel);errors.setdefault(eps,[]).append(rel)
    crossed=len(sol.t_events[0])==1;assert crossed==(factor>1),(w,eps,factor,ratio)
    assert rel<.01,(w,eps,factor,ratio)
    if crossed:assert abs(p[-1]**2/2+E[-1]-delta)<2e-10
    rows.append((name,w,eps,factor,ratio,sol.t[-1],crossed));counts+=1
print('runs',counts,'quad rel max',maxquad,'energy abs drift max',maxH,'transfer rel max',maxrel)
for eps,err in errors.items():print('eps',eps,'mean/max relative error',np.mean(err),max(err))
for w in profiles['uniform']:print('w',w,'A',A(w),'events',[(r[3],r[4],r[5],r[6]) for r in rows if r[0]=='uniform' and r[1]==w and r[2]==.0005])
~~~

RESUME HERE: first-pass continuous energy filter established, no RH-specific discovery and no decisive falsification of broad physical hypothesis. Next investigate coherent interference between successive dynamically timed passages with nonzero incoming oscillator amplitude; compare the autonomous return map with randomized-phase controls and distinguish phase-induced zeros from a structurally fixed frequency spectrum. Do not notify for this ordinary negative control. Manager audit requested.

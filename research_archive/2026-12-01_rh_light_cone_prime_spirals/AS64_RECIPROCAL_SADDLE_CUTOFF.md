# AS64 — reciprocal receiver backreaction cuts off the bare saddle clock (2026-12-04)

Manager handoff: continue AS63 (fdbacb7e9ee4db4fdab805d3d78a22979e194b93) finite saddle versus outer turning-point clocks. Read AS63 in full, AGENTS, continuity/protocol and research-state/log excerpts, BOARD.md 4a949ad8 through M59, ARITHMETIC_SPECTRUM head, CI summary 3e796f9e (PASS 0f8ca9a; not AS64). Older auxiliary files and external literature not exhaustively recovered. No Cathedral gates, registry or workflows edited; independent RH physics lane and user notification restriction supersede old queue. No schedule change.

Physical hypothesis: reciprocal vibration excitation may itself regularize the logarithmic delay of a bare separatrix and therefore spoil a presumed geometric resonance accumulation. Test using two successive saddle excursions of an autonomous pendulum with an initially resting harmonic receiver, independent of primes, zeta or golden-angle targets.

Dimensionless H=p²/2+1-cos(x)+(P²+omega² q²)/2+g q f(x), f(x)=sum_m w_m sin^(2m)(x), w_m>=0 sum=1. Units: energy V0, angle in radians, time sqrt(I/V0), receiver mass-normalized. omega dimensionless angular frequency. All forces derived reciprocally from H. At x=0 initially p=sqrt(2(2-d)), q=P=0. H=2-d. At x=±pi the coupling vanishes and H>=2, hence crossing either saddle is exactly forbidden for d>0 independent of phase and g. This exact energy barrier does not prove a uniform upper bound on return times. At first p=0 turning event the exact ledger is 1+cos(x_turn)=d+E_receiver+g q f(x_turn). The interaction energy cannot in general be dropped. At g=0 the center-to-center excursion time is 2K(1-d/2)~log(32/d), as in AS63.

Independent weak-coupling prediction: outgoing unperturbed separatrix x_s(t)=pi-4 atan(exp(-t)), t>=0. The forced harmonic receiver with zero initial data has E_receiver(t)=g²/2 |integral_0^t f(x_s(u)) exp(i omega u)du|² on this prescribed trajectory. Define A(omega)=1/2 |integral_0^infty f(x_s(u)) exp(i omega u)du|². The integral converges exponentially. In a weak-coupling near-separatrix approximation the first-turn gap is d+g² A, with interaction suppressed near x=pi since f vanishes quadratically or faster. Thus first delay should approximately scale as log[32/(d+g² A)] up to changes in pulse timing and trajectory; no uniform perturbation theorem for this joint limit has been proved. In particular the bare geometric phase-window extrapolation is not justified at fixed g when d << g² A. Second excursions retain oscillator memory and may give different times; two excursions do not establish a long-time spectrum or all escape windows. A is computed from force profile and oscillator frequency, not fitted from trajectory.

Executed local Python/SciPy: 129 two-excursion runs (258 event-terminated trajectory segments), 120 coupled profile/detuning combinations, 4 zero-coupling detunings, 4 independent oscillator frequencies and one tighter coupled repeat. Four power profiles, six seeded random positive mixtures. All final assertions executed. Initial run failed the null time check at d=1e-9 because the absolute energy error was comparable to detuning; tightened null integrator tolerance from 2e-10 to 2e-13 and reran complete calculation, also strengthened null time acceptance from .1 to .001. This is not a rigorous error enclosure.

Receipt: maximum sampled energy discrepancy 2.0301760272900538e-10, turning ledger discrepancy 3.258629882424201e-11; null clock error 9.770823013610652e-5; tighter coupled repeat max time discrepancy 5.189662388715988e-7. At d=1e-9 and g=.01 the first-gap excess divided by g² A lies in [0.999981567283817,1.0000062369067797] across all ten profiles. Fitted log gap-excess vs log g slopes (three values .01,.02,.04) range 1.9998299600199174 to 2.0000636665135234. Baseline f=sin² x, omega=1, A=.6143431803488365: first gap 6.143418563353542e-5, receiver energy 6.142292953036813e-5, interaction 1.0223866239188841e-8; first/second times 13.163270208758476 / 12.040839379657733, compared with 24.18890395154926 / 24.188709066179644 at g=0. At omega=.5,1.5,2,3 first times 12.89147526100941,13.562477281591423,14.044507345121913,15.142418469486572. Second times across low-g/low-d profile ensemble 12.040839379657733 to 12.972925640692072. This is a generic conservative backreaction effect, not an independent arithmetic spectrum.

Executable source, save as as64.py, OPENBLAS_NUM_THREADS=1 python as64.py (writes all rows to as64_results.json):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import ellipk
import json
rng=np.random.default_rng(641204)
profiles=[('power'+str(m),np.array([m]),np.array([1.])) for m in [1,2,3,4]]
for i in range(6):
 w=rng.uniform(.1,1,4); profiles.append(('random'+str(i),np.arange(1,5),w/w.sum()))
def run(m,w,g,d,omega=1.,tol=2e-10):
 def ff(x):
  s=np.sin(x); c=np.cos(x); return float(w@s**(2*m)),float((w*2*m)@s**(2*m-1)*c)
 def rhs(t,y):
  x,p,q,P=y; f,df=ff(x); return [p,-np.sin(x)-g*q*df,P,-omega**2*q-g*f]
 def H(y):
  x,p,q,P=y; return p*p/2+1-np.cos(x)+(P*P+omega**2*q*q)/2+g*q*ff(x)[0]
 def turn(t,y):return y[1]
 turn.direction=-1;turn.terminal=False
 def center(t,y):return y[0]
 center.direction=-1;center.terminal=True
 y0=[0,np.sqrt(2*(2-d)),0,0]
 sol=solve_ivp(rhs,(0,200),y0,events=(turn,center),rtol=tol,atol=tol*.01,max_step=.12)
 assert sol.success and len(sol.t_events[0])==len(sol.t_events[1])==1
 x,p,q,P=sol.y_events[0][0]; gap=1+np.cos(x); E=(P*P+omega**2*q*q)/2; inter=g*q*ff(x)[0]
 y=sol.y[:,-1]; T=sol.t[-1]
 def center2(t,y):return y[0]
 center2.direction=1;center2.terminal=True
 sol2=solve_ivp(rhs,(0,200),y,events=center2,rtol=tol,atol=tol*.01,max_step=.12)
 assert sol2.success and len(sol2.t_events[0])==1
 err=max(abs(H(v)-(2-d)) for v in np.concatenate([sol.y.T,sol2.y.T]))
 return dict(g=g,d=d,omega=omega,T=T,T2=sol2.t[-1],gap=gap,E=E,inter=inter,ledger=abs(gap-d-E-inter),err=err)
def prediction(m,w,omega):
 def f(t):
  x=np.pi-4*np.arctan(np.exp(-t)); return float(w@np.sin(x)**(2*m))
 a=quad(lambda t:f(t)*np.cos(omega*t),0,40,epsabs=1e-12)[0]
 b=quad(lambda t:f(t)*np.sin(omega*t),0,40,epsabs=1e-12)[0]
 return (a*a+b*b)/2
rows=[]
for name,m,w in profiles:
 A=prediction(m,w,1.)
 for g in [.01,.02,.04]:
  for d in [1e-3,1e-5,1e-7,1e-9]:
   rows.append(dict(name=name,A=A,**run(m,w,g,d)))
null=[]
for d in [1e-3,1e-5,1e-7,1e-9]:null.append(run(*profiles[0][1:],0,d,tol=2e-13))
freq=[]
for omega in [.5,1.5,2.,3.]:
 m,w=profiles[0][1:];freq.append(dict(A=prediction(m,w,omega),**run(m,w,.01,1e-9,omega)))
ref=run(*profiles[0][1:],.01,1e-9,tol=2e-12)
base=next(r for r in rows if r['name']=='power1' and r['g']==.01 and r['d']==1e-9)
low=[r for r in rows if r['d']==1e-9 and r['g']==.01]
ratios=[(r['gap']-r['d'])/(r['g']**2*r['A']) for r in low]
scales=[]
for name,_,_ in profiles:
 z=[r for r in rows if r['name']==name and r['d']==1e-9]
 scales.append((name,float(np.polyfit(np.log([r['g'] for r in z]),np.log([r['gap']-r['d'] for r in z]),1)[0])))
summary=dict(trajectories=2*(len(rows)+len(null)+len(freq)+1),energy=max(r['err'] for r in rows+null+freq+[ref]),ledger=max(r['ledger'] for r in rows+null+freq+[ref]),null_time_error=max(abs(r['T']-2*ellipk(1-r['d']/2)) for r in null),pred_ratio_min=min(ratios),pred_ratio_max=max(ratios),scales=scales,refine=max(abs(ref[k]-base[k]) for k in ['T','T2']),base=base,null_last=null[-1],freq=freq,second_time_range=[min(r['T2'] for r in low),max(r['T2'] for r in low)])
print(json.dumps(summary,indent=2));assert summary['energy']<1e-8 and summary['ledger']<1e-8 and summary["null_time_error"]<.001 and summary['refine']<1e-4
assert max(abs(x-2) for _,x in scales)<.15 and max(abs(x-1) for x in ratios)<.15
with open('as64_results.json','w') as f:json.dump(dict(summary=summary,rows=rows,null=null,ref=ref),f,indent=2)
~~~

Falsifiable laboratory prediction: independently calibrate pendulum inertia, gravity/restoring potential, spring receiver frequency and reciprocal coupling profile. Release below bare saddle with receiver initially at rest; measure turning angle and receiver energy separately and compare gap ledger. Reduce d through g² A with fixed calibrated g; test delay departure from bare elliptic clock; swap receiver frequencies and coupling shapes rather than fitting A. Friction, preparation noise, finite angular resolution, oscillator nonlinearity, and finite observation times matter. This is a classical two-degree system, no radiation, no spectrum extraction from long trajectories, no phase-preloaded receiver, no proof of uniform cutoff or physical novelty, no CI replay or empirical validation. Exact energy barrier CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; perturbation approximation and finite trajectory evidence only.

RESUME HERE: test phase-preloaded receiver at matched total energy and compare the complex excitation cancellation condition with genuinely long-time return statistics. To avoid another generic collision sweep, first derive whether zero net excitation on an outgoing separatrix can occur generically or only by phase/amplitude preparation; then test a single physically distinct continuum receiver with independent spectral density if the manager agrees. No independently generated arithmetic frequency hierarchy, substantial fundamental discovery or broad decisive falsification. No user notification; P1/G1 remain OPEN. Manager can retrieve this standalone note; shared BOARD not overwritten.

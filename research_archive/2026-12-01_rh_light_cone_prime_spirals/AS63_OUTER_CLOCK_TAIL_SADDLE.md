# AS63 — collision return clocks distinguish distant turning points from finite saddles (2026-12-04)

Preflight: read AGENTS, CONTINUITY_PROTOCOL, RESEARCH_STATE, RESEARCH_PROTOCOL and recent Cathedral log excerpts; CI summary 66dbb1f7 (PASS for 456a1c7, not AS63). Current board through M58 retains lab-fixed local association/collision for this lane. Main ARITHMETIC_SPECTRUM head/tail e3034a7c and full AS62 at b09db82309afbebe1a9967ec06e52fee7c32f2f3. AS61 exact sech² outer clock and AS62 finite-coupling phase windows are prior results, not rediscoveries. Auxiliary history and external literature not exhaustively recovered. No Cathedral physical gate, workflow, registry or shared board edits. Latest user directive takes priority.

Hypothesis: changing spatial tail or introducing a genuine finite unstable saddle changes the physical collision clock and hence the phase resonance hierarchy. This may explain an apparent logarithmic law without arithmetic. Dimensionless H=p²/2-W(x)+(P²+q²)/2+g q sech²(x), independent mass-normalized oscillator with omega=1; use AS62 units length a0, energy V0, time a0 sqrt(mu/V0), oscillator phase dimensionless. All dynamics reciprocal; no prime or zeta inputs.

Exact uncoupled analysis for W(x)=sum_j c_j(1+x²)^(-a_j/2), c_j>0 sum=1, a_j>0. Leading exponent a=min a_j and leading coefficient C=sum of corresponding c_j. Translational energy -delta, turning point xt determined by W(xt)=delta. Center-to-center return time T=2 integral_0^xt dx/sqrt(2(W(x)-delta)). As delta decreases to zero, xt~(C/delta)^(1/a). With y=x/xt the integral becomes sqrt(2) xt/sqrt(delta) times integral_0^1 [W(xt y)/delta-1]^(-1/2)dy. For fixed y in (0,1), ratio tends to y^(-a). On y<=1/2 monotonicity bounds integrand uniformly by its value at 1/2. On y>=1/2, -xt W'(xt y)/delta converges uniformly to a y^(-a-1), hence the integrand is bounded by const/sqrt(1-y). Dominated convergence yields T~A delta^(-b), b=1/2+1/a, A=sqrt(2) C^(1/a) B(1/a+1/2,1/2)/a. Thus a hypothetical two-pass phase condition omega T=(2j+1)pi gives detuning asymptotic [omega A/((2j+1)pi)]^(1/b), algebraic, not logarithmic. This inference is a phase-matching prediction only, not a proof of actual escape windows for these coupled potentials. The sech² control has exact T=pi/sqrt(2delta).

Contrast: finite pendulum saddle, independent conservative H=p²/2+1-cos(x), E=2-delta. Half period T=2K(m), with elliptic parameter m=1-delta/2. T~log(32/delta), from the endpoint logarithmic divergence of the complete elliptic integral. A fixed oscillator sampling this clock would give geometrically spaced detunings delta_j~32 exp(-(2j+1)pi/omega), rather than the power sequence of the infinite-distance turning point. This is logarithmic delay vs detuning, not an independently generated log-frequency spectrum. The finite saddle is a distinct mechanical control, not the same scattering topology. No claim that all physical potentials belong to either class.

Executed Python/SciPy container: 96 main clock evaluations (80 power-tail/seeded positive-mixture cases, 8 sech² controls, 8 pendulum clocks), 10 quadrature refinements plus quadratures for trajectory predictions, and 21 complete outer-leg trajectories (10 matched g=0 vs .08 pairs and one tighter repeat). Four pure exponents a=1,2,4,8 and six randomized mixtures with subleading exponents >a; all W(0)=1. Initial q,P on circle radius .15 with seeded phase, x=4 p=0, stop at x=3; exactly same initial coordinates for matched controls, not matched total energy (interaction energy differs). First larger run timed out at xt=8, so reduced turning distance to 4 and from two phases to one per profile; no results claimed for timed-out run. The executed script has a stale comment saying 8, corrected below; code actually uses 4. Max coupled clock shift 0.004993423999322122 in relative units, 0.4993%. This is an outer-leg diagnostic, not evidence of complete collision escape or a uniform perturbation bound as delta->0.

Numerical receipt:
~~~json
{
  "clock_cases": 96,
  "outer_trajectories": 21,
  "max_slope_error": 0.002226285704134079,
  "max_ratio_error": 0.0058739706867056984,
  "max_quad_refine": 2.268887522305363e-09,
  "max_exp_error": 4.005684672847565e-13,
  "saddle_slope": 0.9999985022935329,
  "max_energy_error": 1.703076062120612e-09,
  "max_null_clock_error": 7.849276784099857e-13,
  "max_coupled_clock_change": 0.004993423999322122,
  "outer_refine_error": 7.815970093361102e-12
}
~~~
Pure tail exponents measured: 1.4999999999994815, .9999999036060174, .749932396839878, .6230522929407918; predicted 1.5,1,.75,.625 respectively. Random 0–5 measured .6227843066715627,.9999998670985666,.7499270087990068,.7493323816161983,.6227737142958659,1.499980434869858. All final assertions executed. No rigorous numerical error enclosure; refinement only. Pendulum slope from last five detunings in range 1e-2 to 1e-9. Sampled energy error in units V0.

Executable source (save as as63.py, OPENBLAS_NUM_THREADS=1 python as63.py; generates as63_results.json, all rows). Comment correction only from executed source:
~~~python
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from math import sqrt, pi, cos, sin, log, exp, expm1, log1p, cosh, tanh, asin
from scipy.special import beta, ellipk
import json
rng=np.random.default_rng(631204)
# W=-V; dimensionless H=p²/2-W(x)+(P²+q²)/2+g q sech² x.
# Random controls are monotone positive mixtures of power tails with fixed leading power.
def profile(a,b=(),w=()):
    ex=np.array([a,*b]); wt=np.array([1.,*w]); wt/=wt.sum()
    def W(x): return float(wt@np.exp(-ex/2*log1p(x*x)))
    def dW(x): return float(wt@(-ex*x/(1+x*x)*np.exp(-ex/2*log1p(x*x))))
    return W,dW,float(wt[0])
def clock(W,dW,delta,xt=None,eps=1e-9):
    if xt is None:
        hi=1.
        while W(hi)>delta:hi*=2
        xt=brentq(lambda x:W(x)-delta,0,hi,xtol=1e-12)
    def integrand(u):
        if u<1e-5:return 2*xt/sqrt(2*(-dW(xt)*xt))
        x=xt*(1-u*u); diff=W(x)-delta
        return 2*xt*u/sqrt(2*diff)
    return 2*quad(integrand,0,1,epsrel=eps,limit=200)[0],xt
rows=[]
profiles=[]
for a in (1.,2.,4.,8.):profiles.append((f'power{a}',a,*profile(a)))
for i in range(6):
    a=float(rng.choice([1.,2.,4.,8.])); b=a+rng.uniform(.5,4,2);w=rng.uniform(.1,1.,2)
    profiles.append((f'random{i}',a,*profile(a,b,w)))
for name,a,W,dW,c in profiles:
    # T ~ sqrt(2) C^(1/a) B(1/a+1/2,1/2)/a delta^(-1/2-1/a).
    A=sqrt(2)*c**(1/a)*beta(1/a+.5,.5)/a; p=.5+1/a
    ds=10.**(-np.arange(2.,10.)); ts=np.array([clock(W,dW,d)[0] for d in ds]); slope=-np.polyfit(np.log(ds[-3:]),np.log(ts[-3:]),1)[0]
    fine=clock(W,dW,ds[-1],eps=2e-11)[0]
    rows.append(dict(name=name,a=a,C=c,delta=ds.tolist(),T=ts.tolist(),pred=p,slope=slope,ratio=float(ts[-1]*ds[-1]**p/A),refine=float(abs(fine/ts[-1]-1))))
# exponential exact control and a genuinely finite unstable saddle (pendulum).
exp_rows=[]; saddle=[]
for d in 10.**(-np.arange(2.,10.)):
    # W=sech²x, T=pi/sqrt(2d), pendulum H=p²/2+1-cos(x), energy 2-d.
    xt=np.arccosh(1/sqrt(d)); W=lambda x:1/cosh(x)**2; dW=lambda x:-2*W(x)*tanh(x)
    T,_=clock(W,dW,d,xt)
    exp_rows.append([d,T,T*sqrt(2*d)/pi]); saddle.append([d,2*ellipk(1-d/2)])
# Nonzero reciprocal coupling: initialize at turning point, release autonomous Hamiltonian.
# Compare actual time to inner section at x=3 with uncoupled prediction, no forcing.
def outer(W,dW,delta,g,theta,tol=1e-9):
    T,xt=clock(W,dW,delta); assert xt>3.5
    def f(x):return 1/cosh(min(abs(x),350.))**2
    q=.15*cos(theta); P=.15*sin(theta); y0=[xt,0,q,P]
    def rhs(t,y):
        x,p,q,P=y; z=f(x)
        return [p,dW(x)+2*g*q*z*tanh(x),P,-q-g*z]
    def H(y):x,p,q,P=y;return (p*p+q*q+P*P)/2-W(x)+g*q*f(x)
    def event(t,y):return y[0]-3
    event.terminal=True;event.direction=-1
    sol=solve_ivp(rhs,(0,T),y0,events=event,rtol=tol,atol=tol*.01,max_step=.5)
    assert sol.success and len(sol.t_events[0])==1
    actual=sol.t[-1]; base=T/2-quad(lambda x:1/sqrt(2*(W(x)-delta)),0,3,epsrel=1e-11)[0]
    return dict(g=g,theta=theta,delta=delta,xt=xt,actual=actual,base=base,rel=actual/base-1,err=max(abs(H(y)-H(y0)) for y in sol.y.T))
outer_rows=[]
for name,a,W,dW,c in profiles:
    # select dimensionless turning distance 4, not a target frequency; all profiles same geometry.
    d=W(4.)
    for theta in [float(rng.uniform(0,2*pi))]:
        for g in [0.,.08]:outer_rows.append(dict(name=name,a=a,**outer(W,dW,d,g,theta)))
name,a,W,dW,c=profiles[2]; fine=outer(W,dW,W(4.),.08,next(r["theta"] for r in outer_rows if r["name"]==name),tol=1e-11)
base=next(r for r in outer_rows if r['name']==name and r['g']==.08)
summary=dict(clock_cases=len(rows)*8+len(exp_rows)+len(saddle),outer_trajectories=len(outer_rows)+1,max_slope_error=max(abs(r['slope']-r['pred']) for r in rows),max_ratio_error=max(abs(r['ratio']-1) for r in rows),max_quad_refine=max(r['refine'] for r in rows),max_exp_error=max(abs(r[2]-1) for r in exp_rows),saddle_slope=float(np.polyfit(-np.log(np.array(saddle)[-5:,0]),np.array(saddle)[-5:,1],1)[0]),max_energy_error=max(r['err'] for r in outer_rows+[fine]),max_null_clock_error=max(abs(r['rel']) for r in outer_rows if r['g']==0.),max_coupled_clock_change=max(abs(r['rel']) for r in outer_rows if r['g']!=0.),outer_refine_error=abs(fine['actual']-base['actual']))
print(json.dumps(summary,indent=2));print([(r['name'],r['pred'],r['slope'],r['ratio']) for r in rows]);print('outer',[(r['name'],r['g'],r['rel']) for r in outer_rows]);
assert summary['max_slope_error']<.02 and summary['max_ratio_error']<.04
assert summary['max_exp_error']<1e-5 and abs(summary['saddle_slope']-1)<1e-4
assert summary['max_energy_error']<1e-7 and summary['max_null_clock_error']<1e-6
assert summary['outer_refine_error']<1e-4
with open('as63_results.json','w') as f:json.dump(dict(summary=summary,clocks=rows,exponential=exp_rows,saddle=saddle,outer=outer_rows,refine=fine),f,indent=2)
~~~

Falsifiable physical prediction: independently calibrate force-distance curve and mass, tune incoming translational energy below threshold without imposing resonance frequencies, measure return times and turning distance. Power tails give slope b on log T vs -log delta; finite inverted-curvature saddle gives linear T vs -log delta, with coefficient calibrated by curvature and mass. Measure oscillator phase separately; compare complete escape windows only after determining pulse energy and phase independently. Limitations: investigator-selected analytic wells and oscillator, finite section, no wave propagation or radiation, weak outer-leg coupling diagnostic, no uniform convergence of full coupled escape windows, no CI or lab validation. Standard classical mechanics, no novelty claim.

Manager handoff / RESUME HERE: scoped uncoupled result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Distinguish logarithmic delay of finite saddle from logarithmic frequency spectrum. Neither algebraic accumulation from infinite-distance turning points nor geometric accumulation from a finite saddle is a prime hierarchy. Next test: introduce two independently calibrated local saddle passages with reciprocal internal oscillator, compare actual phase-conditioned transmission vs uncoupled separatrix log delay and generic controls; check whether repeated returns preserve or erase the geometric ratio without tuning it. Do not present a prescribed phase condition as spontaneous arithmetic. No substantial discovery or decisive broad falsification; no notification. P1/G1 OPEN. Previous evidence and schedules unchanged.

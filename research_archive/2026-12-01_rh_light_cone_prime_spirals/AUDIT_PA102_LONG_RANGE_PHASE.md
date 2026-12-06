# PA102 — 2026-12-06 — independent mobile-link audit and long-range phase discriminator

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytical result and local numerical certificate). P1/G1 OPEN. No notification warranted; no claim of literature novelty or a fundamental physical discovery.

## Provenance and scope

Root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (leading excerpts for lengthy Cathedral documents); board M102 read, subsequent board blob 511cd52fc69fb3382e40ff7f63f4a592fe9c9ed5 inspected for headings; prior PA101 commit f15e81c17cc347cf1f029922c758a6fcc7470406. Separate project AGENTS path returned 404. Unrelated Cathedral CI summary 1fa944fd, 00:44:50Z run 47587574628, 4cbb769, gates open; not execution of this certificate. Historical recovery returned M34/PA34 freely recoiling mirror logarithmic collision/lag, M78 tuned logarithmic radiation clock, M87 logarithmic clock, PA32 position-dependent wave speed, C103 inverse-square angular escape (assistant summaries, not independently replayed). 30 Nov prime resonator imposed logarithmic phases and 1 Dec removable single golden tunnel phase also recovered. These differ from residual phase drift of an oscillator with NONZERO limiting frequency. No exhaustive auxiliary archive or historical audit; no claim of priority. User's physics-first separate lane overrides Cathedral queue; no changes to manager board, protected files, gates or schedule.

## Independent audit of M102 — AGREE, scoped

For a link strain d=u_(j+1)-u_j and H=P²/(2M)+H_w with link energy k(X)d²/2, Hamilton equations give P'=-k'(X)d²/2 and H_w'=k'(X)X'd²/2; equal and opposite link forces preserve rail translation momentum. H>=P²/(2M) bounds P. With k'>0 and P(0)=0, P is nonincreasing, strictly negative after any nonzero strain interval, so X<=X(t1)+P(t1)(t-t1)/M. Bounded velocity and finite-time position bound plus smooth positive k give global finite-dimensional existence. P has finite negative limit; Cesaro integration gives X/t -> P_inf/M. This last fact sharpens manager bound. No need to assume uniform strict slope. A bounded positive k with lower limit reaches that asymptotic stiffness, not a dynamically selected finite coordinate. No claim for arbitrary infinite-lattice solutions without existence proof.

For fixed finite time and smooth analytic k, parameter A scales initial wave data. Wave inversion maps A to -A, with X,P unchanged; smooth dependence gives X,P=O(A²), wave displacement A u_lin+O(A³). Hence P(T)=-A² k'(0) integral_0^T d_lin²/2+O_T(A⁴). Correct coefficient and quantifier. Neither the symmetry nor fixed-time expansion guarantees a uniform infinite-time estimate. A flat or stationary even k with X=P=0 gives exact invariance by uniqueness, not transverse stability. Manager's pulse results not replayed, per handoff. Discrete impulse check uses same quadrature as integrator; finite flux not equivalent to full spectrum. Accept exact scoped mechanics, not arithmetic selection.

## New discriminator: identical final stiffness does not imply a common asymptotic phase reference

Take the two-free-mass one-link member of M102, with unit masses, unit geometry inertia, centre of mass at rest and normalized canonical relative coordinate q=(u2-u1)/sqrt(2), p=q'. Use physical units as M102 (time sqrt(m/K), length ell, energy K ell²). In dimensionless variables H=P²/2+p²/2+k(X)q². No external drive; X'=P, P'=-k'(X)q², q'=p, p'=-2k(X)q. Prepare X=P=p=0, q=1. Every monotone material chosen below has k(0)=1 and k(-infinity)=1/2, so identical initial and final stiffness; only the approach law varies. Flat material k=1 is a separate frozen control. There is no inserted arithmetic amplitude or frequency. Material law and initial preparation are investigator-selected.

General exact result (any M>0 after rescaling X'=P/M). Assume smooth strictly increasing k, k_->0, q,p not both zero, P(0)=0. M102 yields v_inf=P_inf/M<0 and X(t)/t->v_inf. Set omega=sqrt(2k(X)), omega_-=sqrt(2k_-). Nonzero oscillator state remains nonzero by uniqueness. Define continuous phase by q=R cos(theta), -p/omega=R sin(theta) and J=(p²+omega²q²)/(2omega)>0. Direct differentiation (no adiabatic approximation) gives

theta'=omega-(omega'/omega) sin(theta)cos(theta),
J'/J=(omega'/omega) cos(2theta).

Because omega decreases to omega_->0, integral_0^infinity |omega'/omega|=log(omega(0)/omega_-). Hence J has a finite strictly positive limit, the phase correction to integral omega is absolutely convergent, and

theta(t)-omega_- t = constant + integral_0^t (omega(s)-omega_-) ds + o(1).

The oscillator remains a genuine persistent carrier: q amplitude sqrt(2J/omega) tends to a positive constant. Its limiting instantaneous frequency is omega_-, but phase relative to a fixed-frequency reference converges IF AND ONLY IF the positive frequency excess is integrable. This exact distinction is missed by a frozen-frequency comparison.

For k(X)-k_- ~ b|X|^(-a), b>0,a>0, the frequency excess ~ C t^(-a), C=b |v_inf|^(-a)/omega_-. This follows from omega-omega_-=2(k-k_-)/(omega+omega_-). For a<1 the unwrapped residual phase is ~ C t^(1-a)/(1-a); for a=1 it is ~ C log t (dimensionless t; physically log(t/t_ref)). For a>1 it converges, with tail ~ C t^(1-a)/(a-1): the correction term's tail is O(log(omega(t)/omega_-))=O(t^-a), smaller than t^(1-a). Exponentially decaying material excess is integrable too. These statements follow by direct comparison of positive integrands; no unwarranted uniformity in a. For a=1 we claim leading logarithm, NOT a bounded residual after subtracting C log t. Fixed-ratio late window [t/2,t] has excess phase asymptotic to the corresponding C integral, with correction O(t^-a), even when full phase converges. Random finite positive mixtures are governed by smallest exponent. Physical prediction: measure X velocity, calibrate k(X) separately, measure relative oscillator position and momentum (or phase by quadrature), compare unwrapped phase against omega_- t with no fitted constants. Same endpoint stiffness can give bounded, logarithmic or power drift. At a=1 the log coefficient depends on material and recoil velocity; logarithmic phase here is a correction to a linear carrier phase, not a log-only oscillator, prime log hierarchy or zeta mode.

For the executed materials k=.5+.5 exp(a asinh X), b=.5*2^(-a), a=.5,1,2; exponential k=.5+.5 exp X; seeded random positive mixture of the three power profiles. k'>0 and all runs stay X<=0, so upper behavior at X>0 is irrelevant. Random mixture coefficient uses weight of the .5 term. Flat k=1 has no recoil; its reference is sqrt(2), not 1. No calibration to zeta.

## Local executed certificate and limitations

12 integrations with SciPy DOP853, 6 materials, T=4096, samples spaced .25, rtol 2e-9 and 2e-11, atol=.03 rtol. Independently reconstruct phase from q,p; compare its residual to time quadrature of the exact phase equation. Coefficient uses final measured P as approximation to v_inf, not a certified asymptotic velocity; finite-window agreement is not the proof. Seed 102 weights [.20611645,.35528630,.43859726]. Tight runs:

material | P(T) | residual phase(T) | phase increment over final half | increment/asymptotic prediction
---|---:|---:|---:|---:
flat | 0 | -1.23e-8 | -6.18e-9 | n/a
exp | -.759900311 | 1.197761710 | -4.29e-9 | n/a
a=.5 | -.758097382 | 53.048960508 | 15.256220331 | 1.002155600
a=1 | -.760581167 | 3.632991613 | .228194103 | 1.001577397
a=2 | -.718701923 | .699898791 | .0000591248 | 1.000730961
random mix | -.749564312 | 12.436738557 | 3.240392425 | 1.026869174

All programmed assertions passed. Max normalized energy discrepancy 4.5309446705665835e-7; max absolute change under tolerance refinement among P, total residual and last-half increment 1.2371283446555026e-6; max absolute phase-equation quadrature discrepancy .0020836068607442693 (not refined sampling). Tight phase-space action final values .707106779,.711275758,.708146098,.710701048,.741733530,.718110752 respectively. P is integrated dynamically, not imposed. One redundant overwritten scratch assignment to phase_rhs removed in replay below; no effect. Flat numerical phase drift is integration error. Unwrapped phase sample spacing adequate for omega<=sqrt(2); numerical check is not a certified uniform error bound. No independent CI, lab validation, rail-size or sample-spacing refinement; two-mass subsystem rather than broadband transport, and no claim of a novel general physical law. The exact distinction is an ordinary long-range phase effect applied to this conservative material model. It rules out endpoint stiffness and conservation alone as a universal phase selector within this family.

Replay (Python NumPy SciPy, local container):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
rng=np.random.default_rng(102)
w=rng.uniform(.3,1.,3);w/=sum(w);aa=np.array([.5,1.,2.])
def mat(x,kind):
    if kind=='flat':return 1.,0.
    if kind=='exp':return .5+.5*np.exp(x),.5*np.exp(x)
    a=aa if kind=='mix' else np.array([float(kind)])
    ww=w if kind=='mix' else np.ones(1)
    z=np.exp(a*np.arcsinh(x));return .5+.5*np.dot(ww,z),.5*np.dot(ww*a,z)/np.hypot(1,x)
def run(kind,rtol,T=4096):
    def rhs(t,y):
        x,P,q,p=y;k,g=mat(x,kind);return P,-g*q*q,p,-2*k*q
    t=np.linspace(0,T,round(T*4)+1)
    sol=solve_ivp(rhs,(0,T),[0.,0.,1.,0.],method='DOP853',t_eval=t,rtol=rtol,atol=rtol*.03)
    assert sol.success
    x,P,q,p=sol.y;k,g=np.array([mat(v,kind) for v in x]).T
    H=P*P/2+p*p/2+k*q*q;err=max(abs(H-1))
    om=np.sqrt(2*k);om0=np.sqrt(2) if kind=='flat' else 1.
    phase=np.unwrap(np.arctan2(-p/om,q));drift=phase-om0*t
    d=2*(k-om0**2/2)/(om+om0)
    J=(p*p+om*om*q*q)/(2*om)
    phase_rhs=d-(g*P/om**2)*np.sin(2*phase)/2
    quad=cumulative_trapezoid(phase_rhs,t,initial=0)
    phaseerr=max(abs(quad-drift))
    idx=np.searchsorted(t,T/2);inc=drift[-1]-drift[idx]
    if kind not in ('flat','exp'):
        a=.5 if kind=='mix' else float(kind); b=.5*w[0] if kind=='mix' else .5
        C=b*(2*abs(P[-1]))**(-a)
        pred=C*(T**(1-a)-(T/2)**(1-a))/(1-a) if a!=1 else C*np.log(2)
        ratio=inc/pred
    else: ratio=np.nan
    assert err<3e-6 and phaseerr<.006
    if kind=='flat':assert np.max(abs(P))==0 and abs(drift[-1])<1e-5
    else:assert P[-1]<0 and np.max(np.diff(P))<1e-10 and J.min()>0
    if kind in ('0.5','1.0','2.0','mix'):assert .65<ratio<1.35
    print(kind,rtol,'P',P[-1],'X/T',x[-1]/T,'drift',drift[-1],'late inc',inc,'ratio',ratio,'H err',err,'phase quadrature err',phaseerr,'J final',J[-1],flush=True)
    return np.array([P[-1],drift[-1],inc,err,phaseerr])
rows=[]
for kind in ['flat','exp','0.5','1.0','2.0','mix']:
    a=run(kind,2e-9);b=run(kind,2e-11);diff=max(abs(a[:3]-b[:3]));assert diff<2e-5;rows.append((a,b,diff))
print('max energy',max(max(a[3],b[3]) for a,b,d in rows),'max refinement',max(d for a,b,d in rows),'max phase quadrature',max(max(a[4],b[4]) for a,b,d in rows),'weights',w)
~~~

## Manager handoff / RESUME HERE

M102 accepted with global limit velocity; PA102 establishes that asymptotically frozen frequency does not imply phase convergence, and ordinary constitutive tails can manufacture logarithmic phase drift without arithmetic. For manager's next conserved redistribution model measure phase relative to calibrated carriers, local strains and material slopes, not just endpoint frequencies. Seek independently generated (rather than stipulated) inverse-time detuning, distinguish residual phase from genuine logarithmic oscillation and test if the coefficient survives random material and preparation changes. Audit next manager theorem for hidden resource constraints and phase mixing; no duplicate pulse or material sweep. No broad falsification or autonomous prime spectrum established.

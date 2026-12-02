# PA22 — 2026-12-02 — native scalar stress audit and all-temperature sign theorem

Manager handoff. Root AGENTS.md (8db0201d), docs/CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (264d7018, P-M22), MANUSCRIPT.md (8749dc77), AUDIT.md (e667c91f), AUDIT_PA21.md (7784027f) read. Dedicated AGENTS.md absent (404). Current conversation instructions used; full old transcripts and unrelated Cathedral queue not freshly recovered, not relied upon. No changes to old records, board, gates, registry, workflows or schedules. P1 OPEN.

## P-M22 independent audit — AGREE scoped

The direct lattice matrix is sqrt(A)[[exp(q),s exp(q)],[0,exp(-q)]]; det A, reciprocal quadratic form Q=e^(-2q)m²+e^(2q)(n-sm)², det 1. Metric determinant A². Real field ±k pair supplies two real oscillators, not four. Zero mode shape independent (massless free coordinate excluded). At square the stated frequency derivatives and mixed Hessian cancellation follow by explicit differentiation. In the thermal excitation ensemble w=(exp(br)-1)^(-1), differentiation gives Kiso=Kfrozen-b sum w(1+w)r_j²; quantum oscillator number variance is w(1+w). Physical stiffness difference equals force variance divided by k_B temperature, with both sides in energy units for dimensionless shape. This is the **diagonal occupation** force variance, not the variance of the full instantaneous field-force operator containing pair creation terms. Vacuum subtraction compares excitation stresses, not total shape stability. The manager's first-shell low-temperature remainder is legitimate by a discrete spectral gap and uniform summability. No assumption of thermal equilibration in isolated dynamics. Finite-rate distinction below. Independent numeric comparison executed in Python, not the manager's JS.

## New extension: all temperatures, every finite nonnegative mass, exact isothermal saddle

Define H(q,s;u)=sum_Z² exp(-u Q), theta(u)=sum_Z exp(-u n²). The thermal excitation free energy in hbar omega0 units has the positive heat-mixture representation with an overall minus sign:
 F(q,s) = -1/(2 sqrt(pi)) integral_0^infinity u^(-3/2) exp(-mu² u) B_b(u) [H(q,s;u)-1] du,
 B_b(u)=sum_{l>=1} exp(-b² l²/(4u)).
This follows from -log(1-z)=sum z^l/l and e^(-a sqrt(x))=a/(2sqrt(pi)) integral u^(-3/2) exp(-a²/(4u)-ux) du, a=bl. All weights positive. For shape derivatives near square the small-u shape-dependent part is exponentially small by Poisson summation (shape-independent leading area term); large-u derivatives decay exponentially since nonzero lattice vectors have a uniformly positive local length. B_b(u)=O_b(sqrt(u)) at large u, exponentially small at zero. Hence differentiation under the integral justified for b>0, mu>=0, including massless zero-mode omission.

At s=0, H=theta(u exp(-2q)) theta(u exp(2q)). Set D=u d/du, P(n)=exp(-u n²)/theta(u), E=E_P[n²]. Then D² log theta = u² Var_P(n²)-u E >0 for every u>0. Proof for u>=pi: n^4>=n² implies Var>=E(1-E); with a=exp(-pi), E<=2 sum_{n>=1} n² a^n=2a(1+a)/(1-a)^3<.104, so u(1-E)>1. For u<pi use theta(u)=sqrt(pi/u)theta(pi²/u), whose affine log factor contributes zero to D². Therefore H_qq(0,0;u)=8 theta(u)² D² log theta(u)>0. Related established theta log-convexity literature: Faulhuber and Steinerberger (2017), https://doi.org/10.1016/j.jmaa.2016.07.074 and https://arxiv.org/abs/1601.02972; no literature priority claimed.

For shear at fixed q, Poisson sum in n gives H=sqrt(pi/(u exp(2q))) sum_{m,k} exp(-u exp(-2q)m² - pi² k²/(u exp(2q))) cos(2pi ksm). At s=0 the second s derivative is strictly negative, since nonzero mk terms have strictly positive weight and multiply -(2pi mk)². Mixed derivative vanishes by s reflection. Thus
 **Kiso(q)<0<Kiso(s) for every b>0, finite mu>=0.**     (PA22.1)
No high-temperature or large-mass unresolved sign remains in this exact infinite-mode flat torus model. Also F(q,0) strictly decreases with |q| by strict convexity of log theta on log scale; F(q,s)>=F(q,0) with equality iff s integer, since each cosine is <=1 and the m=k=1 term is strict otherwise. The square is an exact saddle of the excitation free energy, not just low-temperature. Frozen symmetric positive occupations still give positive stiffness. No material stiffness or vacuum included. A finite discretized medium need not preserve this exact sign if cutoff errors overwhelm signal.

This mechanism is generic: any negative positive-mixture heat-trace potential with convergent derivatives shares the saddle, including -sum (1+Q)^(-a) for a>1 and arbitrary positive finite mixtures of heat kernels. It is not specific to prime geometry or RH, nor does it generate zeta zeros. Power and random mixture controls below are mathematical comparators, not actual thermal protocols.

## Finite-rate limitation — analytic extension, not dynamically simulated

For an isolated real oscillator H=(P²+omega(q)² Qosc²)/2, thermal initial state, linear harmonic prescribed shape perturbation delta q exp(-i Omega t) with causal switch-on, define A=<Qosc²>, B=<sym(Qosc P)>, C=<P²>. Equations A'=2B, B'=C-omega² A, C'=-2omega² B. At fixed shape A0= hbar(w+1/2)/omega, C0=omega² A0. Linearizing with no homogeneous initial perturbation gives delta C=-omega² delta A and
 delta A''+4omega² delta A=-4 omega omega' A0 delta q.
The generalized energy gradient is omega omega' A. Subtracting the identical vacuum response yields collisionless excitation stiffness in dimensionless drive frequency nu=Omega/omega0:
 Kcoll(j;nu)=sum w [r_jj - (r_j²/r) nu²/(4r²-(nu+i0)²)].
It reduces to frozen stiffness only at nu=0. For real subthreshold drives it decreases below Kfrozen and has pair-excitation resonances at 2r of the coupled modes (stretch first threshold 2sqrt(1+mu²); shear first threshold 2sqrt(2+mu²)). No thermal redistribution, damping or physical actuator inertia inferred from this idealized response. The actual instantaneous force has off-diagonal oscillator terms; full equal-time force variance is not the isothermal-versus-frozen difference. This correction should be carried into manager's proposed finite-rate protocol. Finite drive amplitudes near resonance require nonlinear/actuator energy budget, and the retarded prescription is a response convention, not physical loss. No finite-rate measurement or simulation claimed.

## Executed independent numerical certificate

Python container NumPy 2.3.5, SciPy 1.17.0. Positive heat kernel quadrature on log u in [-9,8], two steps .02/.01; duality used at u<pi. For 2D determinant-one Q the inverse is an integer rotation conjugate, so H(q,s;u)=(pi/u)H(q,s;pi²/u) identically, also for both derivatives. Direct mode cutoff 192. 24 beta/mass cases, 4 power-law and 20 seeded random positive mixtures. First attempt used (theta(v)-1)/2 for B at moderate v and failed a precision assertion; corrected to directly sum positive terms for v>=pi, then all assertions passed. No threshold relaxation. Max relative quadrature refinement 2.211512476564755e-15; max absolute difference vs direct stiffness normalized by frozen stiffness 1.172700683668269e-14; relative direct comparison mu<=3 max 1.3739467617103468e-8. These are numerical cross-checks, not rigorous interval enclosures.

Representative (b,mu): Kq,Ks in hbar omega0 units:
 (.5,0): -4.74910372593, .273085047874
 (4,0): -.213426792419, .0124960135099
 (.5,3): -1.54810417033e-5, 3.98207918053e-7
 (1,10): -6.46836985951e-24, 5.1484845314e-26
 (2,10): -5.06993431126e-25, 4.18066084962e-27
 (12,10): -1.68952589082e-56, 3.03910192121e-58.
Direct double-precision cancellation at (1,10) spuriously gives positive q curvature +1.73472348e-18, and at (2,10) both direct signs wrong (+2.64698e-23,-6.61744e-24). This decisively disqualifies ordinary direct subtraction as a sign test in this regime. Analytic signs PA22.1 do not depend on numerics. No lab or independent CI result.

Executed code:
~~~python
import numpy as np
from math import pi,sqrt,exp,ceil
from scipy.integrate import simpson
def moments(t):
    n=np.arange(1,max(2,ceil(sqrt(80/t)))+1,dtype=float); z=np.exp(-t*n*n)
    return 1+2*z.sum(),2*np.dot(n*n,z),2*np.dot(n**4,z)
def heat_hessian(u):
    scale=1.
    if u<pi: scale=pi/u; u=pi*pi/u
    Z,M,Q=moments(u); E=M/Z
    hq=8*Z*Z*(u*u*(Q/Z-E*E)-u*E)
    hs=-4*pi*pi*sqrt(pi/u)*M*moments(pi*pi/u)[1]
    return scale*np.array([hq,hs])
def bose_sum(v):
    if v<pi: return .5*(sqrt(pi/v)*moments(pi*pi/v)[0]-1)
    n=np.arange(1,max(2,ceil(sqrt(80/v)))+1,dtype=float); return np.exp(-v*n*n).sum()
def heat(b,mu,dx):
    x=np.linspace(-9,8,round(17/dx)+1); u=np.exp(x)
    z=np.array([heat_hessian(t) for t in u]); w=np.array([bose_sum(b*b/(4*t)) for t in u])
    return -simpson(z*(w*np.exp(-mu*mu*u)/np.sqrt(u))[:,None],x=x,axis=0)/(2*sqrt(pi))
def direct(b,mu,N):
    m,n=np.meshgrid(np.arange(-N,N+1,dtype=float),np.arange(-N,N+1,dtype=float)); ok=(m!=0)|(n!=0); m,n=m[ok],n[ok]; M=m*m+n*n;r=np.sqrt(M+mu*mu);z=np.exp(-b*r);w=z/(1-z)
    d=np.array([(n*n-m*m)/r,-m*n/r]); dd=np.array([2*M/r-d[0]**2/r,m*m/r-d[1]**2/r])
    f=np.sum(w*dd,axis=1); v=np.sum(b*w*(1+w)*d*d,axis=1)
    return f,f-v
rows=[]; errors=[]; maxref=0; direct_rel=[]
for b in [.5,1,2,4,8,12]:
    for mu in [0,1,3,10]:
        a,c=heat(b,mu,.02),heat(b,mu,.01); f,d=direct(b,mu,192)
        ref=np.max(np.abs(a-c)/np.maximum(np.abs(c),1e-100)); maxref=max(maxref,ref)
        err=np.max(np.abs(c-d)/np.maximum(f,1e-100)); errors.append(err)
        assert c[0]<0<c[1] and np.all(f>0) and ref<1e-8 and err<1e-10
        if mu<=3: direct_rel.append(np.max(np.abs(c-d)/np.abs(c)))
        rows.append((b,mu,*c,*d))
for row in rows: print('b,mu,heat q/s,direct q/s',*['%.12g'%a for a in row])
print('max heat refinement rel',maxref,'max direct difference / frozen',max(errors),'max direct relative mu<=3',max(direct_rel))
x=np.linspace(-9,8,3401); u=np.exp(x); z=np.array([heat_hessian(t) for t in u]);rng=np.random.default_rng(20261202)
for a in [1.1,1.5,2,3]:
    h=-simpson(z*(u**a*np.exp(-u))[:,None],x=x,axis=0); assert h[0]<0<h[1]; print('power',a,h)
for i in range(20):
    t=np.exp(rng.uniform(-3,4,8)); w=rng.uniform(.1,2,8); h=-w@np.array([heat_hessian(v) for v in t]); assert h[0]<0<h[1]
print('20 random mixture checks passed; all assertions passed')
~~~

Physical falsifiable prediction: for fixed area and measured mass gap, subtract independently calibrated vacuum/material stiffness and compare thermal re-equilibrated small stretch/shear against frozen occupations at same T. The equilibrium increment has opposite signs at all T in continuum model; no finite-temperature sign flip as temperature changes, though magnitude can become unmeasurably small. Use independent work measurement, symmetric power-law and random occupancy/heat-mixture controls distinguished from thermal equilibrium, verify bath/occupation and actuator timescales. For finite-rate measurement independently calibrate drive frequency, avoid pair resonances or directly measure their excitation; the above Kcoll predicts a frequency-dependent decrement even without bath. No fitted constants. No arithmetic emergence, direct hyperbolic result, or evidence that RH itself is physical law.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped native flat-torus mathematical result. Manager independent review requested for PA22.1 and collisionless extension. P-M22 analytic and numerical cross-check scoped agreement; correct interpretation of variance as diagonal occupation response. No user notification warranted: established theta mathematics applied to a particular physical model, no new fundamental physical discovery or broad decisive falsification. RESUME HERE: independent audit of next manager native hyperbolic stress, especially whether finite-mode cutoff error can reverse sign; use sign-definite representations if available. Do not repeat flat torus temperature sweep.

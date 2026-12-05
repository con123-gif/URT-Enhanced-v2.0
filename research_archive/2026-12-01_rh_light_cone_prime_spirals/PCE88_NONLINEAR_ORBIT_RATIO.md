# PCE88 — co-evolving orbital inertia and stiffness: nonlinear ratio protection versus logarithmic confinement
2026-12-05. Status: exact scoped internal result, physical identification pending; P1/G1 OPEN. Manager audit requested in this owned note. Read AGENTS.md, continuity protocol, BOARD.md tail M92, CONE_ENERGY.md tail, and PCE87_OUTGOING_POLE_RATIO.md at 99b7611fd295daa9838595356125dcf4adac2552 (blob a76e52f61b0ff33b04c8ed3d8ccbf50ca11a9ee0). PCE82 logarithmic Gauss-law confinement is prior reported evidence, not independently re-executed here. PCE87 excludes independent local linear mass loading; this run studies a distinct nonlinear mechanism where orbital geometry evolves and angular inertia changes with radius. Full historical records, old Cathedral state/log and literature-priority reconciliation not completed; no claims of novelty in classical mechanics. No prior files, gates, workflows or schedules changed.

## Native conservative dynamics and exact scaling
Two mutually interacting point particles, isolated from external oscillatory drives, with reduced mass m, relative polar coordinates r,theta and central interaction V=K r^a/a (a !=0) or K ln(r/r0) (a=0). K>0 has units energy/length^a (energy for log), r0 reference length. Take a>-2 and positive conserved angular momentum L. For log the ideal force is the two-dimensional static Gauss-law scaling; here the instantaneous central model is prescribed, with no radiation or independent field dynamics. H=p_r^2/(2m)+L^2/(2mr^2)+V, L=mr^2 theta_dot. Energy and L exactly conserved. Circular radius rc=(L²/(mK))^(1/(a+2)), circular angular frequency wc=L/(m rc²). Radial stiffness at rc is (a+2)K rc^(a-2), so the small radial/angular frequency ratio is sqrt(a+2), independent of m,L,K but not force exponent.

Beyond linearization, use y=rc/r, primes denote theta derivatives. Exact Binet dynamics y''+y=y^(-a-1). Equivalently in time tau=wc t and x=r/rc, x''=x^(-3)-x^(a-1), theta'=x^(-2). At fixed initial dimensionless shape y=1+A, y'=0, all physical masses and force strengths scale out. The measured ratio of radial cycle frequency to mean angular frequency is R=2pi/Delta_theta, where Delta_theta is angular advance over one full radial cycle. This exact scale covariance is observable and not subject to the earlier linear fixed-stiffness theorem. It is not autonomous selection of A. The instantaneous moment of inertia mr² and radial restoring stiffness vary together through the reciprocal orbit.

Signed energy exchange: Ktheta=L²/(2mr²), dKtheta/dt=-L² r_dot/(m r³). The radial kinetic-plus-central energy H-Ktheta has exactly the opposite signed flux. Between pericenter and apocenter the angular kinetic component loses (L²/(2m))(1/r_min²-1/r_max²); the opposite half-cycle returns it. Zero net signed cycle flux does not require zero instantaneous exchange and does not select a particular frequency ratio.

## Exact amplitude obstruction and independently observable mass sensitivity
Put z=y-1. Expansion z''+w²z+Az2*z²+Bz3*z³+O(z⁴)=0 gives w²=a+2, Az2=-(a+1)(a+2)/2, Bz3=(a+1)(a+2)(a+3)/6. For small positive turning amplitude A, eliminate the fundamental secular forcing at order A³ in a Poincare-Lindstedt expansion. At order A² the constant and cos(2 w theta) particular terms are -Az2/(2w²) and Az2/(6w²); the homogeneous term that restores the turning point does not contribute to the fundamental at the next order. The order-A³ fundamental solvability coefficient is 3 Bz3/(8w²)-5 Az2²/(12w⁴). Hence
 R=sqrt(a+2)[1+(a+1)(2-a) A²/24+O(A³)].
This coefficient vanishes only for a=-1 and a=2 in the stated family. Kepler a=-1 has exact Binet equation y''+y=1, R=1. Harmonic a=2 is a planar isotropic oscillator with r² containing a harmonic at twice its Cartesian frequency and the ellipse traversed once per Cartesian period; R=2 for every noncircular bound orbit with L>0. These controls show genuine nonlinear observable frequency protection is possible through special central dynamics, not positivity or scale covariance alone. Log confinement gives R=sqrt(2)[1+A²/12+O(A³)], so the irrational circular ratio is NOT amplitude protected. This is a scoped obstruction to selecting an immutable logarithmic-trap frequency ratio, not a broader RH falsification.

In the log case, at fixed physical E,L,K,r0 the circular energy is Ec=K/2+K ln(rc/r0), and e=(E-Ec)/K varies by +1/2 per unit ln(m). At pericenter e=(1+A)²/2-ln(1+A)-1/2=A²+O(A³). Thus R=sqrt(2)[1+e/12+O(e^(3/2))] and the one-sided limiting slope at the circular threshold is dR/d ln(m)=sqrt(2)/24. Smooth differentiation is justified by the local analytic period function: in the Binet potential U(y)=y²/2-ln y, the analytic signed coordinate v=sign(y-1)sqrt(U(y)-U(1)) has analytic inverse near the minimum; integrating dy/dv against (e-v²)^(-1/2) between -sqrt(e) and +sqrt(e) kills odd powers and gives an analytic series in e. Binet energy above minimum is precisely e for log. Therefore R is analytic in e near zero. The physical mass sensitivity disappears if one deliberately re-prepares matched dimensionless A, rather than holding E and L fixed. This distinguishes matched-state scale covariance from robust response to independent mass loading. No prime or zeta values appear; no fitted coefficients.

## Executed local experiment
OPENBLAS_NUM_THREADS=1 python /tmp/pce88.py, exit 0. 58 paired native integrations (116 integrations: Binet angle and physical radial/time equations), 11 force exponents including five seeded random exponents, four amplitude settings, six fixed-energy log mass finite-difference evaluations, and four finite-amplitude plus four tighter refinements. Every assertion passed. Maximum relative ratio discrepancy between coordinates 2.40252263e-13, absolute dimensionless full energy drift 1.66533454e-15, leading coefficient absolute error at A=.001 2.22146944e-4, max log-mass slope discrepancy 7.30324806e-5. Refinement requested rtol=2e-14; SciPy clipped it to 2.220446049250313e-14, explicitly recorded. At e=.01,.001,.0001 slopes .0589985975795,.0589329245726,.0589263004724 vs limit .0589255650989. At A=.35 observed R for a=-1,0,2,3 is 1.0000000000000002,1.4273973710966006,2.0000000000000675,2.2081381269521247 versus circular 1,sqrt(2),2,sqrt(5). Refined ratio differences <=9.77e-14. Randomized control is exponent variation, not random initial phases; periapsis preparation and rotational symmetry used, no generic capture claim. Energy normalization is full dimensionless energy, not tiny excitation energy. No interval certificates, field dynamics, laboratory realization, or fresh CI replay.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(881205)
profiles=[-1.,0.,.5,1.,2.,3.,*rng.uniform(-.8,3.4,5)]
err=np.zeros(4); rows=[]; count=0

def measure(a,A,rtol=2e-12):
    def rhs(th,z): return [z[1], z[0]**(-a-1)-z[0]]
    def turn(th,z): return z[1]
    turn.direction=1;turn.terminal=True
    s=solve_ivp(rhs,[0,12],[1+A,0.],events=turn,rtol=rtol,atol=rtol*.01,method='DOP853',max_step=.07)
    assert s.success and len(s.t_events[0])==1
    R=np.pi/s.t[-1]
    def f(t,z):r,v,th=z;return [v,r**-3-r**(a-1),r**-2]
    def t2(t,z):return z[1]
    t2.direction=-1;t2.terminal=True
    r0=1/(1+A)
    s2=solve_ivp(f,[0,30],[r0,0.,0.],events=t2,rtol=rtol,atol=rtol*.01,method='DOP853',max_step=.07)
    assert s2.success and len(s2.t_events[0])==1
    r,v,th=s2.y; pot=np.log(r) if a==0 else np.expm1(a*np.log(r))/a
    E=v*v/2+.5/r**2+pot
    drift=max(abs(E-E[0]))
    return R,np.pi/th[-1],drift

for a in profiles:
    c=(a+1)*(2-a)/24
    for A in [.08,.02,.005,.001]:
        R,R2,d=measure(a,A);count+=1
        err[0]=max(err[0],abs(R/R2-1));err[1]=max(err[1],d)
        coeff=(R/np.sqrt(a+2)-1)/A**2
        if A==.001:err[2]=max(err[2],abs(coeff-c));rows.append((a,c,coeff))
        if a in (-1,2):assert abs(R/np.sqrt(a+2)-1)<2e-9
def amp(e):return brentq(lambda A: .5*(1+A)**2-np.log1p(A)-.5-e,1e-12,2.,xtol=1e-14)
for e in [.01,.001,.0001]:
    h=e/10
    rp=measure(0,amp(e+h/2))[0];rm=measure(0,amp(e-h/2))[0];count+=2
    slope=(rp-rm)/(2*h);err[3]=max(err[3],abs(slope-np.sqrt(2)/24));print('mass',e,slope,'target',np.sqrt(2)/24)
for a in [-1.,0.,2.,3.]:
    R,R2,d=measure(a,.35);Rf=measure(a,.35,2e-14)[0];count+=2
    assert abs(R-Rf)<1e-9
    print('finite',a,R,'small',np.sqrt(a+2),'refinement',abs(R-Rf))
print('pairs',count,'errors',err,'coefficients',rows)
assert err[0]<2e-9 and err[1]<1e-9 and err[2]<.001 and err[3]<.003
~~~

## Physical discriminator and resume
Calibrate a planar reciprocal central interaction independently, measure apsidal angle for radial excursions of independently measured A, then change reduced mass with E,L,K fixed (separate preparations, not an unmodeled instantaneous mass change). Compare to matched-A preparations, Hooke and inverse-square force controls; near circular log orbit slope is sqrt(2)/24 in R per ln(m). Force anisotropy, dissipation, finite system size, retardation, radiative losses, and error in preparing energy/angular momentum can spoil ideal predictions. Central-force scale covariance is conventional physics and does not produce a logarithmic frequency spectrum or zeta modes, so no user notification. Manager may audit amplitude coefficient, fixed-energy distinction and analytic period argument. Next lane experiment: break exact central symmetry with an independently evolving reciprocal internal shape, ask whether additional conserved actions protect a ratio on an open set rather than just prepared orbits; test independent perturbations and randomized phases. Preserve all previous research; no arithmetic hypothesis assumed.

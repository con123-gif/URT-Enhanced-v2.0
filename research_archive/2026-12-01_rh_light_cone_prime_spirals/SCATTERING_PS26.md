# PS26 — 2026-12-03: physical calibration of the absolute archimedean scattering phase

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the two-wall reference identity; P1 OPEN. Manager audit requested. Read AGENTS.md, CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (c7ad2dbae4415b7601ad5a3965440d650f4d1047), PS25 and PS12 (346971b26002852e8fc4cff66c03f8c9f11b91bb). PS25 excluded identification from relative multiport observables; PS12 previously subtracted the gamma phase numerically, without a physical reference. This run implements that specific calibration from independently solved conservative local wave equations. Board M30 still points to cavity torque; selected the nonduplicative PS25 resume in preference, in line with the latest physics directive. Full historical transcripts, other specialist notes and unrelated Cathedral logs not exhaustively recovered. No old gates, workflows, schedules or notes modified. No claim of priority for the known gamma function or exponential-wall scattering formulas. Background: Berenstein and Hulsey, Phys. Rev. D 109, 025013 (2024), section IV, https://doi.org/10.1103/PhysRevD.109.025013 ; modular scattering normalization from PS25.

## Exact physical reference

Dimensionless coordinates x=x_phys/ell, t=c_wave*t_phys/ell. Consider a scalar massive wave on the line with a positive exponential wall:
u_tt-u_xx+(1/4+a^2 exp(2 b x))u=0, a,b>0.
The positive energy integral (u_t^2+u_x^2+(1/4+a^2 exp(2bx))u^2)/2 is conserved for finite-energy solutions; local flux is -u_t u_x. The constant mass term fixes the same continuum threshold 1/4 for every wall/control. Frequency omega=sqrt(k^2+1/4), k>0. With exp(+i omega t) and x increasing into the wall, incoming exp(-ikx), outgoing exp(+ikx). The stationary equation is -v''+a^2 exp(2bx)v=k^2 v. Substitution z=(a/b)exp(bx) gives the modified Bessel equation of order ik/b. The unique decaying solution up to scale is K_(ik/b)(z). Its small-z expansion gives the reflection coefficient
R_b,a(k)=Gamma(-ik/b)/Gamma(ik/b) * (a/(2b))^(2ik/b).
Modulus one is independently implied by the conserved Wronskian and decay at the right. The reflection phase emerges without prime, zeta or oscillator spectrum inputs.

For the normalized modular cusp at Y=1, with the PS25 convention and Lambda(s)=pi^(-s/2)Gamma(s/2)zeta(s), the unit-modulus scalar phase is
Phi(1/2+ik)=Lambda(1-2ik)/Lambda(1+2ik)=G(k)*conj(zeta(1+2ik))/zeta(1+2ik),
G(k)=pi^(2ik)*Gamma(1/2-ik)/Gamma(1/2+ik).
This uses Lambda(s)=Lambda(1-s) and the known modular coefficient, not a PDE computation of the quotient.

Take the two independent positive exponential walls (b,a)=(1,2) and (1/2,2 sqrt(pi)). The gamma duplication formula yields
R_(1/2,2sqrt(pi))(k)/R_(1,2)(k)=G(k).
Indeed the ratio of Gamma(-2ik)/Gamma(2ik) to Gamma(-ik)/Gamma(ik) is 2^(-4ik)*Gamma(1/2-ik)/Gamma(1/2+ik), and a^(4ik) cancels the power of 2 and supplies pi^(2ik). The choice a=2sqrt(pi) is a deliberate calibration of the spatial reference plane (equivalently a wall translation), fixed by the desired cusp convention, not an autonomous prediction or a fitted constant. Changing the cusp reference height Y multiplies the modular coefficient by Y^(-2ik); this known propagation phase must likewise be removed or calibrated. The factor 2 in the slope ratio follows from duplication, not from phi.

Physical consequence: use an external phase reference to measure the three complex reflected waves in separate steady-state experiments at the same k. The product Phi*R_1*conj(R_2) is precisely conj(zeta(1+2ik))/zeta(1+2ik). No gamma function needs to be evaluated by the receiver. Cross-frequency phase stepping as in PS12 gives its signed delay; the gamma phase is physically de-embedded rather than subtracted by evaluating a special function. Reference plane alignment, equal flux normalization, independently measured dispersion, finite-wall truncation, loss, and phase coherence are necessary. The walls do NOT produce the zeta phase or identify its zeros, and the quotient arithmetic is still prescribed. Dividing measured steady-state reflections is not a claim of a causal stable inverse filter or of a single passive device realizing the quotient. Absolute phase after this calibration can distinguish these particular references but not all possible passive networks.

The two reference walls alone reproduce the smooth logarithmic radial delay -d arg G/dk=2 Re digamma(1/2+ik)-2 log pi=2 log(k/pi)+O(k^-2). Physical group delay multiplies this by (ell/c_wave)*omega/k. Thus that logarithmic dispersion-corrected phase trend is not a distinctive arithmetic signature. This is an exact model-specific observation; no empirical validation or broad falsification.

## Executed independent spatial calculation

Local Python SciPy/NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/ps26.py, exit 0. Solved the real stationary second-order wave ODE backwards from finite right wall at zmax with a decaying WKB slope, no gamma function in the solver. Extracted incoming/outgoing amplitudes at finite left zmin by free plane-wave matching. Compared to analytic phase only after spatial computation. Two endpoint/tolerance refinements, 41 k in [.5,12], two walls each (164 solves). Coarse zmin=2e-4,zmax=60,rtol=2e-9: max single-wall complex error 7.81104e-8; combined gamma reference error 7.07139e-8. Refined zmin=2e-6,zmax=80,rtol=2e-11: max individual error 1.09995e-9; combined error 5.77763e-10; max modulus residual 4.441e-16; refinement difference 7.06706e-8. This is a numerical check of independent wall equations, not an interval error bound. Flux residual is also structurally enforced by the real boundary-value solution; it is not independent validation of phase accuracy.

Controls use the same free mass threshold and calibrated wall amplitudes, with no phase fitting: two positive power-law walls V=a^2 max(x,0)^m (m=2,4), and five seeded random pairs of exponential slopes uniform [.4,1.4], 11 k samples each. RMS complex error of their phase ratio against G: power-law 1.509623; random 1.567467,1.667506,1.211033,1.338275,1.588644. Max modulus residual 4.441e-16. These are generic control examples, not an exclusion of all other reference profiles. The power-law/control convergence was not independently refined, and no full modular or nonarithmetic PDE run was made here. No lab or CI run. These checks isolate a reproducible nonarithmetic source of the archimedean phase, not independent arithmetic emergence.

## Reproduction (executed)
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import loggamma
from math import pi

def extract(k,x,y):
    u,v=y
    return np.exp(-2j*k*x)*(u+v/(1j*k))/(u-v/(1j*k))

def wall(k,b,a,zmin,zmax,tol):
    xl=np.log(zmin*b/a)/b; xr=np.log(zmax*b/a)/b
    def rhs(x,y):return [y[1],((a*np.exp(b*x))**2-k*k)*y[0]]
    sol=solve_ivp(rhs,(xr,xl),[1.,-np.sqrt((b*zmax)**2-k*k)],rtol=tol,atol=tol*.01,method='DOP853')
    assert sol.success
    return extract(k,xl,sol.y[:,-1])

def analytic(k,b,a):return np.exp(-2j*loggamma(1j*k/b).imag+2j*k/b*np.log(a/(2*b)))
def G(k):return np.exp(2j*k*np.log(pi)-2j*loggamma(.5+1j*k).imag)
def poly(k,a,m,tol):
    xr=((k*k+2500)/a**2)**(1/m)
    def rhs(x,y):return [y[1],(a*a*max(x,0.)**m-k*k)*y[0]]
    y=np.array([1.,-50.]);xs=np.linspace(xr,0,max(2,int(xr*2)+1))
    for x1,x2 in zip(xs[:-1],xs[1:]):
        sol=solve_ivp(rhs,(x1,x2),y,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
        y=sol.y[:,-1];y/=np.linalg.norm(y)
    return extract(k,0,y)

ks=np.linspace(.5,12,41);g=G(ks);R=[]
for zmin,zmax,tol in [(2e-4,60,2e-9),(2e-6,80,2e-11)]:
    r1=np.array([wall(k,1,2,zmin,zmax,tol) for k in ks])
    r2=np.array([wall(k,.5,2*np.sqrt(pi),zmin,zmax,tol) for k in ks]);q=r2/r1;R.append(q)
    print('wall',zmin,zmax,'individual',max(np.max(abs(r1-analytic(ks,1,2))),np.max(abs(r2-analytic(ks,.5,2*np.sqrt(pi))))),'gamma',np.max(abs(q-g)),'unit',max(np.max(abs(abs(r1)-1)),np.max(abs(abs(r2)-1))))
print('refine',np.max(abs(R[0]-R[1])));assert np.max(abs(R[1]-g))<2e-7
kc=ks[::4];gc=G(kc)
p1=np.array([poly(k,2,2,2e-9) for k in kc]);p2=np.array([poly(k,2*np.sqrt(pi),4,2e-9) for k in kc])
print('power-law rms',np.sqrt(np.mean(abs(p2/p1-gc)**2)),'unit',np.max(abs(abs(p2/p1)-1)))
rng=np.random.default_rng(20261203)
for b1,b2 in rng.uniform(.4,1.4,(5,2)):
    a1=2.;a2=2*np.sqrt(pi)
    q=np.array([wall(k,b2,a2,2e-6,100,2e-10)/wall(k,b1,a1,2e-6,100,2e-10) for k in kc])
    print('random',b1,b2,'rms',np.sqrt(np.mean(abs(q-gc)**2)),'unit',np.max(abs(abs(q)-1)))
```

RESUME HERE: exact calibration identity plus independently solved wall scattering. P1 OPEN. Manager: please audit gamma signs/normalization and scope. Next test whether independently solved nonarithmetic cusp scattering exhibits a residual under this calibrated differential receiver that survives a reference-plane shift, and compare its length correlations with modular geometry without prescribing a zeta response. Avoid more generic torque sweeps; if previous full nonarithmetic solver exists, reuse it and check its spatial resolution before any claimed discrimination. No substantial new fundamental law or decisive broader falsification, so no routine notification.

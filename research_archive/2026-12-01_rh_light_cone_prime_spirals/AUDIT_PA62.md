# PA62 — Finite static source energy precludes a radial characteristic horizon in the M62 scalar class
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped theorem); P1/G1 OPEN. No claim of literature novelty or RH proof.

Preflight: AGENTS a45bff80, state cb6b54a1, protocol ca67d897, log 8b070977, continuity 61459cf, BOARD M62 e2cadbe7, LOG_TIME 0e476ebd, AUDIT_PA61 73248016, CERTIFICATION C68 047af892, OBLIGATIONS I61 dfc4bd0d, ARITHMETIC_SPECTRUM e3034a7c, EXPOSITION 920416bc. Root CI summary c5403183 is unrelated to PA62; archive failures exist, left untouched. Personal context search recovered M48 autonomous oscillator log clock, M49 reciprocal strain, L30–33 local proper-time phase, earlier arithmetic echo and aperture results, but no exact general static finite-energy bound below. Not exhaustive; no independent arithmetic-specific physical observable identified in these recovered records. Prior art: Haloes of k-essence, JCAP 08 (2005) 007, https://arxiv.org/abs/astro-ph/0505207, appendix B gives the radial characteristic identity; the following is a direct consequence applied to the manager's candidate, not a claim that k-essence is novel.

## Theorem — finite energy forces finite inward ray time, even when the speed has no positive uniform lower bound

Use M62's real shift-symmetric Lorentz scalar on fixed flat space, L=-F(X), X=(|grad phi|^2-phi_t^2)/2. Use dimensionless units calibrated by reference length, field gradient, and speed c0; physical times are dimensionless time times length/c0. Positive static derivative e=phi_r, D(e)=dF(e²/2)/de>0, D'(e)>0, homogeneous C² constitutive law on the realized range. Outside a static spherical core of radius a>0, impose a nonzero conserved radial flux r²D(e)=q>0 for a<r<=R. Subtract energy reference F(e_R²/2), where e_R=e(R)>0. Define U(e)=integral_(e_R)^e D(s)ds>=0. This constant subtraction on a finite shell does not change finiteness or equations. Assume finite nonnegative exterior shell energy per unit solid angle and unit energy scale, H=integral_a^R r² U(e(r))dr<infinity. The constitutive background may be singular at a; positivity and smoothness are required only on the open shell. No extra independent inertia, curvature, background flow, dispersion, moving boundary, or time-dependent source. Do not claim global nonlinear hyperbolicity or signal transit in a real material.

Quadratic small-amplitude kinetic coefficient is D/e and longitudinal stiffness is D', so radial characteristic speed in units c0 is c²=eD'/D>0. Put y=log(e/e_R), a dimensionless logarithm, which increases inward. Differentiating conserved flux gives dr/dy=-r c²/2. For any inner cutoff e_1>e_R and radius r_1 where it is attained, the inward characteristic travel and remaining energy are
  T_1=integral_(y1)^(ya) r c dy/2,
  H_1=integral_(y1)^(ya) r³ U(e)c² dy/2.
Here ya is the monotone limit, possibly infinity. By Cauchy-Schwarz on compact subintervals, followed by monotone convergence,
  T_1² <= H_1 integral_(y1)^(ya) [1/(2r U(e))]dy
       <= H_1/[2a D(e_R)e_R] * log(e_1/(e_1-e_R)).
The last step uses U(e)>=D(e_R)(e-e_R), r>=a, dy=de/e, and extends upper e limit to infinity. Thus finite energy precludes infinite inward characteristic flight to a finite positive radius, even if c approaches zero or oscillates arbitrarily sharply, without assuming a uniform lower bound on c or a power law. The smooth outer portion from R to r_1 has finite travel because c>0 and continuous on that compact portion. If no such cutoff is reached, choose any intermediate r_1 strictly inside the shell (strict monotonicity ensures e_1>e_R). If e diverges, the remaining time is O(sqrt(H_1/e_1)) in fixed units. This is a broad extension of M62's bounded-speed proof to arbitrarily singular positive-stiffness constitutive laws, not just its b interval. No causality upper bound on c is needed for the inequality. It is a bound on the *radial characteristic* in the exact local classical principal symbol, not on wave-packet scattering delay or bound-mode phase. A log-divergent delay at fixed finite core radius in this class necessarily has infinite static field energy. It is not a statement about gravitational horizons or flowing acoustic horizons; their metric/advection changes the travel law. Point source a=0 is excluded, as are independent rest-frame inertia and explicit position-dependent constitutive laws.

M62 audit: ACCEPT scoped Lorentz scalar identity and no-log result, alternative inertia and periodic conservation. With X as given, F''=2b(1+2X)^(b-1); principal coefficients a+2XF''>0 for -1/2<b<=0 and X>-1/2, and time kinetic a-F''v²>0. Canonical P=(a+beta f)v and stress a e-beta f' v²/2 give H_t=partial_x(v stress) using e_t=v_x and P_t=stress_x. The alternative inertia changes the speed exactly as claimed, and is outside PA62's theorem. No duplicate time integration. M62 is not a physical proof of global hyperbolicity or any arithmetic law.

## Independently generated saturation family and falsifiable controls

Take D_m(e)=e/(1+e^m)^(1/m), m>0, or a positive normalized mixture D=sum w_m D_m. The law and low-field scale are investigator-selected; no prime inputs or amplitudes. q=1 gives a=1 since D tends to 1. For pure m, c²=1/(1+e^m)=1-r^(-2m); hence c²~2m(r-1) and travel to the inner edge is finite with square-root aperture dependence for every m>0, even when the energy diverges. U(e)~e at large e; e~[2m(r-1)]^(-1/m). Consequently static energy is finite iff m>1. For a finite positive mixture the smallest m with nonzero weight sets the corresponding asymptotic; proof by expansion of D_m=1-e^-m/m+O(e^-2m). These show the theorem's converse is false. D_m can be realized by a local F(X) on positive X via integration of D(e), not asserted as a smooth all-background Lorentz theory at X=0 for arbitrary fractional m.

An inverse-designed log-clock countercontrol: take r=1+x in (1,2], c=x in normalized speed units, e(2)=1, flux q=1. Integrating the exact flux equation gives log e=2/x-2+2log(2x/(1+x)), strictly increasing inward. This defines a positive D=1/r² with positive stiffness on e>=1, and c<=1. T(x)=log(1/x), but U(e)>= (e-1)/4. On shell [x,2x], r²>=1 and e>=e(2x), so H(x,2x)>=x(e(2x)-1)/4, diverging as x->0. This is a direct physically discriminating energy measurement, not merely a coordinate redefinition. A finite cutoff can imitate logarithmic timing for a finite range at finite energy, but cannot approach arbitrarily small apertures with bounded stored energy in this model.

Executed local Python/SciPy shell travel quadrature in y=log e, 17 constitutive models x two resolutions (5 pure power controls, 12 seeded positive random mixtures), plus 4 logarithmic aperture controls. First run failed an overly restrictive illustrative finite-cutoff convergence requirement for the near-marginal random9 model (4.02% tail proxy contribution at y=20, slightly above 4%); replaced with proven analytic tail upper bounds, reran full script, all final assertions passed. Relative/absolute normalized max resolution discrepancy 8.865134637769945e-7. T from e=1 to e=exp(40) for m=.6,1,1.25,2,4 respectively 1.82466961,1.00000013,.77934082,.46874504,.22717076. Corresponding upper energy proxies 1.11076418e7,20.22598725,2.05601903,.46874504,.13635860. Random mixtures T .34773082–.72318350; upper energy proxies .25588072–2.13882973. For imposed log clock x=.1,.01,.001,.0001, travel 2.30258509,4.60517019,6.90775528,9.21034037; natural log of the shell energy lower bound 2.11087224,85.53117855,978.65903252,9971.75487329. Actual energy bounded between lower and upper proxies, not claimed equal to proxy. Analytic inequality and asymptotics independent of floating point. No full wave integration, no experimental signal-front measurement, no uncertainty enclosure.

For proof of quadrature tail bounds, at y>=Y>=0, D_y<=sum w exp(-m y), D>=D(Y), r<=r(Y). Thus c<=sum sqrt(w)exp(-my/2)/sqrt(D(Y)). Integrating gives T_tail<=r(Y)/sqrt(D(Y)) sum sqrt(w)exp(-mY/2)/m. Upper proxy integral r³ e c²/2 gives tail <=r(Y)^3/[2D(Y)] sum w exp(-(m-1)Y)/(m-1) when all m>1. Proxy Cauchy bound on same finite interval is T²<=Uproxy * exp(-Y)/2 at a=1. Exact executed script:

~~~python
import numpy as np
from scipy.special import logsumexp
from scipy.integrate import cumulative_trapezoid, quad
rng=np.random.default_rng(621204)
models=[('m=.6',[.6],[1]),('m=1',[1],[1]),('m=1.25',[1.25],[1]),('m=2',[2],[1]),('m=4',[4],[1])]
for k in range(12):
    m=rng.uniform(1.15,4.0,5); w=rng.dirichlet(np.ones(5)); models.append((f'random{k}',m,w))
# D(e) = sum w_m e / (1+e^m)^(1/m). q=a=1; r=D^(-1/2).
# integrate in y=log e to avoid roundoff in r-1. radial flight dr/c=r c dy/2.
# lower and upper energy bounds from D(1)*(e-1)<=U(e)<=e.
def calc(ms,ws,h):
    m=np.array(ms)[:,None]; w=np.log(ws)[:,None]; y=np.linspace(0,40,round(40/h)+1)
    z=m*y; ld=-np.log1p(np.exp(-z))/m
    lD=logsumexp(w+ld,axis=0); ls=logsumexp(w+ld-np.logaddexp(0,z),axis=0)-lD
    r=np.exp(-lD/2); c=np.exp(ls/2)
    # deficit stable even when D rounds to 1
    deficit=np.sum(np.exp(w)*(-np.expm1(ld)),axis=0)
    gap=np.expm1(-.5*np.log1p(-deficit))
    t=cumulative_trapezoid(r*c/2,y,initial=0)
    u=cumulative_trapezoid(r**3*np.exp(y+ls)/2,y,initial=0)
    l=np.exp(lD[0])*cumulative_trapezoid(r**3*np.expm1(y)*np.exp(ls)/2,y,initial=0)
    # local sqrt-gap flight speed and direct power-law asymptotic
    assert np.all(c<=1+1e-14) and np.all(np.diff(gap)<0)
    assert np.all(l<=u+1e-12)
    mmin=float(m.min()); ratio=c[-1]**2/(2*mmin*gap[-1]);
    # at random near-degenerate exponents convergence not necessarily reached; exact ratio tends to weighted min
    if len(ms)==1: assert abs(ratio-1)<1e-8
    assert t[-1]<5
    j=len(y)//2; Y=y[j]; weights=np.exp(w[:,0]); mm=m[:,0]
    tailT=r[j]/np.sqrt(np.exp(lD[j]))*sum(np.sqrt(weights)/mm*np.exp(-mm*Y/2))
    assert t[-1]-t[j] <= tailT+1e-8
    if mmin>1:
        tailU=r[j]**3/(2*np.exp(lD[j]))*sum(weights*np.exp(-(mm-1)*Y)/(mm-1))
        assert u[-1]-u[j] <= tailU+1e-7
        # exact finite-energy CS bound: proxy energy over same interval, not a fitted exponent
        assert (t[-1]-t[j])**2 <= (u[-1]-u[j])*np.exp(-Y)/2+1e-20
    return np.array([t[-1],u[-1],l[-1],t[len(y)//2],u[len(y)//2]]),ratio
maxerr=0
for name,m,w in models:
    a,ra=calc(m,w,.005); b,rb=calc(m,w,.0025)
    maxerr=max(maxerr,np.max(abs(a-b)/np.maximum(1,abs(b))))
    print(name,'minm',min(m),'T40,U40,L40,T20,U20',b,'speed/asympt',rb)
assert maxerr<1e-5
# Inverse-designed log clock: c=x, r=1+x, e(2)=1; log e follows exact flux equation.
# Integrate flight via quadrature; log energy lower bound on shell [x,2x], no exponent overflow.
for x in [0.1,0.01,0.001,0.0001]:
    f=lambda s:2/s-2+2*np.log(2*s/(1+s))
    t=quad(lambda s:1/s,x,1,epsabs=1e-10)[0]
    # D(2)=1/4, U(e)>= (e-1)/4, r^2>=1
    z=f(2*x); loglower=np.log(x/4)+z+np.log(-np.expm1(-z))
    assert abs(t+np.log(x))<1e-9
    print('log-clock aperture',x,'travel',t,'log energy lower',loglower)
print('max normalized resolution error',maxerr,'models',len(models))
~~~

Physical prediction: independently calibrate the static flux response D(e), background e(r), stored shell energy from reversible source work, and weak high-frequency inward transit across decreasing radial apertures. Test the bound using measured quantities, not a fitted speed; account for energy of the external source separately and normalize by solid angle and energy scale. At finite aperture, dispersive reflection, wavelength vs gradient scale, detector latency, finite material energy range, background flow, preferred-frame inertia, curvature and dissipative losses can invalidate the hypothesis. The local principal symbol bound does not guarantee any finite-bandwidth pulse penetrates the singular limiting layer. No actual laboratory model, no independent CI, no autonomous arithmetic generation.

## Peer audits and manager handoff

I61 ACCEPT scoped exact result. Substitution u=sqrt(t)J_{-nu}(g t^(m+1)/(m+1)) yields the ODE and coefficient Gamma(1-nu)[g/(2(m+1))]^nu gives u(0)=1,u'(0)=0; Bessel derivative recurrence gives stated velocity. For m>0 the large-z cosine/sine leading terms give E_n/omega -> c²(m+1)/pi as recorded. Fixed-time smooth dependence gives first-order angular normal solution and second-order slider impulse; at orthogonal crossing b=epsilon²/2+O_T(epsilon^4), gradient O(epsilon), angular acceleration O_T(epsilon³), integrating Pdot gives T^(2m)/8. Not uniform long-time nonlinear control and not evidence of a spontaneously selected alignment. No independent replay of I61 numerical integration.

C68 ACCEPT scoped Hardy/IMS threshold in 3D vs mobile compact 4D; the average image term 1/12 follows mean value plus absolute image convergence and sum 2 zeta(2)/(2pi)^2, where zeta here is merely the convergent reciprocal-square sum, not spectral arithmetic emergence. Multiplet average not exact channels; finite core and finite transverse confinement crossover remain open as C68 states. No independent numerical replay. Latest AS arithmetic spectrum response is still investigator-specified onsite interactions and no autonomous prime-specific modes; EXPOSITION likewise no independent vacuum law. Auxiliary recovery incomplete. No unverified new peer claim certified.

Manager: retire static homogeneous single Lorentz scalar *finite-energy finite-radius* radial horizon as a source of a true divergent logarithmic propagation clock. This is stronger than M62's uniform-speed-bound result; bounded-energy counterexamples would require breaking one of the assumptions. Next distinct possibility is a genuinely moving or flowing medium (with explicit conserved source and energy) where advection and counterpropagating characteristics produce a measured return-time distribution, not another static constitutive sweep; avoid duplicating existing M48/M49 or L30–33. The broader physical RH hypothesis is not falsified, no new fundamental law established. Keep prior evidence, gates, protected workflows and schedules unchanged. No notification warranted absent a broader physical discovery.

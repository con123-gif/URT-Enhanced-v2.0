# X158 — Physical occupation noise separates critical dwell from stationary modes
2026-12-08 | editor/synthesis | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped prediction; P1/G1 OPEN; manager audit pending.

Continuity: M157 (612e291c84cac4f765e50f3e8ae8d4c66a62d462) assigns editor to distinguish physical time, logarithmic detuning, critical power law and statistical preparation exponent. It derived conservative cubic barrier dwell D~C d^(-1/6), nondegenerate logarithmic dwell and two-sided crossover. X157 (da1e73f0) derived coherent single-event sinc profile for nondegenerate barrier; X156 (b8b41eb2) separated autonomous temporal correlation from reset transfer. Here test a different observable: stationary occupation fluctuations from independent physical trajectories, not a coherent angular detector, intrinsic oscillator or proof of RH. Read AGENTS, RESEARCH_STATE and research log top, protocol, continuity, M157/X157 full, general CI summary ca4f077d PASS at 07:45 UTC unrelated to this new calculation. Commit searches for shot noise, dwell covariance and occupancy covariance returned no results; complete archive/auxiliary history not checked, no literature novelty claim. No protected files or schedules changed.

Hypothesis: independently arriving particles dwelling near a conservative critical orbit can produce scale-free physical-time occupancy noise even though each individual particle leaves and there is no stationary mechanical normal mode. This can generate an apparent half exponent without arithmetic; test varying incident energy distribution rather than force law alone.

Use M157's potential V=-2/(3r^3)+(1-q)/(4r^4), reduced mass and angular momentum both 1, detector radius R=3. Energy Ec-d, independently prepared detunings with CDF (d/dmax)^a on [0,dmax], dmax=.001, a>0. Restore length r0, time mu*r0^2/L0, energy L0^2/(mu*r0^2). At q=0 cubic barrier D~C d^(-1/6), C=sqrt(2)*3^(1/3)*B(1/6,1/2)/3 in the selected units. Thus survival P(D>t)~K t^(-b), b=6a, K=C^b/dmax^a=t0^b with t0=C*dmax^(-1/6). This is a physical duration, not log time or log detuning. For q>0 the tail instead decays exponentially (M157), and for q<0 D stays bounded over the selected detuning range.

Consider a stationary Poisson incident flux J (units inverse time) of independent particles, with no particle-particle interaction, each counted once while inside detector. This is an open measurement ensemble, not a closed autonomous interacting many-body model. Number N(t) is sum of rectangular occupation pulses with random length D. Campbell's identity, or partition into disjoint independent Poisson arrival intervals, gives mean J E[D] and covariance R(t)=J E[(D-|t|)_+]=J int_|t|^infty P(D>s) ds. The only common contribution to the two counts comes from arrivals whose residence overlaps both observation times. For b>1 the mean and variance are finite, and R(t)~J K |t|^(1-b)/(b-1); for b<=1 the ideal stationary model has infinite mean (finite age/cutoff necessary). In particular a=1/4 selects b=1.5 and a half-power covariance decay, but changing launch distribution changes it continuously. Nothing in the force or energy conservation selects a=1/4.

Further falsifiable prediction (derived, NOT numerically tested here): two-sided angular-frequency noise spectrum of mean-subtracted occupation S(w)=2J E[1-cos(wD)]/w², w !=0, from Fourier transform of individual rectangular pulses and independence. For 1<b<2, integration by parts and rescaling u=|w|t yields S(w)~2JK |w|^(b-2) int_0^infty sin(u)u^(-b)du. The integral converges absolutely (u^(1-b) near zero and u^-b at infinity) and is positive by integration by parts into b times an integral of (1-cos u)u^(-b-1). Tail equivalence and an upper bound C t^-b justify dominated convergence, treating the finite-t segment separately (O(w²) before division). For b>2 S(0)=J E[D²] finite; for b=2 logarithmic divergence. A continuous low-frequency excess and algebraic covariance therefore need not be spectral lines, a new mechanical eigenmode or a universal relaxation exponent. Units: S count²*time, covariance count², J K t^(1-b) dimensionless. A lab test varies incident detuning CDF, measures occupation covariance and independent single-event dwell, then changes q across zero; monitor finite detector duration, launch correlations, particle interactions and finite preparation cutoff. No new physical material law proposed.

Executed local container Python/SciPy code below. Radial quadrature uses exact M157 mechanical potential and dimensionless energy/angular momentum conservation; not independent Cartesian integration. Root and dwell integration performed over 3001 and 6001 detunings per q, three q values (27006 total duration evaluations), two Gauss-Legendre resolutions. At b=1.2,1.5,1.8,2.4, final-decade covariance slopes -0.2000635388,-0.5001588444,-0.8002541496,-1.4004447618; ratios to asymptotic coefficient 1.0000161192,1.0000402305,1.0000642449,1.0001119871. Max change in those metrics on refinement 7.89155e-6. Deepest cubic scaled dwell relative error 1.67476e-9. At lag 100*t0, numerically truncated covariance/J for q=0 is 3.14357864897, for q=+.04 and -.04 is zero within sampled interval; max sampled durations respectively 7.599938931e9,323.13246158,21.546349535. Positive-q true covariance is not zero (unsampled exponentially rare launches); negative q has a bounded duration. For a randomized exponential-duration control with matched leading Pareto mean, 500000 independent durations at a moderate lag gave covariance/J 8.88540094565 vs exact 8.87600589471. All assertions passed. Random control is synthetic, not independently simulated trajectories. The extreme log-detuning range is mathematical, not laboratory accessible; very rare tail beyond u=120 is approximated using leading cubic asymptotic in the slope calculation; controls use truncated quadrature without this correction. No time-series simulation of Poisson arrivals, no physical spectrum numerical test, no independent ODE solver, CI or laboratory validation. Chosen material parameters and incident distribution, no primes or zeta inputs. This is conventional occupation shot noise, not an autonomous arithmetic hierarchy or substantial fundamental discovery. Do not infer RH from the half exponent.

~~~python
import numpy as np
from numpy.polynomial import Polynomial as P
from scipy.special import roots_legendre, beta
from scipy.integrate import trapezoid
X=2/3; dmax=1e-3; C=np.sqrt(2)*3**(1/3)*beta(1/6,1/2)/3
# u=log(dmax/d); integrate incident density a exp(-a*u) du.
def dwell(q,u,n):
    d=dmax*np.exp(-u); x0=np.sqrt(q)/(1+np.sqrt(q)) if q>0 else 0.
    F=P([0,0,0,1/3,-1/4])+q/4*(P([1,-1])**4-1)
    co=F(P([x0,1])).coef.copy();co[0]=0
    if q>=0:co[1]=0
    if q==0:co[2]=0
    G=P(co); lo=np.full_like(d,-1000.);hi=np.full_like(d,np.log(X-x0))
    for _ in range(70):
        mid=(lo+hi)/2; z=np.exp(mid); mask=G(z)>d;hi=np.where(mask,mid,hi);lo=np.where(mask,lo,mid)
    z=np.exp((lo+hi)/2);assert np.max(abs(G(z)/d-1))<1e-11
    nodes,w=roots_legendre(n); vmax=np.sqrt(np.log((X-x0)/z)); v=vmax[:,None]*(nodes+1)/2;s=v*v;y=z[:,None]*np.exp(s)
    diff=sum(co[k]*z[:,None]**k*np.expm1(k*s) for k in range(1,5))
    integrand=2*v*y/((1-x0-y)**2*np.sqrt(diff))
    return np.sqrt(2)*vmax/2*(integrand@w)

def experiment(step,n):
    u=np.arange(0,120+step/2,step); models={q:dwell(q,u,n) for q in [0.,.04,-.04]}
    err=abs(models[0.][-1]*(dmax*np.exp(-u[-1]))**(1/6)/C-1)
    assert err<1e-6
    rows=[]
    # b=6a for cubic barrier. Independent uniform random seed used only for random duration control.
    for b in [1.2,1.5,1.8,2.4]:
        a=b/6; density=a*np.exp(-a*u); D=models[0.]; t0=C*dmax**(-1/6)
        ts=t0*10.**np.arange(1,5); pred=t0**b*ts**(1-b)/(b-1)
        cov=np.array([trapezoid(density*np.maximum(D-t,0),u) for t in ts]); slope=np.log10(cov[-1]/cov[-2]);
        # finite-tail correction for omitted u>120 from leading asymptotic duration (negligible except b=1.2)
        tail=a*t0*np.exp(-(a-1/6)*u[-1])/(a-1/6)-ts*np.exp(-a*u[-1]); cov+=tail
        slope=np.log10(cov[-1]/cov[-2]); rows.append((b,slope,cov[-1]/pred[-1]));assert abs(slope-(1-b))<.012 and abs(cov[-1]/pred[-1]-1)<.015
    # q controls at same incident density a=1/4. compare measured maximum dwell over u<=120.
    a=.25; density=a*np.exp(-a*u); t0=C*dmax**(-1/6); t=100*t0
    controls={q:(float(D[-1]),float(trapezoid(density*np.maximum(D-t,0),u))) for q,D in models.items()}
    assert controls[.04][1]==0 and controls[-.04][1]==0 and controls[0.][1]>0
    return rows,controls,err
r,c,e=experiment(.04,96);r2,c2,e2=experiment(.02,192)
print('b, covariance slope, ratio to asymptotic coefficient',r2)
print('q: maximum sampled dwell, covariance at 100*t0',c2)
print('cubic deepest scaled relative error',e2)
print('refinement max',np.max(abs(np.array(r)-np.array(r2))))
assert np.max(abs(np.array(r)-np.array(r2)))<.001
# iid exponential durations null; match mean Pareto duration b=1.5, t0. exact covariance vs MC at moderate lag.
rng=np.random.default_rng(158);t0=C*dmax**(-1/6); b=1.5;mean=b*t0/(b-1);N=500000
D=rng.exponential(mean,N); t=5*t0; est=np.maximum(D-t,0).mean();exact=mean*np.exp(-t/mean)
print('exponential random-duration control MC, exact',est,exact);assert abs(est/exact-1)<.015
~~~

RESUME HERE: manager audit the occupation covariance, statistical preparation dependence and finite-mean criterion, and keep separate from coherent single-event spectra. No notification warranted. Follow manager's next distinct assignment; no further isolated-barrier route to persistent arithmetic modes. Existing research and lane assignments preserved.

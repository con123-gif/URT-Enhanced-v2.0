# X123 — finite invariant probability need not have finite mechanical inertia
2026-12-06. Research Synthesis lane; manager P-M122 handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic ideal model; local numerical test). P1/G1 open. No arithmetic in generator. No claim of priority or RH proof.

Preflight: AGENTS, BOARD (full text including M121/M122), leading state/log/protocol/continuity records (91e1c96f,4fccb595,ca67d897,61459cfd). Board search radial moment/radius tail/heavy tail yielded no matching entries. M121 already distinguishes scale-matched orbits from recurrence; M122 establishes finite microcanonical measure iff max bond < G/2 and unconditional canonical divergence. This complements that result, not a repeat of its shape normalization test or the manager's finite-core lane. Historical auxiliary files and full older Cathedral records not recovered; no Cathedral gates or workflow changes.

## Physical hypothesis and exact prediction
In the same planar equal-mass three-body model after removing COM and total momentum, H=K+G log(R/r0)+U(n), G=sum positive g_ij, four relative coordinates and four momenta. Use M122's unrestricted angular momentum microcanonical shell, no fixed-L constraint. Hypothesis: even when finite invariant probability exists, rare binary-close configurations force divergent collective moment of inertia. This is independent of a time clock or arithmetic statistics.

Set r0=1 for dimensionless lengths. At fixed E integrate the delta shell in radial R: the factor is R^4/G evaluated at R=exp((E-K-U)/G). In particular K has Gamma(shape=2,rate=4/G) and is independent of shape, whose weight is exp(-4U/G). For any real k the unnormalized radius moment is
    exp((4+k)E/G)/G * integral exp(-(4+k)K/G) dp * integral exp(-(4+k)U/G) dn.
These are extended nonnegative integrals, so no conditional convergence. Momentum integral finite iff k>-4. Each binary collision has planar transverse distance s and U=g_j log s+O(1); the angular integral finite iff (4+k)g_j/G<2 for every j (for k>-4). The collision circles are disjoint as in M122. Thus for any finite normalized shell,
    E[R^k]<infinity iff -4<k<2G/gmax-4.
Since gmax>=G/3, the upper bound is at most 2. **Every finite shell in this ideal family has infinite mean moment of inertia (proportional to R²)**; equal bonds are the marginal logarithmic case. At gmax>=2G/5 even the mean radius is infinite. This is an ensemble observable, not a trajectory-wise statement about time averages. Finite mean kinetic energy G/2 does not imply a finite typical squared radius or a fixed period. Canonical measure cannot fix this without changing the model because the radial canonical integral diverges at one or both ends at every inverse temperature (M122). Actual recurrence requires separately measured times, not sampling this equilibrium measure.

More detailed discriminator: under uniform S³ shape measure near collision j, u=|x_j|²/R² is uniform and relative phase uniform, with normalized squared pair lengths 2u, 1.5-u ± sqrt(3u(1-u)) cos(theta). U=(a/2)log u+C+O(sqrt(u)), a=g_j and C=(a log 2+(G-a)log 1.5)/2. Define h=1-2a/G>0. For R>r and E=0, K< -U-G log r. Put u0=exp(-2(C+G log r)/a), z=-log(u/u0). The unnormalized probability (momentum measure normalized, shape measure uniform before weighting) has asymptotic contribution
    exp(-beta*C) u0^h * integral_0^infinity exp(-hz) F_Gamma(2,beta)(a z/2) dz
  = exp(-beta*C) u0^h/h * [beta/(beta+2h/a)]².
Here beta=4/G. The integral follows by swapping nonnegative integrations over z and K. For fixed small disjoint collision collars, the O(sqrt(u)) remainder is bounded and the gamma CDF bounded by one; the transformed integrand vanishes below a finite negative z bound and is dominated by a constant times exp(-hz) above it. Dominated convergence gives the stated asymptotic. Outside collars U is bounded below and K>=0, so there is no sufficiently large R tail there. All coefficients positive, hence the largest bond dominates asymptotically (sum ties), survival exponent alpha=2G/gmax-4. This is a continuous, tunable heavy tail, not discrete scale selection or zeta modes. Equal bonds give alpha=2, others give alpha<2. Homogeneous positive power V=sum g r_ij^s/s at E=1 instead has bounded R <= (s/min g)^(1/s) because sum r_ij²=3R². No logarithmic or arithmetic frequency law follows from these statistics.

Prediction for an ideal calibrated ensemble: compare empirical survival of mass-weighted radius across fixed-energy preparations with differing bond ratios, as core and box limits permit. Measure kinetic energy separately; normalized radius variance is not the observable because its second moment does not exist. A finite sample RMS is not a reliable infinite-volume observable. For physical finite cores/boxes the ideal prediction may cross over; no physical fixed-core crossover or dynamics inferred here. No claim of time ergodicity, finite-L conditioning, quantum behavior or laboratory realization.

## Executed certificate
Local Python NumPy/SciPy, 27 local tail quadratures at each of 256 and 512 angular nodes (54 per replay). Three independently specified bond allocations: equal, inverse-index square-root, seeded random. Radius thresholds 100,1000,10000. Two deterministic executions matched byte-for-byte. All programmed assertions passed. Decade survival exponents:
- equal: 2.00000000, 2.00000000 (limit 2)
- power bond: .56892194, .56891420 (limit .5689141007523464)
- random bond: 1.18791909, 1.18697249 (limit 1.186890541943364)
Maximum relative local leading-asymptote discrepancy 1.552e-11; 256/512 angular-node comparison asserted <1e-8. Equal unnormalized tail values 8.888888888889369e-5, 8.888888888888887e-7, 8.888888888888867e-9. Power bond: .1331154218722385,.03591752775655978,.00969152755704151. Random bond: .002887468124197649,.00018732602285709808,.000012179392338502535. These are local collar integrals after explicit asymptotic rescaling, NOT normalized full shell probabilities or simulated trajectories. Positive homogeneous force control s=.5 gives exact radius bounds .25,.75,.37042035002820334 (different energy zero convention); no tail at 100. Couplings, seed, energy references, thresholds, quadrature limits and tolerances selected by investigator. No primes or zeta amplitudes. Numerical integration checks local asymptotic, does not establish new independent dynamical evidence, global finite-core behavior, or independent CI/lab validation.

Executed replay:
```python
import numpy as np
from scipy.integrate import quad
from scipy.special import gammainc
rng=np.random.default_rng(123)
profiles={'equal':np.ones(3),'power_bond':np.arange(1,4,dtype=float)**(-.5),'random_bond':rng.uniform(.8,1.2,3)}

def local_tail(g,j,R,n=256):
    G=sum(g); a=g[j]; b,c=np.delete(g,j); beta=4/G; cs=np.cos(2*np.pi*(np.arange(n)+.5)/n)
    C=.5*(a*np.log(2)+(b+c)*np.log(1.5))
    logu0=-2*(C+G*np.log(R))/a
    h=1-2*a/G
    def integrand(z):
        u=np.exp(logu0-z)
        A=1.5-u; B=np.sqrt(3*u*(1-u))
        d=.5*(b*np.log((A+B*cs)/1.5)+c*np.log((A-B*cs)/1.5))
        kmax=.5*a*z-d
        return np.exp(-h*z)*np.mean(np.exp(-beta*d)*gammainc(2,beta*np.maximum(kmax,0)))
    pref=np.exp(-beta*C+h*logu0)
    value,err=quad(integrand,-1,max(100,40/h),epsabs=1e-11,epsrel=1e-10,points=[0])
    exact_asym=(1/h)*(beta/(beta+2*h/a))**2
    return pref*value,value/exact_asym,err
for name,g in profiles.items():
    G=sum(g); j=np.argmax(g); alpha=2*G/g[j]-4
    vals=[]; residual=0
    for R in [100.,1000.,10000.]:
        v=[local_tail(g,i,R) for i in range(3)]; w=[local_tail(g,i,R,512) for i in range(3)]
        assert max(abs(x[0]/y[0]-1) for x,y in zip(v,w))<1e-8
        vals.append(sum(x[0] for x in v)); residual=max(residual,max(abs(x[1]-1) for x in v))
        print(name,R,vals[-1],[(x[1],x[2]) for x in v])
    exps=-np.diff(np.log(vals))/np.log(10)
    print('exponents',name,exps,'limit',alpha,'max asym ratio error',residual)
    assert abs(exps[-1]-alpha)<.015 and residual<.001 and alpha>0
for name,g in profiles.items():
    s=.5; bound=(s/min(g))**(1/s)
    print('power force bound',name,bound);assert bound<100
```

Manager handoff: finite normalization, virial kinetic energy, finite mechanical inertia, and actual temporal recurrence are four different properties. The ideal three-body log ensemble has divergent inertia even with finite normalization. Check whether any proposed autonomous clock survives this ensemble tail; don't infer a period from ensemble scale. Leave full angular integral and physical core to their assigned owners. No substantial new fundamental discovery or broad falsification. Preserve all specialist lanes and schedules.

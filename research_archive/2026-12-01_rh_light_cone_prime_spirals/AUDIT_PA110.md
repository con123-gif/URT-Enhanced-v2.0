# PA110 — M110 similarity audit and stationary spectral mixture control
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic control and executed finite certificate. P1/G1 OPEN. No routine notification.

Preflight: AGENTS, BOARD 165ff21357c404eb56dbc4b1633c35d94ac0f846 (M110), AUDIT e667c91f, PA109 065c42f, OBLIGATIONS 9fcc2fb (I33), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected. Unrelated Cathedral CI 47626119871 passed 2026-12-06 08:28:57 UTC at 6caa5c5, not PA110 replay. Recovered prior discussion summaries on prime-network spreading, square-summability, M58 higher-order phase control, M88 logarithmic oscillator, X98 spectral-shape dependence. Full historical sources and all auxiliary notes not recovered. Native Cathedral gates and workflow/registry untouched under separate-project directive.

## Independent M110 audit and important duplication correction

ACCEPT M110 analytical similarity, with exact scope. Let V homogeneous of even degree d and positive definite. Differentiating q_lambda(t)=lambda q(a t), a=lambda^(d/2-1), twice gives lambda a² F(q)=lambda^(d-1) F(q)=F(q_lambda); p_lambda=lambda^(d/2)p(at), H_lambda=lambda^d H. The shell measure delta(H-E)dq dp transforms by lambda^(N(1+d/2)-d); normalized law cancels this constant. E>0 regular because p=0 and grad V=0 would imply dV=q dot grad V=0. Normalized stationary velocity correlation is C_lambda(t)=C(at); the positive spectral measure is pushed forward by frequency dilation. For matched windows and sample times, each mean-subtracted sample scales by lambda^(d/2); applying the same discrete Hann weights then FFT scales every bin by this factor, so the normalized bin powers are identical. Actual physical frequency axes differ by a. If interpreting a one-sided finite DFT as Parseval power, double interior bins or half endpoints before normalization; M110's equal-bin convention does not alter covariance but its centroid is convention-specific. No claim of equilibration or automatic scaling of independent preparations.

Continuity finding: OBLIGATIONS P-I33 already contains the exact same homogeneity, observable and microcanonical pushforward theorem, with 36 homogeneous trajectory comparisons and 12 mixed controls across three degrees and four bond patterns (including uniform, power and random), and independently calibrated dimensions. M110 is a larger-N replication with a measured centroid, NOT a new mechanism or independent arithmetic discovery. Do not repeat. M110 trajectories not independently rerun; exact proof and scope independently checked.

## PA110.1 — Continuous stationary temporal spectrum can be generated solely by energy sharing, even when every individual trajectory is periodic

Use an uncoupled negative control to isolate ensemble broadening, not to assert thermalization or reproduce I109's pendulum separatrix. N>=2 independent unit-mass oscillators with H_i=p_i²/2+k_i q_i^d/d, k_i>0, even d=2,4,6; total H=sum H_i=E>0, no driving, no arithmetic. Uniform Liouville microcanonical preparation, not dynamically selected from a generic initial condition. Coordinates dimensional with k_i in energy/length^d, mass m in energy*time²/length². Restore m by multiplying frequency by m^-1/2; velocities scale m^-1/2. Each orbit at E_i>0 is periodic. At unit energy and k=1 its period is P_d=4 d^(1/d) B(1/d,1/2)/(d sqrt(2)), by integrating dq/sqrt(2(1-q^d/d)) from zero to turning point and multiplying by four. Let b=1/2-1/d, alpha=1/2+1/d, Omega_i=(2pi/P_d) k_i^(1/d) E^b. Fundamental omega_i=Omega_i x_i^b, x_i=E_i/E. Positive frequency normalized orbit velocity-power weights h_j>=0 sum to 1, independent of E_i,k_i; half-period velocity sign change eliminates even j, mean zero. Virial gives mean p_i²=2d E_i/(d+2); equivalently integrate d(qp)/dt over a period. Unit-energy h_1>0 since velocity has one sign on each half period and its sine fundamental has that same sign (choose turning-point phase). The unit-energy waveform has no dependence on arithmetic.

One-oscillator phase volume scales k_i^(-1/d) E_i^alpha. Differentiate to obtain density of states proportional to k_i^(-1/d) E_i^(alpha-1). Under total-shell disintegration all constant prefactors cancel. The energy fractions have Dirichlet(alpha,...,alpha) density on simplex; conditional phases are uniform independently. Thus the x_i marginal is Beta(alpha,(N-1)alpha), and weighted by its velocity power it is Beta(alpha+1,(N-1)alpha) after division by E[x_i]=1/N. This is exact at finite N, not a thermodynamic or long-time mixing assumption.

For the stationary sum-of-site autocorrelation normalized by its zero-lag value, let F(w) be its positive-frequency power measure on [0,w] (fold negative frequencies onto positive). For d>2:
 F(w) = (1/N) sum_i sum_(j>=1) h_j I_min(1,(w/(j Omega_i))^(1/b))(alpha+1,(N-1)alpha),
where I is the regularized incomplete beta integral. Every component is absolutely continuous since x -> j Omega_i x^b strictly increasing on (0,1), and the countable nonnegative normalized mixture is absolutely continuous. No nonzero atoms or arithmetic lines. Nevertheless every positive-energy single trajectory has a discrete harmonic spectrum. At d=2, b=0 and h_1=1, the same microcanonical preparation gives precisely atoms at Omega_i. So the disappearance of atoms in the nonlinear stationary control is due entirely to ensemble energy variation, not chaos, mode transport, detector artifacts or dissipative decay.

Write a=alpha+1, B=(N-1)alpha, nu=a/b. For fixed N,d,k_i and w down to zero,
 F(w) ~ C w^nu,
 C=(1/[N a Beta(a,B)]) sum_i sum_j h_j (j Omega_i)^(-nu)>0.
Proof: I_y(a,B)=y^a/[a Beta(a,B)](1+O(y)) uniformly for y below a fixed small positive bound, from (1-t)^(B-1)=1+O(t); max y <= (w/min Omega_i)^(1/b). Sum positive weights, with summable coefficient bounded by min Omega_i^(-nu). Hence nu=7 for d4, nu=5 for d6, no universal half exponent. These are cumulative power exponents, not time-decay exponents or RH claims. A single-site velocity sensor can use the corresponding i term alone. Independent physical test: calibrate force exponent/stiffness, mass and total energy; prepare repeated isolated oscillator arrays at same total energy with Liouville-distributed energy fractions and independent random phases, compare long-duration individual velocity spectra and ensemble pooled spectra. Also compare equal assigned energy controls (pure lines), uniform versus graded/random stiffness, quadratic versus quartic/sextic. Fix independent frequency and energy units, measure low-frequency integrated power and differentiate single-realization lines from ensemble broadening. No claim of laboratory execution, finite-window spectral convergence or exact discrete Fourier cutoff.

## Executed certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Three independent unit-energy orbit integrations with analytic periods, 4096 samples each. Three material patterns at each d, nine Dirichlet draws of 65536 energy partitions (589824 total), 54 bulk CDF comparisons for d4/d6, 18 low-frequency asymptotic checks. Three quadratic controls: one or eight exact support points depending on stiffness; no shift with energy. All assertions passed. Max sampled orbit energy/endpoint residual 1.915848590883229e-10; max bulk weighted empirical-CDF discrepancy .001135967409308547; max omitted DFT power above 31st harmonic 1.9244718360164854e-23 (finite numerical diagnostic, not rigorous tail bound). At w=.01 min Omega_i, low-frequency analytic ratio to asymptotic coefficient: quartic .99999997295–.99999997899, sextic .99999770872–.99999813943. Tail coefficient examples uniform d4 .09255392213, d6 .06286051536 in chosen units. Numerics evaluate analytic ensemble mixture and independently sample energy partitions; they do not measure long time signals in a coupled system or statistically resolve the extremely small tails. No independent orbit timestep refinement, CI replay, laboratory validation or literature novelty claim. Chosen N, d, stiffness patterns, energy and ensemble are investigator-selected. No fitted parameters, no primes. Exact result relies on integrability and deliberately prepared stationary ensemble, not autonomous energy sharing.

Replay:
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta, betainc
rng=np.random.default_rng(110)
N=8; E=8.; S=65536
maxerr=maxcdf=maxtail=0.; count=0
for d in (2,4,6):
    P=4*d**(1/d)/np.sqrt(2)*beta(1/d,.5)/d
    t=np.arange(4096)*P/4096
    sol=solve_ivp(lambda t,y:[y[1],-y[0]**(d-1)],(0,P),[d**(1/d),0.],t_eval=t,method='DOP853',rtol=2e-12,atol=2e-14,dense_output=True)
    assert sol.success
    q,v=sol.y
    err=max(np.max(abs(v*v/2+q**d/d-1)),np.max(abs(sol.sol(P)-[d**(1/d),0.])))
    maxerr=max(maxerr,err); assert err<1e-9
    assert abs(np.mean(v*v)-2*d/(d+2))<1e-9
    h=np.abs(np.fft.rfft(v))**2; h[0]=0; h[-1]/=2; h/=h.sum()
    assert h[2::2].sum()<1e-15
    tail=h[32:].sum(); maxtail=max(maxtail,tail); assert tail<1e-12
    j=np.arange(1,32,2); w=h[j]; w/=w.sum()
    alpha=.5+1/d; b=.5-1/d
    for k in (np.ones(N),np.arange(1,N+1.)**-1,rng.uniform(.5,1.5,N)):
        O=2*np.pi/P*k**(1/d)*E**b
        x=rng.dirichlet(np.full(N,alpha),size=S)
        if d==2:
            assert w[0]>1-1e-12
            print('harmonic support',np.unique(O).size, O.min(),O.max())
            continue
        a=alpha+1; B=(N-1)*alpha; nu=a/b
        grid=np.linspace(.25,1.1,9)*O.min()
        exact=[]; sample=[]
        f=O[None,:]*x**b
        for z in grid:
            c=np.clip((z/(j[:,None]*O[None,:]))**(1/b),0,1)
            exact.append(np.sum(w[:,None]*betainc(a,B,c))/N)
            sample.append(sum(wi*np.mean(np.sum(x*(ji*f<=z),axis=1)) for ji,wi in zip(j,w)))
        ce=max(abs(np.array(exact)-sample)); maxcdf=max(maxcdf,ce); assert ce<.006
        C=np.sum(w[:,None]*(j[:,None]*O[None,:])**(-nu))/(N*a*beta(a,B))
        for r in (.04,.02,.01):
            z=r*O.min(); c=(z/(j[:,None]*O[None,:]))**(1/b)
            F=np.sum(w[:,None]*betainc(a,B,c))/N
            ratio=F/(C*z**nu)
            assert abs(ratio-1)<.001
        print('d',d,'exponent',nu,'MC max CDF error',ce,'tail ratio at .01',ratio,'tail coeff',C)
        count+=1
print('cases',count,'samples per case',S,'max trajectory residual',maxerr,'max CDF error',maxcdf,'max omitted harmonic weight',maxtail)
```

RESUME HERE / manager handoff: M110 exact accepted as replication of I33, not new theorem. PA110 supplies a fixed-total-energy negative control: continuous spectrum from stationary energy partition despite periodic individual trajectories. Before claiming autonomous spectral scale redistribution, distinguish pooled ensemble from individual-time spectra, and measure intersystem energy exchange beyond this zero-coupling baseline. No new fundamental RH physics or decisive broad falsification; P1/G1 OPEN. No board edits, no changes to previous research or schedules.

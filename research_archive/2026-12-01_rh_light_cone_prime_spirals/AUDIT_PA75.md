# PA75 — microcanonical arrival versus resident clock: exact detector-dependent decay
2026-12-04. Independent audit lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic results; P1/G1 OPEN. Root AGENTS, state/log opening, research and continuity protocols, board M75 (directory blob fda76e3cbd9d537f57d37ae17cb5b3a9d4deafd8), PA74 cbab8a23, I74 3f9fcdc5, SC76 2a4b29a8 read. Cathedral CI summary 21:35Z PASS 4e63fa2, unrelated to this certificate. Searched board for microcanonical, reactive flux, resident lifetime, horn and earlier saddle work; I74 is immediate source, previous microcanonical work concerned different models. Dedicated AGENTS.md absent; initial guessed I74 filename absent, recovered exact path via directory listing. Older transcripts and all auxiliary files not fully recovered. No change to board, other lanes, Cathedral queue, gates, registry, workflows or schedules. No literature novelty claim.

## M75 audit
For bounded stationary billiard with finite invariant collision probability, positive roof L almost everywhere, the conditional mean g=E[L|invariant sigma algebra] is strictly positive a.e.: if invariant A={g=0} has positive measure, integral_A L=0 contradicts positivity. Birkhoff then gives S_n/n->g, hence S_n/log n->infinity a.e. In fact integrability of L is not needed for the exclusion: use bounded positive truncation min(L,1) and lower-bound liminf S_n/n by its strictly positive invariant conditional mean. This does not cover infinite invariant measure, exceptional orbits, evolving boundaries or arbitrary nonstationary launch ensembles. Induced sections of positive measure with a finite return a.e. have finite normalized invariant measure, so same truncation proof applies. Collision derivative signs agree with CCW tangent t, outward n, dt/ds=-k n, dn/ds=k t. Generating function dL=-p ds+p' ds' yields canonical area preservation away from grazing and joins. Mean chord formula from phase volume 2pi A/(2P)=pi A/P. Rate vP/(pi R A) uses dimensionless area and perimeter; speed physical. Accept scoped M75; no independent full billiard replay (certification lane assigned it). Exponential tangent stretching is not logarithmic collision time, nor an arithmetic spectrum.

## I74 audit and exact constant
For fixed a>0,b>=0,m=1, I74 gives T(eps)=-log(eps)/a+C+o(1). Evaluate constant explicitly: subtract b=0 integral, dominated by b q/(2a^3) before factor 2. Limit of difference is (2/a) integral_0^1 [(1+(b/a^2)q^2)^(-1/2)-1] dq/q = (2/a) log[2/(1+sqrt(1+b/a^2))]. Thus C=(2/a) log[4a/(1+sqrt(1+b/a^2))]. Check b=0 gives (2/a)log(2a). For m>1, rescaling and integrable majorant as I74 give exponent gamma=(m-1)/(2m), with finite positive leading coefficient B. Accept I74 under fixed constitutive coefficients; not uniform in a->0 or m changing. This is flight time, not a wave decay pole.

## New physical discriminator: autonomous fixed-energy bath and two detector sampling laws
Use dimensionless H=p_q^2/2 -(a^2 q^(2m)+b q^(2m+2))/2 + H_bath, H_bath=sum_i (P_i^2/2+c_i |x_i|^r_i), c_i>0, r_i>=2, at total energy E>0, at least one bath oscillator. Physical length L, energy E0 and reference mass M; physical time T L sqrt(M/E0). All variables independent canonical pairs with suitable dimensionless scales. Static separable Hamiltonian conserves total and bath energy exactly. Restrict incoming section q=-1,p_q>0 to trajectories that cross q=+1 (H_bath<E). Outside aperture potential may be smoothly extended; first-pass results independent of extension. No primes, golden inputs or zeta modes.

The incoming microcanonical **flux** measure is delta(H-E) p_q dq_section d p_q d bath (dq_section denotes evaluation at fixed section). Integrating positive p_q cancels Jacobian, leaving uniform Liouville volume on H_bath<E; this is not uniform speed or uniform momentum preparation. By scaling each canonical pair, bath phase-volume Omega(u)=K u^alpha, alpha=sum_i (1/2+1/r_i)>0, K>0 independent of u. Define eps=2(E-H_bath). Therefore for 0<=e<=2E,
F(e)=Pr_flux(eps<=e)=1-(1-e/(2E))^alpha,
f(e)=alpha/(2E)*(1-e/(2E))^(alpha-1).
In particular for any fixed E>0, f(0+)=alpha/(2E)>0, so arrival survival S(t)=F(T^{-1}(t)) ~ A exp(-a t) for m=1, A=alpha exp(a C)/(2E). For m>1, S(t)~ A t^(-beta), beta=1/gamma=2m/(m-1), A=alpha B^beta/(2E). Bath coefficient values c_i cancel exactly from the normalized law. No tuning of incoming excess energy distribution is needed once reactive microcanonical flux is specified. Shape=1 here follows from phase volume, not general for other ensembles or E=0. For zero bath degrees there is no tail.

Now sample a uniformly random microcanonical phase-space point within the forward reactive aperture, instead of incoming crossings. Liouville phase volume in that tube is flux measure times elapsed physical time: integrate along each trajectory, or integrate positive p_q on energy shell to get dq/p_q, exactly elapsed time. Since both tails have finite mean mu=E_flux[T], normalized resident sampling is well-defined. The remaining forward lifetime R has
S_res(t)=Pr_res(R>t)= E_flux[(T-t)_+]/mu = (1/mu) integral_t^infty S(u) du.
The *total* traversal duration of the currently resident particle has law T dPr_flux(T)/mu, which differs from remaining lifetime. For exponential S, S_res/S->1/(a mu); same dimensional escape rate a sqrt(E0/M)/L. For power tail beta>1, S_res/S~t/[mu(beta-1)], so resident exponent beta-1, not beta. Exact relation -mu S_res'(t)=S(t) holds a.e. for t>=0. This is a physical change of observable without changing Hamiltonian, E or bath. For m=2 arrival exponent 4 vs resident 3, m=3 arrival 3 vs resident 2. An exponent measured by two different receiver protocols is not a universal invariant of the underlying geometry. No inference about RH. A logarithmic dwell clock and exponential lifetime can be generated by an ordinary independent conservative saddle with a microcanonical preparation. Conversely, no discrete arithmetic frequency follows: bath oscillators are separable and the longitudinal passage is a continuum. This is not a demonstration of ergodic generation of the microcanonical ensemble, phase locking or a universal decay constant.

Laboratory discriminator: calibrate static barrier and bath energies independently, prepare crossing flux with uniform bath phase-volume at fixed total E, record entrance/exit durations; separately sample the forward reactive population at random observation times under steady injection with identical incoming distribution, measure remaining exit time. Check length bias and derivative identity, then change barrier from nondegenerate to flat quartic/sextic with same bath. Vary bath stiffness independently to check cancellation. Steady injection is a measurement protocol, not an autonomous invariant probability on all phase space; use no reservoir forcing within the aperture. Require sufficient aperture and preparation resolution, separability, no damping and calibrated physical time. Finite sample, tiny excess-energy cutoff, coupling, nonstationarity or backwards-moving particles can invalidate the predictions. These are standard phase-volume/renewal identities applied to I74, not a claim of novel fundamental physics.

## Executed certificate
Local Python/NumPy/SciPy container. Three bath families (two harmonic, three power, five random exponents), each 100000 actual phase-coordinate preparations via independent gamma energy variables with random signs and stiffnesses; reconstructed energy checked. Nine threshold probability comparisons all within 1.812 standard errors; no fitted parameters. Nine saddle/bath settings, four excess energies, two quadrature resolutions for direct flight times and nested residual survival, mean residence calculated separately. All assertions passed. Max relative quadrature refinement 8.105e-15, max absolute I74 constant residual 7.117e-11. Arrival/resident exponent or rate from last two thresholds:
j,m,alpha,a,b,arrival,resident, unnormalized residual/S (divided by t for power),mean:
0,1,2,1,0,1.000000000005,1.000000000003,.9999999999999,2.447726178729
0,2,2,1,0,3.995947657507,2.996960743137,.333513214553,2.850401272761
0,3,2,1,0,2.999746218306,1.999830812208,.500017829989,3.067794578098
1,1,2.041666667,1,1.132774270,1.000000000403,1.000000000206,.999999999989,2.308813931785
1,2,2.041666667,1,.585159993,3.994904097791,2.996177133956,.333559734022,2.789410327523
1,3,2.041666667,1,1.449359589,2.998581463638,1.999013491055,.500116331903,2.941108842774
2,1,3.434251968,.803674978,1.224565818,.803674979,.803674979,1.244284103785,2.789990982034
2,2,3.434251968,1.530407925,1.274041842,3.995933557272,2.996949597215,.333513944817,2.941864128664
2,3,3.434251968,1.793852556,.639902430,2.999703318935,1.999798415234,.500022392915,3.280164682019
Tail exponent errors below 1%; quadrature not interval-certified, no full nonlinear ODE integration, no measured energy drift claim (conservation exact analytically). Resident survival computed by quadrature, not sampled physical trajectories. Selected models, energies and preparations; separable bath no dynamical exchange. Laboratory validation and independent CI remain outstanding.

Exact executed code (OPENBLAS_NUM_THREADS=1 python /tmp/pa75.py):
~~~python
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
rng=np.random.default_rng(751204)
E=1.0
baths=[[2,2],[4,6,8],[float(x) for x in rng.uniform(2,8,5)]]
def T(e,m,a,b,n):
    e=np.asarray(e); x,w=roots_legendre(n); c=(e/a**2)**(1/(2*m)); U=np.arcsinh(1/c)
    u=U[...,None]*(x+1)/2; q=c[...,None]*np.sinh(u)
    return U*np.sum(w*c[...,None]*np.cosh(u)/np.sqrt(e[...,None]+a*a*q**(2*m)+b*q**(2*m+2)),axis=-1)
def residual(e,m,a,b,alpha,n):
    x,w=roots_legendre(n); y=(x+1)/2; z=e*y**8
    f=alpha/2*(1-z/2)**(alpha-1)
    return np.sum(w/2*8*e*y**7*f*(T(z,m,a,b,n)-T(e,m,a,b,n)))
maxref=0.; maxC=0.; maxmc=0.; rows=[]
for j,powers in enumerate(baths):
    shapes=np.ravel([[.5,1/r] for r in powers]); alpha=sum(shapes)
    g=rng.gamma(np.r_[shapes,1.],size=(100000,len(shapes)+1)); g/=g.sum(axis=1,keepdims=True)
    coeff=rng.uniform(.6,1.8,len(powers)); signs=rng.choice([-1,1],size=(len(g),2*len(powers)))
    p=signs[:,::2]*np.sqrt(2*g[:,:-1:2]); x=signs[:,1::2]*(g[:,1:-1:2]/coeff)**(1/np.array(powers)); eps=2*(1-np.sum(p*p/2+coeff*abs(x)**powers,axis=1))
    assert np.max(abs(eps-2*g[:,-1]))<1e-12
    for th in [.02,.2,.8]:
        prob=-np.expm1(alpha*np.log1p(-th/2)); err=abs(np.mean(eps<=th)-prob)/np.sqrt(prob*(1-prob)/len(eps));maxmc=max(maxmc,err);assert err<5
    for m in [1,2,3]:
        a=1. if j<2 else float(rng.uniform(.6,1.8)); b=0. if j==0 else float(rng.uniform(.2,1.6)); es=np.array([1e-6,1e-8,1e-10,1e-12]); ts=T(es,m,a,b,128); ts2=T(es,m,a,b,256)
        rs=np.array([residual(e,m,a,b,alpha,128) for e in es]); rs2=np.array([residual(e,m,a,b,alpha,256) for e in es]); mean=residual(2.,m,a,b,alpha,256)+T(2.,m,a,b,256)
        maxref=max(maxref,np.max(abs(ts/ts2-1)),np.max(abs(rs/rs2-1)))
        sf=-np.expm1(alpha*np.log1p(-es/2)); sr=rs2/mean
        if m==1:
            C=2/a*np.log(4*a/(1+np.sqrt(1+b/a**2))); maxC=max(maxC,abs(ts2[-1]+np.log(es[-1])/a-C))
            arrival=-np.log(sf[-1]/sf[-2])/(ts2[-1]-ts2[-2]); resident=-np.log(sr[-1]/sr[-2])/(ts2[-1]-ts2[-2]); pred=(a,a)
            ratio=rs2[-1]/sf[-1]; assert abs(ratio*a-1)<1e-6
        else:
            arrival=-np.log(sf[-1]/sf[-2])/np.log(ts2[-1]/ts2[-2]); resident=-np.log(sr[-1]/sr[-2])/np.log(ts2[-1]/ts2[-2]); beta=2*m/(m-1);pred=(beta,beta-1)
            ratio=rs2[-1]/sf[-1]/ts2[-1]; assert abs(ratio*(beta-1)-1)<.01
        assert abs(arrival/pred[0]-1)<.01 and abs(resident/pred[1]-1)<.01
        rows.append((j,m,alpha,a,b,arrival,resident,ratio,mean))
assert maxref<1e-6 and maxC<1e-7
print('maxref',maxref,'maxC',maxC,'maxmc',maxmc)
for row in rows: print(row)
~~~

## Manager handoff / RESUME HERE
Accept M75 scoped roof result, extend via truncation; accept I74 and explicit finite constant. Before interpreting any future escaping or dilating Hamiltonian as a native logarithmic clock, distinguish incoming flux, resident residual lifetime, total resident traversal, and repeated-event count. These have different laws even under the same fixed-energy Hamiltonian. Next audit: when manager supplies a reciprocal noncompact channel model, check whether finite energy and calibrated physical length permit its asserted event rate; if it uses a saddle, test robustness under actual weak bath coupling (do not infer separable-bath formula for coupled dynamics). No fundamental discovery or decisive broad falsification; no notification. P1/G1 OPEN.

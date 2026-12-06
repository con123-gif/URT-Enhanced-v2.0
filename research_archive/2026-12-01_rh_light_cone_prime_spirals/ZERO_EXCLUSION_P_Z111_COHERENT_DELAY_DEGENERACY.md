# P-Z111 — reciprocal coherent recombination changes the return exponent at fixed energy and mean delay

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped optical multiport. P1/G1 OPEN. Manager audit requested. No routine user notification.

## Continuity and scope
Read root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD through M115 (7c1d12ad), ZERO_EXCLUSION 9dcabf1b and exact prior P-Z110 commit 59c7161abe4d8d80c7cf9b2b28e6bcd0663f0dc2. Cathedral CI summary 4522ec6d, 13:20 UTC PASS for existing checks, not this work. M115 assigns protected degeneracy with energy exchange to this lane; the manager's local detector and Integration's passive layer correlations are distinct. Recovered conversation summaries: Nov 30 18:23–18:30 reciprocal prime-resonator delay/spreading, Dec 1 06:23 original H(s), Dec 3 20:19 reciprocal two-field protected directional waveforms with energy exchange. Those are not independent experimental receipts; full original transcripts and peer auxiliary files not recovered. Here the delays are not prime logs and the observable is integrated coherent return energy with identical path weights and equal mean delay, not the prior externally specified arithmetic filter. No old project or schedules altered.

## Independent conservative model
Take d binary lossless reciprocal splitters with dimensionless energy fractions r_i in (0,1). Define real orthogonal R_i = [[sqrt(1-r_i),sqrt(r_i)],[sqrt(r_i),-sqrt(1-r_i)]], U=R_d tensor ... tensor R_1. A bank of independent matched nondispersive delay lines has positive total times t_b, b in {0,1}^d. Use time unit tau (independently calibrated), angular frequency omega in inverse tau. A splitter mesh and its reciprocal inverse, or reciprocal reflecting lines with the stated total delays, realizes S(omega)=U^T diag(exp(-i omega t_b)) U. All ports are included; S^*S=I and S^T=S. Each element is causal since all t_b>0. No gain, arithmetic inputs, nonlinear frequency conversion, or frequency-dependent impedance is assumed. Input only port 0; path energy w_b=prod r_i^b_i (1-r_i)^(1-b_i), sum w_b=1. The selected port amplitude is A(omega)=sum_b w_b exp(-i omega t_b). Other ports exchange energy with the selected port through interference; their total plus its output energy is exactly incident pulse energy. For normalized incident Gaussian envelope g(t)=pi^(-1/4) w^(-1/2) exp(-t²/(2w²)), with physical duration w tau, the integrated selected energy fraction is
 E(w)=sum_{b,c} w_b w_c exp(-(t_b-t_c)²/(4w²)).
This formula assumes zero static differential phase in the chosen real/baseband convention, or calibrated carrier phases. It follows by integrating the inner product of translated pulses, not by assuming that path energies incoherently add. As w tends to 0, E converges to sum over distinct arrival groups of squared group weight. All pulse integrals over the full time axis; for strict compact onset use a compact supported pulse narrower than the minimum nonzero gap and the resolved limit is exact. Device transfer itself is causal.

## Exact change in scaling
Common geometry t_b=2+sum b_i. Let G_k=Pr(sum independent Bernoulli(r_i)=k). Then E_common=sum_k G_k². Distinct geometry t'_b=t_b+epsilon sum_i (b_i-r_i)2^i/2^(d+1), i=0,...,d-1. At epsilon=1 all times are distinct: the within-group binary subset sums are injective and different k groups remain separated by >1/2. Minimum gap >=2^(-d-1). The weights, hardware splitter matrices, incident energy, and weighted mean flight time are identical: sum_b w_b(t'_b-t_b)=0. The resolved fraction becomes E_distinct=sum_b w_b²=prod_i(r_i²+(1-r_i)²). In particular balanced splitting gives E_common=binom(2d,d)/4^d ~ 1/sqrt(pi d) by Vandermonde and Stirling, whereas E_distinct=2^(-d).

The exponent difference is robust to unequal splitter profiles. Assume a<=r_i<=1-a, a>0 fixed. Fourier Parseval for the integer-valued sum gives
 E_common=(1/(2pi)) int_-pi^pi prod_i [1-4r_i(1-r_i)sin²(theta/2)] dtheta.
For |theta|<=1/sqrt(d) each factor >=1-theta²/4, so the product >=1-d theta²/4>=3/4. For |theta|<=pi, sin²(theta/2)>=theta²/pi² and 1-x<=exp(-x), giving an upper integrand bound exp(-4a(1-a)d theta²/pi²). Thus
 3/(4pi sqrt(d)) <= E_common <= sqrt(pi)/(4 sqrt(a(1-a)d)).
By contrast 2^(-d)<=E_distinct<=[1-2a(1-a)]^d. No fitted coefficients. This is a polynomial versus exponential change in resolved return energy without changing normalization, split ratios or mean flight time. It is not a statement about the exponent of E(T) for the arithmetic H(s).

Finite-width operational bound for 0<=epsilon<=1: within-group time differences <=epsilon/2 and inter-group differences >=1-epsilon/2. Nonnegative Gaussian overlaps give
 E_common exp(-epsilon²/(16w²)) <= E_epsilon(w) <= E_common + exp(-(1-epsilon/2)²/(4w²)).
For epsilon=1 the distinct-limit error is nonnegative and <=exp(-2^(-2d-2)/(4w²)). Thus apparent protection persists if detector pulse bandwidth cannot resolve the splitting, but disappears in the resolved limit. Limits d->infty and w->0 cannot be interchanged without controlling bandwidth; minimum delay gaps shrink exponentially in this deliberately constructed control. Degeneracy is geometrically prepared, not spontaneously selected. The time t_b grows additively with path depth, not logarithmically in an arithmetic event count. The common-spacing resonance comb is periodic; the chosen dyadic control has a larger discrete period. Neither is independent prime spectral structure.

## Executed numerical certificate
Container Python/NumPy with OPENBLAS_NUM_THREADS=1, seed 20261206. All assertions passed. Twelve depth/profile combinations d=4,8,12,16 and flat r=.5, power-law variation r_i=.2+.6/(1+i)^.7, and random r_i uniform [.2,.8]. E_common/E_distinct at d=16:
 flat .1399499341 / .00001525878906 =9171.758881;
 power .1495360667 / .00009033524343 =1655.34581;
 random .1496257921 / .00008974612862 =1667.21166.
18 direct Gaussian Gram calculations (three geometries per profile at d=4,8); at d=8 flat, common .1963806152, distinct .00390625, epsilon=1e-5 .1963770237. Explicit d=6, 64-port S at 101 frequencies for each profile and each of two geometries, total 606 full matrix evaluations. Max elementwise unitarity residual 3.9968e-15, symmetry 3.3307e-16, selected amplitude 1.2413e-15. Integrated output energy across every port checked in six cases, max total discrepancy 1.33e-15. d=6 flat return common .2255859375, distinct .0156250000001085, full sum 1 within roundoff. No actual lab test. Exact repeat script:

~~~python
import numpy as np
from math import comb
rng=np.random.default_rng(20261206)
def weights(r):
    w=np.ones(1)
    for x in r:w=np.concatenate((w*(1-x),w*x))
    return w
def model(r,scale=1):
    d=len(r);idx=np.arange(2**d);bits=(idx[:,None]>>np.arange(d))&1
    w=weights(r);k=bits.sum(1);j=2.**np.arange(d)/(2**(d+1));delta=scale*(bits@j-r@j)
    a=2+k; b=a+delta
    assert abs(w.sum()-1)<1e-13 and abs(w@a-w@b)<1e-12
    G=np.bincount(k,weights=w,minlength=d+1);E0=G@G;E1=w@w
    assert abs(E1-np.prod(r*r+(1-r)**2))<1e-13
    return bits,w,a,b,E0,E1
def pulse(w,t,width):
    z=(t[:,None]-t[None,:])/(2*width)
    return np.sum((w[:,None]*w[None,:])*np.exp(-z*z))
for d in [4,8,12,16]:
    for profile in ['flat','power','random']:
        if profile=='flat':r=np.full(d,.5)
        elif profile=='power':r=.2+.6/(1+np.arange(d))**.7
        else:r=rng.uniform(.2,.8,d)
        bits,w,a,b,E0,E1=model(r)
        if profile=='flat':assert abs(E0-comb(2*d,d)/4**d)<1e-13
        assert E0>E1
        print('resolved',d,profile,E0,E1,E0/E1)
        if d<=8:
            narrow=2.**(-d-1)/10
            _,_,_,near,_,_=model(r,scale=1e-5)
            en=[pulse(w,x,narrow) for x in [a,b,near]]
            assert abs(en[0]-E0)<1e-12 and abs(en[1]-E1)<1e-12 and abs(en[2]-E0)<.001
            print('pulse',d,profile,*en)
maxerr=0; maxsym=0; maxreturn=0
for profile in ['flat','power','random']:
    d=6;r=np.full(d,.5) if profile=='flat' else (.2+.6/(1+np.arange(d))**.7 if profile=='power' else rng.uniform(.2,.8,d))
    U=np.ones((1,1))
    for x in r:
        R=np.array([[np.sqrt(1-x),np.sqrt(x)],[np.sqrt(x),-np.sqrt(1-x)]])
        U=np.kron(R,U)
    bits,w,a,b,E0,E1=model(r)
    assert np.max(abs(U[:,0]**2-w))<1e-14
    for t in [a,b]:
        for omega in np.linspace(0,20,101):
            phase=np.exp(-1j*omega*t);S=U.T@(phase[:,None]*U)
            maxerr=max(maxerr,np.max(abs(S.conj().T@S-np.eye(len(w)))))
            maxsym=max(maxsym,np.max(abs(S-S.T)))
            maxreturn=max(maxreturn,abs(S[0,0]-w@phase))
        width=2.**(-d-1)/10
        K=np.exp(-((t[:,None]-t[None,:])/(2*width))**2)
        amp=U*U[:,0,None]
        energies=np.diag(amp.T@K@amp)
        assert abs(energies.sum()-1)<1e-12 and np.min(energies)>-1e-13
        assert abs(energies[0]-(E0 if t is a else E1))<1e-12
        print('multiport',profile,'common' if t is a else 'distinct',energies[0],energies.sum())
assert maxerr<1e-12 and maxsym<1e-12 and maxreturn<1e-12
print('max unitary, symmetry, return error',maxerr,maxsym,maxreturn)
~~~

## Physical discriminator and limitations
Calibrate lossless splitter fractions and pulse duration, prepare equal-delay and deliberately detuned line banks with mean delay matched by a common length correction, measure integrated return and every complementary port; sweep pulse width across detuning scale. Distinguish true physical delay protection from unresolved temporal overlap. This is ordinary coherent degeneracy and its loss; it is a counterexample to sufficiency of energy conservation and mean flight time for a universal return exponent in this model, not a discovery of a fundamental physical law. Geometry, dyadic detunings, splitter distributions, pulse shape, frequency range and tolerances chosen by investigator. No arithmetic structure generated, no claim of literature novelty, no independent replay or lab validation. Neither the arithmetic H(s) tail nor the earlier open signed interference estimate is paid. Finite multiport resource count 2^d grows exponentially, so this is not a fixed-size generator. 

RESUME HERE: do not repeat this engineered degeneracy sweep. Next distinguish genuinely self-generated path degeneracy under reversible dynamical delay exchange from externally matched line lengths: seek a minimal autonomous Hamiltonian with a common conserved quantity and a direct measurement of reciprocal delay splitting; coordinate with manager to avoid duplicating detector work. Manager audit requested via this record. No notification under the user's discovery threshold.

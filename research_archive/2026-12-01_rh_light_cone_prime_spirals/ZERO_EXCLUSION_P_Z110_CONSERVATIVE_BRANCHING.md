# P-Z110 — conservative branching generates a half-amplitude threshold without arithmetic

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped splitter model. P1/G1 OPEN. Manager audit requested; no routine notification.

## Continuity
Read AGENTS (a45bff80), continuity (61459cfd), research protocol (ca67d897), leading Cathedral state/log, BOARD through M114 (2118fec6), ZERO_EXCLUSION tail (9dcabf1b), and exact P-Z109 commit 03d89d2841b68b8490253a975830052083b0220f. P-Z109 rules out logarithmic proper time in the uniform incident-front reciprocal mirror model; its next proposal was independent conservative branching. P-Z107 earlier rules out finite fixed delay generators for exact arithmetic echo onsets. Here test a different, energy-conserving branching mechanism, not actual proper-time clocks. Historical full conversations and all peer notes not recovered; no literature-priority claim. The user separates this project from Cathedral gates/queue/registry. No old research or schedules changed.

## Independent physical model
A single classical wave packet with energy E0 passes through lossless two-port splitters (unitary amplitude scattering, identical impedance-normalized modes). No recombination or returns; unused input is zero. A splitter sends fractions r and 1-r of incident energy into disjoint outputs, 0<r<1. A real orthogonal 2x2 splitter with first column (sqrt(r),sqrt(1-r)) realizes the assumed energy map; phases can be set freely without changing these energy observations. Each event conserves packet energy and does not create energy. Detector threshold e>0 is an independently calibrated energy, not a microscopic law. Define x=E0/e and T=log x. Split a packet with normalized energy y>=1; record it as a terminal packet if y<1. This is an ideal adaptive switching/measurement rule; no physical time is identified with T. In a passive fixed-depth device the same stopping frontier could be reconstructed offline by recording wave energies. The actual generation-count and propagation-time observables remain separate.

For deterministic splits bounded by a<=r<=1-a, a>0, all terminal energies satisfy a<=y<1 for x>=1; finite termination follows from max child fraction <=1-a. If N is terminal count, energy conservation gives x<N<=x/a. Thus log N=T+O(1), independent of r and phases. Equal split gives N=2^(floor(log2 x)+1), including the x=2^k endpoint, hence exact logarithmic oscillation in N/x. A fixed unequal splitter yields products r^k(1-r)^l, not independent prime generators. This is a geometric logarithmic coordinate, not derived proper time.

## Exact ensemble prediction with no arithmetic inputs
Take independent uniform r on (0,1) at each branching node, without a lower bound. For a bounded nonnegative test function f on [0,1], write F(x)=E sum_leaf f(y). For x<1, F(x)=f(x). For x>=1 the conditional recursion is
 F(x)=(2/x) integral_0^x F(u) du.
F is finite and locally integrable: the expected sum of q-th powers of normalized packet energies at unrestricted depth d is x^q [2/(q+1)]^d for q>1, by iterating the conditional moment. Each internal packet at depth d has energy>=1 and hence contributes >=1 to that moment. The expected total internal count is bounded by the convergent geometric sum; the number of internal nodes is finite almost surely, and leaf count=internal count+1. This proves integrability on bounded x intervals. Put G(x)=integral_0^x F(u)du; for x>=1, G'=2G/x almost everywhere, so G(x)=G(1)x². Substitution into the exact recursion at every x>=1 yields
 F(x)=2x integral_0^1 f(u)du.
In particular E N(x)=2x exactly; the expected counting measure of terminal normalized energies is uniform with density 2x on (0,1), not a claim that the expectation of the sample-normalized empirical distribution is exactly uniform. The ensemble energy-weighted distribution has density 2u, obtained by choosing f(u)=u 1_A(u) and dividing by x. Total energy weighted measure equals one on every realization. This is a testable distinction between counting and energy spectroscopy. Independent continuous split ratios yield almost surely no atom at any specified prime-log energy, because every nonroot packet energy has a continuous distribution and the set of nodes and specified values is countable.

## Half-amplitude threshold and why it is not RH
For an unrestricted ideal tree let w_v=E_v/E0 and set M_d(q)=sum at depth d of w_v^q. For positive q, M_d(1)=1 for every realization. Since w_v<=1, q<=1 gives M_d(q)>=1, so sum over all d diverges. If r is bounded away from 0,1, q>1 gives M_d(q)<=c_q^d where c_q=max_{r in [a,1-a]}(r^q+(1-r)^q)<1. For independent uniform r, E M_d(q)=[2/(q+1)]^d, and the total is finite almost surely for each q>1 by nonnegative expectation; a countable rational sequence and monotonicity extend this to all q>1 simultaneously. To compare with the arithmetic convention, use log energy S_v=-log w_v, trial amplitude exp(-sigma S_v)=w_v^sigma, and squared trial amplitude w_v^(2sigma). Its critical sigma is 1/2, precisely the physical amplitude weighting. This all-generation observable counts the same energy at successive split stages, so divergence is not stored or emitted infinite physical energy. The coincidence with the arithmetic squared-amplitude threshold does not generate zeta poles, zeros, or the totient echo; it holds even in a random continuous-energy tree lacking arithmetic atoms. Nor does it force a unique terminal spectrum. No prime, zeta, golden or fitted constants used.

## Executed certificate
Container Python/NumPy, seed 20261206. Four x values 32,100,320,1000, each one deterministic half/unequal trajectory and 160 each bounded-uniform and full-uniform random trajectories: 1288 stopped trees. Additional 100 unrestricted depth-12 trees for each profile (400). Energy and topology assertions passed for every stopped tree, energy assertions at every generation passed. Uniform full-split N/x means 1.9923828,2.00375,2.0004883,2.0014312; final standard error 0.0019104072. At x=1000 the unweighted sample mean empirical CDF at .25,.5,.75 was .2502512,.5001374,.7503964 (not exactly the expected counting measure normalized by expected N; the approximation is explicitly a finite-sample statistic). Half-split N/x at same four x: 2,1.28,1.6,1.024; fixed unequal r=.2: 2.0625,2.11,2.034375,2.037; bounded uniform [.2,.8]: 1.5849609,1.5860625,1.5851172,1.5857125. Same conservation exponent, different distributions. At depth 12, full-uniform M_d(.8,1,1.2) means 3.5714301,1,.31645259 vs exact means 3.54070616,1,.31863082 (max relative error .00867736). All preset assertions passed; no lab or CI execution claimed.

Replay:
~~~python
import numpy as np
def tree(x,mode,rng):
    stack=[x]; leaves=[]; internal=0
    while stack:
        y=stack.pop()
        if y<1:
            leaves.append(y);continue
        internal+=1
        r={'half':.5,'power':.2}.get(mode)
        if r is None:r=rng.uniform(.2,.8) if mode=='bounded' else rng.random()
        a=r*y;stack.extend((a,y-a))
    a=np.array(leaves)
    assert len(a)==internal+1 and abs(a.sum()/x-1)<2e-13
    if mode!='uniform':assert a.min()>=min(.5 if mode=='half' else .2,1)-1e-12
    return np.array([len(a)/x,a.sum()/x,np.mean(a),np.mean(a*a),np.mean(a<=.25),np.mean(a<=.5),np.mean(a<=.75)])
rng=np.random.default_rng(20261206)
for mode in ['half','power','bounded','uniform']:
    for x in [32.,100.,320.,1000.]:
        n=1 if mode in ['half','power'] else 160
        a=np.array([tree(x,mode,rng) for i in range(n)])
        print(mode,x,n,np.round(a.mean(0),7), 'N/x se', a[:,0].std(ddof=1)/np.sqrt(n) if n>1 else 0)
        if mode=='uniform' and x==1000:
            assert abs(a[:,0].mean()-2)<.02
            assert max(abs(a[:,4:].mean(0)-[.25,.5,.75]))<.015
for mode in ['half','power','bounded','uniform']:
    vals=[]
    for rep in range(100):
        a=np.ones(1)
        for d in range(1,13):
            if mode in ['half','power']:r=np.full_like(a,.5 if mode=='half' else .2)
            else:r=rng.uniform(.2,.8,len(a)) if mode=='bounded' else rng.random(len(a))
            b=a*r;a=np.concatenate([b,a-b])
            assert abs(a.sum()-1)<2e-14
        vals.append([np.sum(a**q) for q in [.8,1,1.2]])
    v=np.mean(vals,axis=0);print('moments',mode,v)
    if mode=='uniform':
        exact=np.array([(2/(q+1))**12 for q in [.8,1,1.2]])
        print('expected',exact,'relative',v/exact-1);assert max(abs(v/exact-1))<.02
~~~

## Physical prediction and limits
Calibrate a splitter tree and incident pulse energy, vary detector threshold at fixed E0 and record disjoint terminal packets, including the power ledger. Uniform independent splitter ensemble predicts mean count 2E0/e and ensemble energy-weighted CDF u²; deterministic balanced controls predict staircase counts. Independently record propagation time to avoid falsely identifying log threshold with proper time. Split ratios, switching rule, random distribution, seeds and energy thresholds were chosen by the investigator, not derived from a fundamental Hamiltonian. Lossless ideal routing, infinite available branch depth, no recombination, no coherent interference, no spectral changes in carrier frequency. The label "power" in replay is a fixed unequal multiplicative control, not a sampled power-law distribution. No actual laboratory measurement or independent numerical replication. This result shows a generic conservation threshold, not a new fundamental physical law. No claim of RH proof or falsification of the broader hypothesis.

RESUME HERE: the lossless no-recombination energy tree cannot distinguish the arithmetic critical line from generic normalization. Next investigate reciprocal coherent recombination of branching paths with equal total energy and matched split ratios; measure interference-conditioned return amplitudes versus actual travel times, and determine whether multiplicative path constraints generate independent spectral structure rather than merely an assigned logarithmic scale. Coordinate with manager before any overlap. Preserve existing records.

# PSI109 — near-dark time scaling, attenuation crossover and a non-arithmetic half-power
2026-12-06. THEOREM / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the ideal two-stub network; P1/G1 OPEN. Manager handoff; no fundamental-discovery notification.

Preflight: AGENTS.md a45bff80; RESEARCH_STATE 91e1c96f; RESEARCH_LOG 4fccb595; RESEARCH_PROTOCOL ca67d897; CONTINUITY_PROTOCOL 61459cfd; BOARD 0636966a through M121; SPIRAL_INTERACTIONS 63cdcb79; SCATTERING 9a87e999; original PSI108 commit eaedbe4c675a01e9589bfcbc5ce17160392fff28 and its actual derivation/code read. Native summary dc21990d reports PASS at 19:12:34Z for 3d1aa51, not for this result. Personal-context retrieval recovered PSI105–108 and related manager M83–85, not an earlier attenuation-scaled dwell law or complete historical transcripts. Other archive ledgers not exhaustively read. M121 studies central forces, not this reflecting junction. Dedicated lane continuation of PSI108; no native gate, registry, old queue, workflow or schedule modifications.

## Model and independently measurable loss
Use exactly PSI108's flux-normalized equal-impedance three-port S=2J/3-I. Two reflecting arms roundtrip times 1 and r=1+epsilon, epsilon=1/n, integer n>=1. Time units are the shorter measured roundtrip; physical rates multiply its reciprocal. Start empty, incident a(t)=1 on (0,1), zero otherwise; unit input energy. Uniform traveling-amplitude loss rate eta>=0 per unit travel time gives p_j(t)=exp(-eta tau_j) q_j(t-tau_j). Local unitary junction unchanged. Total stored energy E_eta(t)=sum_j integral_(t-tau_j)^t exp(-2eta(t-u)) |q_j(u)|^2 du obeys E_eta'=|a|²-|y|²-2eta E_eta; heat is 2eta integral E_eta. This is a passive propagation model, not a driven gain or arbitrary damping of modal coordinates. The chosen rectangular pulse has finite energy and duration, but infinite RMS bandwidth; a real laboratory pulse has rounded edges.

Let A=(2pi)^(-1/2) Fourier transform of a; w=|A|²=(1-cos omega)/(pi omega²) with continuous value at zero. Set z_j=exp(-tau_j(eta+i omega)), D=3+z1+z2-z1z2, Q1=2(1+z2)/D, Q2=2(1+z1)/D. Integrated dwell F(epsilon,eta)=integral_0^infinity E_eta dt=integral w d_eta d omega, where d_eta=sum_j [(1-exp(-2eta tau_j))/(2eta)] |Q_j|², interpreted continuously at zero eta. For eta>0 the causal delay inversion is stable on the real frequency axis; equivalently q_eta[a](t)=exp(-eta t)q_0[exp(eta .)a](t) exactly by substitution into recurrence. Hence E_eta[a](t)=exp(-2eta t) E_0[exp(eta .)a](t). PSI108's exact short-pulse sum rule at opposite-parity n,n+1 gives integral E_0[b]=(2+epsilon)||b||² for ANY b supported in [0,1]. It justifies Plancherel for all relevant q and gives, by integrated Cauchy-Schwarz for the linear field maps, integral |E_0[exp(eta .)a]-E_0[a]| <= (2+epsilon)||exp(eta .)a-a|| (||exp(eta .)a||+||a||)=O(eta), uniformly epsilon<=1. Thus F(epsilon,eta) differs from integral exp(-2eta t)E_0[a](t) by O(eta). No assumption of independent modes.

## Exact scaling limit with loss
For fixed c>=0 let eta=c epsilon². Write signed odd harmonics Omega=(2k+1)pi (k in Z); S0=2+epsilon, omega_c=2Omega/S0, delta=Omega epsilon/S0, h=delta²/(2S0). At eta=0, omega=omega_c, z1=-exp(i delta), z2=-exp(-i delta), D=2(1-cos delta). For complex displacement z=eta+i u from i omega_c, expansion
D=delta²+2S0 z+O(delta^4+|delta z|+|z|²).
Both Q numerators have squared magnitude asymptotic 4delta² for u=h x, fixed x and fixed Omega as epsilon->0. Since h/epsilon²->Omega²/16, the scaled peak is
h d_eta(omega_c+h x) -> 2 / [(1+16c/Omega²)^2+x²].
Its integrated spectral mass is 2pi/(1+16c/Omega²). Away from odd harmonics d_eta converges locally uniformly to equal-arm d_eq=8/|3-exp(-i omega)|². To justify the peak limit under integration: for each fixed harmonic choose a small fixed radius, Taylor remainder above can be absorbed in the lower bound |D|>=C(delta²+eta+|u|) (real leading constant positive, real eta>=0, imaginary leading 2S0 u). Numerators are bounded by C(|delta|+eta+|u|). Consequently d_eta <= C[1+epsilon²/(epsilon²+|u|)^2] in this neighborhood for fixed c, Omega. The contribution outside |u|<=M h but inside radius b is bounded by O(b)+O(1/M) for fixed Omega. First take epsilon->0, then M->infinity, b->0. This proves the local atom limit with no omitted peak wings.

Uniform frequency-tail justification: illuminate with b_v(t)=exp(i v t) on (0,1). Its spectral weight is bounded below by a strictly positive constant on [v-1,v+1], independent of v. The conjugacy and PSI108 give integral w_v d_eta <=(2+epsilon)exp(2eta), uniformly v, hence every unit frequency interval has uniformly bounded d_eta mass for epsilon sufficiently small and fixed c. Since the actual rectangle weight is O((1+omega²)^(-1)), tails outside |omega|>R are uniformly O(1/R). This permits summing the local limits over all signed odd harmonics. PSI108 equal-arm dwell gives integral w d_eq=1. We obtain
F(epsilon,c epsilon²) -> 1 + sum_(Omega odd pi, signed) 4/(Omega²+16c)
= 1+tanh(2 sqrt(c))/(2 sqrt(c)), with c=0 continuous value 2.
The last identity follows from the ordinary antiperiodic resolvent on a unit interval: its diagonal Fourier sum sum 1/(Omega²+a²) is (1/(2a)) sum_(j in Z)(-1)^j exp(-a |j|)=tanh(a/2)/(2a), by summing the convergent images of exp(-a|x|)/(2a). Set a=4 sqrt(c); c=0 by continuity. Thus no fitting. Fixed nonzero loss need not be small relative to the narrowing linewidth: the material rate competes with mismatch squared, not mismatch. This is an exact limiting loss crossover for the chosen physical family.

## Time-domain scaling and the generic half-power
Define the finite positive dwell measure mu_epsilon by pushing E_0(t)dt forward under v=epsilon² t. Total mass 2+epsilon. For every c>=0 its Laplace transform at 2c converges by the conjugacy and preceding limit to the transform of
mu = delta_0 + f(v)dv, f(v)=sum_(j>=0) exp(-pi²(2j+1)^2 v/8), v>0.
Indeed each signed harmonic contributes weight 4/Omega² and exponential rate Omega²/8; pairing positive and negative signs gives f. The mass of f is 1. Laplace uniqueness and convergence at 0 give weak convergence of these finite measures (tightness follows from continuity at zero). Since E_0 is nonincreasing after pulse end, at each fixed v>0, bound epsilon^(-2) E_0(v/epsilon²) between averages of mu_epsilon over [v,v+b] and [v-b,v] divided by b, then use weak convergence and continuity of f and send b to zero. Thus
epsilon^(-2) E_0(v/epsilon²) -> f(v).
The same result holds for loss eta=c epsilon² with extra factor exp(-2cv): use the exact conjugacy, the integrated O(eta) input-preparation difference established above, and monotonicity of E_eta after pulse end for weak convergence and pointwise density squeeze. No numerical extrapolation is used to prove the limit. Replacing v/epsilon² by 1+v/epsilon² has the same limit by monotonicity/squeeze. At v->0 after this scaling limit, the Riemann sum over odd integers gives sqrt(v) f(v)->1/sqrt(2pi); at large v, f(v)~exp(-pi²v/8). This half-power transient is ordinary diffusion-like mode summation from odd cavity harmonics and quadratic linewidths, not evidence for RH or an emergent prime spectrum. Order of limits matters; do not claim a universal t^(-1/2) decay at fixed geometry. For any fixed non-dark geometry PSI108 implies E(t)=o(1/t), and fixed geometry rescaled by arbitrary epsilon->0 gives zero at v>0. For a smooth short pulse the same local mass mechanism replaces 4/Omega² by 2pi|A(Omega)|² (frequency-tail proof applies if w=O(omega^-2)); the scaled profile depends on excitation spectrum. Finite RMS bandwidth implies bounded initial f(0) in this limiting family, via sampled |Omega A(Omega)|² and Fourier-series Parseval for a pulse with zero endpoints and L2 derivative. Thus even the scaled half-power singularity is not a preparation-independent law.

## Executed time-domain certificate
Local container Python NumPy/SciPy, exit 0. Because both delays are integer multiples of 1/n and the chosen pulse is exactly constant within each cell, the delay outputs are exactly constant per cell in the continuum model. No sampled approximation to q or artificial discretization of the delay; E at cell endpoints computed with exact exponential propagation weights. Trapezoidal integration of weighted E is a numerical approximation only; horizon v=6 and finite epsilon leave finite tail. Four lossless near-equal trajectories n=16,32,64,96; six independent lossy trajectories n=16,32 with c=.1,.5,2; four fixed-ratio controls at n=32 (equal, rationalized golden 52/32, power 51/32, seeded random 49/32). Controls approximate exact irrational targets, do not infer irrational dynamics from rational runs. All final programmed assertions passed. Max junction/recurrence residual 2.0816681711721685e-16; max integrated energy/heat ledger endpoint residual 2.4424906541753444e-15 (includes all lossy and lossless trajectories). The direct attenuated/unmodified-input-weighted lossless comparison absolute error max .006872528576402637, consistent with finite-eta conjugacy correction; not an exact equality for an unchanged pulse. No rigorous roundoff enclosure. First execution used deprecated trapz and lossless-only ledger; final rerun uses trapezoid and all-trajectory ledger; no assertion failures.

v=.05,.2,.5,1,2: predicted scaled profile [1.78412412,.89198106,.54352273,.29122800,.08480497]. n=16 measured [1.81907614,.90891515,.55941147,.31536252,.10234633], max relative error .20684349; n=32 .10177290; n=64 .05045765; n=96 .03354144, measured [1.78895919,.89439278,.54621772,.29531466,.08764945].
For c=0,.1,.5,2 predicted dwell [2,1.88502779198,1.62818345491,1.35109172045]. At n=96 weighted lossless finite horizon results [2.00985651583,1.89248053169,1.63122191444,1.35141312417]. These are not exact physical lossy dwell integrals at finite n; conjugacy supplies the limiting equality. At v=2, n=32 fixed geometry control scaled energies: equal 4.13e-13 (roundoff floor), golden approximation 2.27e-8, power approximation .000379485, random .00077935; near equal .09343582. Controls have different delay ratios, so not matched material devices or a statistical ensemble.

Executed replay (Python):
~~~python
import numpy as np
from scipy.signal import lfilter
from math import pi
def profile(v):
    o=2*np.arange(500)+1
    return np.exp(-np.asarray(v)[...,None]*(pi*o)**2/8).sum(axis=-1)
def dwell(c):
    return 1+(np.tanh(2*np.sqrt(c))/(2*np.sqrt(c)) if c else 1)
def run(n,m,V=6,eta=0.):
    N=round(V*n**3)+n; a=np.zeros(N);a[:n]=1
    z=np.zeros(n+m+1);z[0]=1;z[n]+=np.exp(-eta)/3;z[m]+=np.exp(-eta*m/n)/3;z[n+m]-=np.exp(-eta*(1+m/n))/3
    q=[]; W=[]; incoming=[]
    for k in [m,n]:
        b=np.zeros(k+1);b[0]=2/3;b[k]=2*np.exp(-eta*k/n)/3
        q.append(lfilter(b,z,a))
    for x,k in zip(q,[n,m]):
        p=np.r_[np.zeros(k),x[:-k]]*np.exp(-eta*k/n);incoming.append(p)
        decay=np.exp(-2*eta/n);cell=-np.expm1(-2*eta/n)/(2*eta) if eta else 1/n
        power=x*x; prev=np.r_[np.zeros(k),power[:-k]]
        W.append(lfilter([cell],[1,-decay],power-decay**k*prev))
    E=W[0]+W[1];y=2*(incoming[0]+incoming[1])/3-a/3
    err=np.max(np.abs(q[0]-(-incoming[0]+2*incoming[1]+2*a)/3));err=max(err,np.max(np.abs(q[1]-(2*incoming[0]-incoming[1]+2*a)/3)))
    flux=np.max(np.abs(a*a+incoming[0]**2+incoming[1]**2-y*y-q[0]**2-q[1]**2))
    ledger=np.max(np.abs(E-lfilter([cell],[1,-decay],a*a-y*y)))
    assert max(err,flux,ledger)<1e-8
    return E, max(err,flux),ledger
if __name__=='__main__':
    vs=np.array([.05,.2,.5,1.,2.]);target=profile(vs);print('target',target)
    cs=[0,.1,.5,2.];maxflux=maxledger=maxloss=0;errors=[]
    for n in [16,32,64,96]:
        E,f,l=run(n,n+1);maxflux=max(maxflux,f);maxledger=max(maxledger,l)
        ix=np.rint(vs*n**3).astype(int)+n-1;pred=E[ix]*n*n
        er=np.max(abs(pred-target)/target);errors.append(er);print('n',n,'profile',pred,'rel',er)
        t=np.arange(1,len(E)+1)/n
        values=[np.trapezoid(np.r_[0,E*np.exp(-2*c*t/n**2)],dx=1/n) for c in cs]
        print('dwell',values,'target',[dwell(c) for c in cs])
        if n==96:assert er<.06 and max(abs(np.array(values)-[dwell(c) for c in cs]))<.025
        if n<=32:
            for c in cs[1:]:
                F,f,l=run(n,n+1,eta=c/n**2);maxflux=max(maxflux,f);maxledger=max(maxledger,l)
                diff=np.max(abs(F-E*np.exp(-2*c*t/n**2)));maxloss=max(maxloss,diff)
                assert diff<4*c/n**2
    assert errors[-1]<errors[0]
    rng=np.random.default_rng(109);n=32
    for name,r in [('equal',1.),('gold',(1+np.sqrt(5))/2),('power',2**(2/3)),('random',rng.uniform(1.1,1.9))]:
        m=round(n*r);E,f,l=run(n,m,V=2);maxflux=max(maxflux,f);maxledger=max(maxledger,l)
        ix=np.rint(vs*n**3).astype(int)+n-1
        print('control',name,m/n,E[ix]*n*n)
    print('max flux',maxflux,'max ledger',maxledger,'max attenuation approximation absolute error',maxloss)
~~~

## Physical discriminator and handoff
Measure short arm delay tau and fractional mismatch epsilon independently, use a calibrated propagation amplitude decay rate gamma in inverse seconds. In dimensional variables c=gamma tau/epsilon² and v=epsilon² t_phys/tau. Dwell normalized by tau must tend to the tanh crossover under these matched sweeps for the rectangle input; scaled stored energy E/E_in/epsilon² must tend to exp(-2cv) f(v). A finite-bandwidth pulse instead has measurable harmonic weights; a smooth zero-endpoint pulse removes the initial half-power singularity in scaled time. Independent calibration of detector floor, group velocity, loss dispersion, impedance and input spectrum needed. Actual hardware may invalidate ideal delays; no lab test or claim of literature novelty. The analytic mechanism is an ordinary near-dark cavity and does not autonomously generate prime lengths, frequencies or a universal critical exponent. Parameters, n, pulse and controls investigator-selected. No independent audit yet. Manager may audit local peak lower bound, uniform frequency-tail and Laplace-measure squeeze; no other lane edits.

RESUME HERE: Retire this passive two-arm ladder as a direct RH generator: its half-power arises from imposed equal-arm harmonic ladder and preparation, and attenuation crossover is model-specific. Next distinct attempt: autonomously varying reciprocal delay geometry with an independently calibrated mechanical energy budget, looking for discrete stable length selection rather than more fixed-stub sweeps; check board for overlap before proceeding. No notification unless a genuinely discriminating physical discovery or decisive broader falsification emerges.
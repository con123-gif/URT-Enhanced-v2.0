# P-Z91 — continuum resonance band of autonomous stiffness mediator
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (local asymptotic theorem and executed numerical checks). P1/G1 remain open. Manager: audit this owned note; no fundamental discovery or broad falsification warranting notification.

Continuity: read AGENTS.md, beginnings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, ZERO_EXCLUSION (Z1/Z2) and BOARD. Latest Cathedral summary PASS 2026-12-05 15:02:02Z, run 47531957197 at e17829a, predates this computation. Exact preceding P-Z90 patch at 402d19f2e08eb5ed1d4ae644217d69526e95e580 recovered. Prior P-Z89 disorder response and P-Z87 partition results not independently rerun. Personal-context retrieval recovered 30 Nov echo norm, 1 Dec exact echo/tail target and 3 Dec inverse-square radial-wave obstruction; no retrieved earlier stiffness-mediator continuum-band result. Full transcripts, board tail and auxiliary ledgers not exhaustively recovered. No changes to old gates, workflows, queues or schedules.

## Derivation
Keep P-Z90 Hamiltonian, replacing lattice difference D by spatial derivative (or D/h for lattice spacing h). Normalize receiver speed to one. Real zero-mean mediator z, complex receiver v, inertia M>0, stiffness c²>0, pinning kappa²>0, coupling g. Energy density is half of |v_t|²+(1+gz)²|v_x|²+M z_t²+c²z_x²+kappa² z²; integrate over periodic domain, project mediator force onto zero mean. Energy and U(1) charge conservation follow from P-Z90 integration by parts. Carrier v=B exp(i(kx+kt)), z=0, k>0, is exact. Time units chosen so receiver speed is one; k,q inverse lengths, frequencies expressed in inverse length units. epsilon=gB dimensionless when v,z are displacements with g reciprocal displacement. c is relative stiffness speed before mediator inertia division, kappa has inverse length units. All parameters are model inputs, not fitted.

For q>0 choose Fourier amplitudes a=delta v_(k+q) exp(-ikt), b=conj(delta v_(k-q)) exp(ikt), Z=delta z_q. The continuum equations yield determinant
D A B - 2 epsilon² k²[(k+q)² B+(k-q)² A]=0,
A=(lambda+ik)²+(k+q)², B=(lambda-ik)²+(k-q)²,
D=M lambda²+c²q²+kappa²+epsilon²k².
Here B in determinant denotes the polynomial, not carrier amplitude. Derive from the 3x3 coefficient matrix, receiver-to-mediator coefficients 2epsilon k(k±q), mediator-to-receiver coefficients epsilon k(k±q), with sign conventions as in replay. In lattice form signed w(x)=2 sin(hx/2)/h replaces each spatial frequency; Fourier phases removable by diagonal rephasing. Carrier temporal frequency w(k), for small h. No prescribed arithmetic frequency.

Set u=lambda-iq. Both A and B have factor u; hence an exact dark eigenvalue lambda=iq at every q, for this continuum model. Remaining quintic:
u[(u+2iq)²+4k²]D - 2epsilon²k²[2(k²+q²)u-4iq(k²-q²)]=0.
At qco=kappa/sqrt(M-c²) (M>c²) and qco != k, positive mediator frequency crosses the co-propagating branch. Substitution gives leading splitting u²=-epsilon² k²/M, not exponential growth to first order. Exact dark root persists. Away from degeneracies, this is an avoided crossing at small epsilon; the calculation does not imply global stability. In particular numerical tests below qco<k.

Counter-propagating resonance: the other acoustic root lambda=i(2k-q) can collide with positive mediator frequency omega_m=sqrt((c²q²+kappa²)/M). For k<q<2k, derivative of B at its root is 2i(k-q) and D'=2iM(2k-q), opposite signs. A nonzero. There is exactly one such collision q*=root of M(2k-q)²=c²q²+kappa² in (k,2k) iff M>c²+(kappa/k)²: difference strictly decreasing in this interval, positive at k and negative at 2k. With parameters fixed strictly away from endpoints, epsilon->0, q=q*+O(epsilon):
lambda=i(omega_b+omega_m)/2 ± sqrt(epsilon² C²-(omega_b-omega_m)²/4)+O(epsilon²),
omega_b=2k-q, C=k sqrt((q*-k)/(2M(2k-q*))).
Proof: expand B and D linearly in lambda about their simple uncoupled roots, divide determinant by nonzero A, retain O(epsilon²) terms; Taylor remainder O(epsilon³) for detuning and shifts O(epsilon). Rescale lambda and q by epsilon and apply simple-root implicit-function theorem away from the two leading band edges. Thus O(epsilon²) root error away from edges only; edge shifts not determined here. Other roots separated from this resonance except the co-propagating double root at iq, which splits at order epsilon² away from mediator crossing and retains exact dark branch. No global stability assertion outside the local resonant band. Exact model-independent number 1/2 in normalized detuning condition is generic two-mode resonance, NOT the zeta critical line.

Slope S=1+c²q*/[M(2k-q*)]. Leading local growth divided by epsilon C is sqrt(1-x²) for |x|<1, x=(q-q*)S/(2epsilon C); outside, the resonant pair has no leading real part. Physical discriminator: independently calibrate c,M,kappa and carrier strain amplitude and scan wavevector offset and early-time exponential growth. Change mediator inertia while holding carrier wavevector and amplitude fixed: center moves, but scaled weak-coupling bands should collapse. Phase-sensitive counter-propagating channel grows; co-propagating crossing does not have the same instability. No fitted parameters in prediction, but model is investigator-selected. No prime statistics, universal absolute scale, or independent physical RH identification.

## Executed receipt
Local container, OPENBLAS_NUM_THREADS=1 python /tmp/pz91.py, exit 0. 826 eigenvalue block evaluations (12 center +15 band +3 co +24 lattice and continuum reference +772 low-inertia/uncoupled including repeated assertion evaluations), and 363 matrix exponential propagations. All assertions passed. (Unique parameter combinations fewer.) k=1,c=.5,kappa=.2. M=.5,1,4 yields q*=1.143428629,1.313481125,1.590092032 respectively. C=.409200490,.477820149,.424201013; slope=1.667445041,1.478312094,1.242446500. At epsilon=.0025 center rate ratios .999564469,.999968241,.999998802; largest difference from normalized semicircle on the five test offsets .036695 (first mass x=-.75). Co-propagating crossing max real part 2.50e-16, below-threshold M=.1 max 1.48e-14 over 193 offsets in [1.02,1.98], uncoupled max 3.71e-15. Halving lattice spacing .025->.0125 decreased growth-rate error by factors ~4 in all three cases (last errors 8.96e-8,4.20e-8,1.22e-8), fixed epsilon=.02. Broadband seed controls flat,q^-2,random (normalized, random phases; mediator-only) yield peak offsets in normalized x .05,.05,.15 at eight inverse growth times for M=1, epsilon=.01. Linear block norms measured, not energy fractions. No nonlinear integrations this cycle; no laboratory or interval-certified result. Continuum q is a continuous/Bloch parameter or realized by commensurate modes in sufficiently long periodic rings; no Nyquist sector claimed, since tested local fixed finite q and h->0. Global nonlinear saturation, generic broadband response beyond band and threshold edge asymptotics outstanding. No fundamental discovery.

## Executed replay
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import expm
k=1.;c=.5;kap=.2
def block(q,e,M,h=0):
    w=lambda x: 2*np.sin(h*x/2)/h if h else x
    K,P,R,Q=w(k),w(k+q),w(k-q),w(q)
    L=np.zeros((6,6),complex);L[:3,3:]=np.eye(3)
    L[3,0]=K*K-P*P;L[4,1]=K*K-R*R;L[3,3]=-2j*K;L[4,4]=2j*K
    L[3,2]=-2*e*K*P;L[4,2]=-2*e*K*R
    L[5,0]=-e*K*P/M;L[5,1]=-e*K*R/M;L[5,2]=-(c*c*Q*Q+kap*kap+e*e*K*K)/M
    return L
rate=lambda *args:max(np.linalg.eigvals(block(*args)).real)
for M in [.5,1,4]:
    q0=brentq(lambda q:M*(2*k-q)**2-c*c*q*q-kap*kap,k,2*k)
    omega=2*k-q0;C=k*np.sqrt((q0-k)/(2*M*omega));slope=1+c*c*q0/(M*omega)
    print('M,q*,C,slope',M,q0,C,slope)
    for e in [.02,.01,.005,.0025]:
        rr=rate(q0,e,M);print('center',e,rr,rr/(e*C));assert abs(rr/(e*C)-1)<.04
    e=.0025
    for x in [-1.5,-.75,0,.75,1.5]:
        q=q0+x*2*e*C/slope;rr=rate(q,e,M)/(e*C);pred=np.sqrt(max(0,1-x*x));print('band',x,rr,pred);assert abs(rr-pred)<.06
    qco=kap/np.sqrt(M-c*c)
    if abs(qco-k)>.05:
        rr=rate(qco,.0025,M);print('coprop',qco,rr);assert rr<1e-7
    errs=[]
    for h in [.1,.05,.025,.0125]:
        err=abs(rate(q0,.02,M,h)-rate(q0,.02,M));errs.append(err)
    print('lattice errors',errs);assert errs[-1]<errs[-2]/3
q=np.linspace(1.02,1.98,193);print('low inertia max',max(rate(x,.0025,.1) for x in q));assert max(rate(x,.0025,.1) for x in q)<1e-8
print('uncoupled max',max(rate(x,0,1) for x in q));assert max(rate(x,0,1) for x in q)<1e-8
M=1.;e=.01;q0=brentq(lambda q:M*(2-q)**2-c*c*q*q-kap*kap,1,2);C=np.sqrt((q0-1)/(2*M*(2-q0)));slope=1+c*c*q0/(M*(2-q0));qs=q0+np.linspace(-3,3,121)*2*e*C/slope
rng=np.random.default_rng(91205);t=8/(e*C)
for typ in ['flat','power','random']:
    aa={'flat':np.ones(len(qs)),'power':qs**-2,'random':rng.uniform(.2,1,len(qs))}[typ];aa/=np.linalg.norm(aa);ph=rng.uniform(0,2*np.pi,len(qs));gains=[]
    for q,a,p in zip(qs,aa,ph):
        x=np.array([0,0,a*np.exp(1j*p),0,0,0]);y=expm(block(q,e,M)*t)@x;gains.append(np.linalg.norm(y))
    qpeak=qs[np.argmax(gains)];print('seed',typ,'peak',qpeak,'band offset',abs(qpeak-q0)*slope/(2*e*C));assert abs(qpeak-q0)*slope/(2*e*C)<.8
print('ALL ASSERTIONS PASSED')
~~~

RESUME HERE: test the degenerate threshold q*=k, where the coupling to the zero-wavenumber daughter vanishes and the isolated-pair asymptotic is nonuniform; derive scaling and verify with full nonlinear dynamics. A new universal law needs independent observable or mechanism beyond this generic two-mode resonance.
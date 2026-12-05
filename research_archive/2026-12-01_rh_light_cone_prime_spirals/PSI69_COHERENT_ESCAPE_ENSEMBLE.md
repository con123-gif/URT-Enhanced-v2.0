# PSI69 — a half-power escape tail from coherent two-path cancellation, not an intrinsic decay eigenvalue

2026-12-05. Spiral Interactions lane / manager handoff. Read root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, registry 6b2eba5c, unrelated Cathedral CI summary f23c56dd (run 47462161291), BOARD 3a0f0f14 (M79 tail), SPIRAL_INTERACTIONS 63cdcb79, exact PSI68 commit 8c17a456de83dc390c825e8a77449a658d52b9e4. No dedicated AGENTS (404). PSI68 proved preparation-dependent multichannel return obstruction; PSI65 reported preparation-dependent saddle escape, PSI59 reported correlated populations without dark-channel excitation. Board M14–M15 already has graph dark modes, M79 preparation memory. This supplement addresses a distinct *coherent leakage ensemble versus independently refreshed phase* comparison, not another tuned homoclinic or graph eigenvalue count. Exhaustive auxiliary files/full historical receipts not retrieved; no literature priority claim. No old research, queue, registry, protected workflow, physical gate, or schedule changed.

## Native physical model and signed escape

Consider a passive reciprocal two-path wave feedback device with equal round-trip duration tau, one accessible outgoing port, and two internal bright/dark channels (orthogonal sum/difference of path amplitudes). A localized lossless three-port coupler in the (bright,dark,external) basis is the real symmetric orthogonal matrix
    S=[[r,0,s],[0,1,0],[s,0,-r]], s=sqrt(1-r^2), 0<r<1.
No incident field after the initial preparation. The two arms accumulate opposite carrier phase shifts ±theta (common phase removed). This is the unitary mixing D=[[cos theta,i sin theta],[i sin theta,cos theta]] in bright/dark basis. The one-circuit internal map is A(theta)=D diag(r,1). The two ports are linked by the reciprocal coupler and path interference, not independently absorbing channels. Energy normalization is the squared norm of a same-carrier wave packet in an ideal lossless time-bin model; outgoing bins never return. The coupler, time delay and static differential phase are independently calibratable, no primes or zeta data. A physical implementation needs negligible differential envelope delay and dispersion, equal impedance/power calibration and matched external line. The step is a physical round-trip count, t=n tau in the equal-delay idealization. For arbitrary broadband waves the equal-delay approximation must be verified, not assumed from a carrier phase measurement.

For internal v_j=(B_j,D_j), initial v_0=(0,1), emitted flux at circuit j is (1-r²)|B_j|²; exactly
    ||v_(j+1)||² + (1-r²)|B_j|² = ||v_j||².
The sum of survival and all emitted energy is 1. In physical arm basis the bright power contains the signed cross term Re(a1 conjugate(a2)); cancellation is lost if phases separate. At theta=0 the dark channel is strictly protected. For any 0<|theta|<pi, spectral radius of A is strictly less than 1: contraction implies a modulus-one eigenvector would have B=0 by the flux identity, then the nonzero sin theta mixes it into B, contradiction. Thus every nonzero fixed detuning in the chosen interval decays exponentially (possible polynomial factors at a repeated eigenvalue do not change this conclusion).

The exact eigenvalue equation is lambda²-(1+r) cos(theta) lambda+r=0. The isolated eigenvalue issuing from 1 has Taylor expansion
    lambda_+(theta)=1-[(1+r)/(2(1-r))] theta²+O(theta^4).
The other issues from r. Its normalized spectral projection onto v0 tends to v0 for the first root, to zero for the second. Set kappa=(1+r)/(1-r). In the scaling theta=z/sqrt(n), survival ||A(theta)^n v0||² tends to exp(-kappa z²). This is a near-dark leakage law, not a fundamental energy threshold.

## Exact ensemble exponent and phase-memory discriminator

For a static phase detuning per realization, take density f(theta) on 0<=theta<=b<pi, f(theta)~c theta^alpha at zero, alpha>-1, c>0. It is an externally specified ensemble of independently measured static devices/settings, not a dynamical attractor; sign-symmetric version gives identical survival because survival is even. Assume f integrable and locally bounded above by a constant times theta^alpha. Then
    E_static(n)=integral f(theta)||A(theta)^n v0||² dtheta
       ~ [c Gamma((alpha+1)/2)/(2 kappa^((alpha+1)/2))] n^(-(alpha+1)/2).
Proof: choose small delta with two separated roots and bounded projections. On [0,delta] the first root is positive and bounded by exp(-c0 theta²), second root uniformly bounded below 1 in modulus; hence survival <=C exp(-2c0 n theta²)+C q^(2n). Substitute theta=z/sqrt(n) in first-root power, use dominated convergence with z^alpha exp(-2c0 z²), and bound second-root and cross terms by an exponentially small contribution (or Cauchy-Schwarz). On [delta,b], uniform spectral radius <1 by compactness and the strict contraction argument. Uniform exponential power bound follows from the resolvent integral on a circle with radius between the maximum spectral radius and one, valid even for repeated roots. Gaussian integral yields coefficient. The half exponent in surviving **energy**, alpha=0, therefore does not require even one individual exponential mode with that decay law. No atom at theta=0 assumed. An atom contributes a nonzero residual plateau. A density supported away from zero has exponential decay. Energy amplitude norm and energy itself have different exponents: sqrt(mean energy) is n^-1/4 for alpha=0, not n^-1/2. No assertion about mean norm.

Independent control: instead of static detuning, independently sample a sign-symmetric phase every circuit from exactly the same one-step marginal. This is a nonautonomous phase-scrambling control, not a proposed autonomous material law. It preserves wave norm at each ideal mixing; real modulation may exchange energy and must be separately monitored. Write C=E cos²(theta), U=1-C. Because E sin(theta)cos(theta)=0, the exact expected component intensities follow
    (E|B_(j+1)|²,E|D_(j+1)|²)^T =
        [[r² C,U],[r² U,C]] (E|B_j|²,E|D_j|²)^T.
The cancellation of interference on averaging follows directly from the sign symmetry and independence from v_j. For 0<C<1, the matrix is strictly positive, its first column sums to r²<1, second to 1; both columns of its square sum strictly below 1. Therefore refreshed-phase survival is exponential. Same one-circuit marginal distribution does NOT determine the escape exponent; phase memory is independently discriminating. This comparison uses no irreversible absorption except physical outgoing port. For uniform theta on [-b,b], C=1/2+sin(2b)/(4b).

For static f=(alpha+1)theta^alpha/b^(alpha+1) all constants are independently specified, not fitted. Golden-ratio width b=1/phi is just one detuning interval control; its exponent is no different from generic power width 2^(-.8) or random width. The logarithmic decay slope arises from the order-two leakage zero and preparation density, not an arithmetic hierarchy. No evidence of emergent prime frequencies, RH critical-line behavior, or universal physical clock. This scoped result does not exclude other physics.

## Executed certificate and independent observables

Local Python/NumPy/SciPy; OPENBLAS_NUM_THREADS=1. Six r,b sets (golden and generic-power widths, fixed high-retention control, three random). Four alpha values -.5,0,1,2; four n=256,1024,4096,16384, two Gauss-Jacobi resolutions 256/512: 192 ensemble quadratures using binary powers of exact complex two-channel map. Expected exponents .25,.5,1,1.5; maximum relative last-point coefficient discrepancy 0.0001673653905178707, max resolution discrepancy 2.854707581434468e-10. For r=.3,b=1/phi, alpha=0 slope .5000745893150326, coefficient ratio 1.0000344605359035. For r=.6,b=2^(-.8), slope .5001301074631835. For r=.8,b=.4 slope .5002554087084953. None fitted. Direct sequential circuit propagation on 600 random static detunings (256 circuits) checks binary power survival and signed flux. Additional refreshed phase control 100000 trajectories over 80 circuits with r=.6,b=.4, uniform symmetric detuning, dark preparation. At n=10,20,40,80 dynamic sampled survival .6472661099230899,.3872855949332681,.1386075822690802,.017794524907720884; exact expectation .6473717823019006,.38730429100406905,.13862677928896394,.017759747336514597. Static same-marginal survival .406233600567969,.26225808761416103,.1798026647701571,.12543321056302853. At 80 circuits the refreshed control mean is ~0.142 of static, with standard error 4.786605130495689e-5. Dynamic Perron root .949925926770049. All four sampled checks within one standard error (assertion threshold five); no universal finite-sample confidence assertion. Maximum flux ledger residual 2.531308496145357e-14, direct-vs-binary discrepancy 1.5432100042289676e-14. All programmed assertions passed. Numerical quadrature refinement is not interval certification.

Physical test: measure coupler amplitudes and differential phase independently, prepare dark superposition of equal energy, record per-pass outgoing port power and integrated retained energy, scan static detunings with prescribed densities and compare with phase-scrambling control matched in marginal and incident energy. Test quadratic per-pass leakage and long-time exponent with no fitted rate or normalization. Also prepare detunings away from zero; measure exponential decay. Differential envelope delay, finite reflections, arm loss, phase drift, nonideal coupler, frequency changes from modulation and finite observation are nuisance variables. In a real apparatus the exact asymptotic requires ideal passive storage; background loss ultimately cuts off power tails. No lab execution, no independent audit or CI replay. Distinguishes coherent near-dark ensemble from intrinsic spectrum; not a claim of general novelty or decisive falsification of RH-as-physics.

## Reproduction (executed)

~~~python
import numpy as np
from scipy.special import roots_jacobi, gamma
from math import sqrt

def matrix(theta,r):
    c,s=np.cos(theta),np.sin(theta)
    A=np.empty(np.shape(theta)+(2,2),complex)
    A[...,0,0]=r*c; A[...,0,1]=1j*s
    A[...,1,0]=1j*r*s; A[...,1,1]=c
    return A

def surv(theta,r,n):
    A=matrix(theta,r); v=np.zeros(np.shape(theta)+(2,1),complex);v[...,1,0]=1
    while n:
        if n%2: v=A@v
        A=A@A;n//=2
    return np.sum(abs(v)**2,axis=(-2,-1))

def ensemble(r,b,a,n,nodes):
    x,w=roots_jacobi(nodes,0,a);theta=b*(x+1)/2
    return w@surv(theta,r,n)/w.sum()

rng=np.random.default_rng(691205);phi=(1+sqrt(5))/2
cases=[(.3,1/phi),(.6,2**(-.8)),(.8,.4),*(tuple(x) for x in np.column_stack([rng.uniform(.2,.8,3),rng.uniform(.3,.7,3)]))]
rows=[]
for r,b in cases:
    k=(1+r)/(1-r)
    for a in [-.5,0,1,2]:
        p=(a+1)/2; C=(a+1)*gamma(p)/(2*b**(a+1)*k**p)
        vals=[]
        for n in [256,1024,4096,16384]:
            q=ensemble(r,b,a,n,256);q2=ensemble(r,b,a,n,512)
            ref=abs(q/q2-1);assert ref<1e-6
            vals.append(q2);rows.append((r,b,a,n,q2,ref,abs(q2*n**p/C-1)))
        slope=-np.log(vals[-1]/vals[-2])/np.log(4)
        print('static',r,b,a,'slope',slope,'ratio',vals[-1]*16384**p/C)
        assert abs(slope-p)<.003 and abs(vals[-1]*16384**p/C-1)<.003
max_flux=max_pow=0.
for r,b in cases:
    theta=rng.uniform(-b,b,100);A=matrix(theta,r);v=np.zeros((100,2,1),complex);v[:,1,0]=1;esc=np.zeros(100)
    for n in range(1,257):
        esc+=(1-r*r)*abs(v[:,0,0])**2;v=A@v
        S=np.sum(abs(v)**2,axis=(1,2));max_flux=max(max_flux,np.max(abs(S+esc-1)))
        if n in [1,16,64,256]:max_pow=max(max_pow,np.max(abs(S-surv(theta,r,n))))
assert max_flux<1e-11 and max_pow<1e-11
r=.6;b=.4;c2=.5+np.sin(2*b)/(4*b);s2=1-c2
M=np.array([[r*r*c2,s2],[r*r*s2,c2]])
N=100000;v=np.zeros((N,2,1),complex);v[:,1,0]=1;esc=np.zeros(N);pred=np.array([0.,1.]);results=[]
for n in range(1,81):
    esc+=(1-r*r)*abs(v[:,0,0])**2;v=matrix(rng.uniform(-b,b,N),r)@v;pred=M@pred
    S=np.sum(abs(v)**2,axis=(1,2))
    max_flux=max(max_flux,np.max(abs(S+esc-1)))
    if n in [10,20,40,80]:
        se=S.std(ddof=1)/sqrt(N);z=abs(S.mean()-pred.sum())/se
        assert z<5
        results.append((n,S.mean(),pred.sum(),se,z,ensemble(r,b,0,n,512)))
print('dynamic',results,'spectral radius',max(abs(np.linalg.eigvals(M))))
print('summary',len(rows)*2,'quadratures; max refinement',max(x[-2] for x in rows),'max final asymptotic error',max(x[-1] for x in rows if x[3]==16384),'max flux',max_flux,'max power difference',max_pow)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal network theorem; P1 OPEN. Manager: audit uniform spectral power bound, energy versus norm exponent, and distinction between static phase parameter and autonomous frequency selection. RESUME HERE: retire this as evidence for universal half-energy law; seek actual autonomous branch interactions generating correlated **frequency-dependent** escape with independent reciprocal dynamics, rather than varying a static coupler, and check board/other lanes first. No substantial fundamental discovery or decisive broad falsification; no user notification warranted.

# PSI76 — 2026-12-05 — finite-pulse delay defect and noncommuting observation limits

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the ideal reciprocal two-arm model and commensurate delays only. P1/G1 OPEN. Manager handoff, separate owned supplement. Preflight: read AGENTS.md, state/log/protocol/continuity excerpts (91e1c96f,4fccb595,ca67d897,61459cfd); latest BOARD.md c09c9d52 (M88), SPIRAL_INTERACTIONS.md 63cdcb79, and recovered PSI75 commit 7a6c7b6a91f60a00484a52eb26685d9dc8d7b1d2 with exact patch. PSI75 gave impulse root-union mean. The current task extends it to a fixed physical pulse and finite observation, not another resonance-count sweep. Earlier complete historical transcripts and other archive supplements not exhaustively retrieved. User redirection takes precedence over Cathedral queue; no native gate/CI or literature-priority claim.

## Exact pulse-weighted delay law

Use PSI75 two identical Kirchhoff junctions with exterior weight a=v0²>0, internal weights v1²,v2²>0, sum 1. Flux-normalized S=2vv^T-I. Physical delays tau_i=m_i h, h>0 seconds, m_i positive integers; lossless nondispersive lines. Let f be a real unit-L² causal smooth pulse supported in [0,w], w<min tau_i. F(omega)=integral f(t)exp(-i omega t)dt; R(u)=integral f(t)f(t+u)dt, R(0)=1. In sector s=±1, z=exp(-i omega h), L_s=sum v_i² s z^m_i/(1+s z^m_i), H_s=(2a-1+2L_s)/(1-2L_s). Let C_s be the distinct common roots of z^m1=z^m2=-s (the canceled dark roots), d_s=|C_s|. As PSI75 proves, H_s is rational inner, degree n=m1+m2-d_s; it is analytic on a neighborhood of the closed disk. Output sector energy is 1; joint physical exterior energy density equals the average of the two sector densities. Define M as the joint mean arrival time minus input centroid, not the mean conditional on one exit.

Claim:
M = tau1+tau2 - (1/2) sum_{s=±1} sum_{omega real: exp(-i omega h) in C_s} |F(omega)|².   (76.1)

Proof: original denominator P=(1+s z^m1)(1+s z^m2)(1-2L_s) is polynomial with P(0)=1 and P=1+O(z^min(m_i)). Divide by C(z)=prod_{q in C_s}(1-z/q), giving reduced denominator B=P/C. The common roots cancel once because the sum of positive residues is nonzero; no further cancellations by PSI75. B has no zeros on closed disk. Inner numerator is the reflected denominator times a constant and z^n (reflection interpreted as z^n conjugate B(1/conjugate z)). Hence physical group delay -d arg H_s/d omega = nh + 2 d arg B/d omega. The low Taylor coefficients of analytic log B are [z^j]log B=(sum_{q in C_s}q^(-j))/j for 1<=j<min(m_i), since log P vanishes to that order. Parseval with the derivative of F H_s gives the sector mean delay (input centroid subtracted) as integral |F|²(-d arg H_s/d omega)/(2pi). The Fourier coefficients of |F|² integrated against exp(-i omega jh) are R(jh) (real even), exactly zero for jh>=w. Therefore M_s=(m1+m2)h-h sum_{q in C_s} sum_{j in Z}q^(-j)R(jh). Poisson periodization gives h sum_j q^(-j)R(jh)=sum_{omega: exp(-i omega h)=q}|F(omega)|² (root sets conjugation invariant; signs immaterial for real f). For the smooth pulses used here the series converges absolutely. Averaging sectors gives (76.1). This is the physical time moment for the actual pulse, not a uniform-frequency average. Units: F has units sqrt(seconds), so |F|² is time. No model frequency fitted to arithmetic.

At exactly equal delays tau1=tau2=tau, the union across sectors is omega=j pi/tau. Fourier-series Parseval on interval length 2tau gives sum_j |F(j pi/tau)|²=2tau for a unit-energy pulse supported in that interval. Thus M=tau. For symmetric detuning tau1,2=tau(1∓1/N) with even N, take h=tau/N, coprime odd m_i=N∓1. Each sector has one common root (±1), union omega=j pi/h. Hence M=2tau-(1/2)sum_j|F(j pi/h)|². As h→0, M→2tau-|F(0)|²/2 for the smooth fixed pulse; for a sin² pulse f=sqrt(8/(3w)) sin²(pi t/w), 0<t<w, |F(0)|²=2w/3 and tail is O(h^6) (two zero endpoint derivatives in the sense f and f' vanish; explicit Fourier formula below decays as |omega|^-3). Jump = tau-w/3, strictly positive for w<tau. For arbitrary commensurate pair, d=gcd(m1,m2), the s=-1 common frequency comb is 2pi k/(dh), and s=+1 additionally has (2k+1)pi/(dh) iff both reduced integers are odd. No dependence on admittance. Independently dephased intensity transport has centroid-subtracted mean tau1+tau2 (PSI75), including the fixed finite pulse by convolution of intensities. These claims are for rational delay ratios; no assertion of infinite-time continuity at every irrational.

## Finite observation gives the opposite limit

For causal pulse f∈H²(R), output restricted to t∈[0,T] is a finite series of products of translations: sector output r f + sum_{j=1}^J b^T sD(A sD)^{j-1}b f, with D=diag(shift_tau1,shift_tau2), A=-I+2uu^T, b=2v0u and J=floor(T/(tau-|delta|)), where tau1,2=tau∓delta. Fix a detuning neighborhood |delta|≤delta0<tau and use the corresponding common J. All omitted paths are causal and start later than T. Translation operators are isometric on L² and their derivatives on H² have norm bounded by ||f'|| and ||f''||; ||A||≤1. Product differentiation gives j²||b||²||f''|| for the second derivative of the jth term. When internal admittances equal, exchanging arms sends delta→-delta and leaves output unchanged. Taylor's integral remainder therefore bounds the finite-window L² difference by delta² ||b||²||f''|| sum_{j=1}^J j²/2. For the joint truncated centered first moment, multiply the L² amplitude difference by the sum of L² output norms (≤2 by energy conservation) and max_{[0,T]}|t-centroid|, averaging sectors. Thus fixed-window moment difference is O(delta²), while the infinite-window mean has a nonzero jump along the coprime refinement sequence. This is a noncommuting limits result for actual excited energy and fixed pulse width, not merely resonance populations. For unequal arm admittances the evenness argument is not available (first-order continuity still follows). It does not establish a universal asymptotic convergence time or a fundamental RH law.

## Executed tests and limitations

Local Python NumPy/SciPy/Numba. Frequency-domain direct quadrature on consecutive pole intervals: Im L_s decreases from +infinity to -infinity, phase q=2 arctan(2 Im L_s/a); integrate in q with Gauss-Legendre nodes and invert by brentq. Cutoff at last arm pole below 100pi; no omitted-tail extrapolation in reported quadrature. 36 weighted moment evaluations: 3 pulse widths each with five detunings plus one 96-node refinement, and three admittance sets each with six geometries (equal, 1/64, 1/1024, golden ratio, 2^0.7, seeded random). Initial frequency sweep executed successfully. For tau=1, w=.25,.5,.8, equal-arm means .9999999529,.9999999986,.9999999999; N=1024 96-node means 1.916666572387,1.833333330520,1.733333332937 vs limit 1.916666666667,1.833333333333,1.733333333333. At w=.5 golden, generic power and random controls gave approximately 1.83333333 across all admittances; these are finite frequency observations, not proof for irrational delays. A separate extended rational-certificate rerun timed out; no completed output claimed for that extension. Numerical quadrature not interval-certified. 

Time-domain: directly drive both junctions with a sampled normalized sin² pulse, w=.5; h=1/1024, observation 128, six detunings 0,1/16,...,1/256, 12 coherent/dephased simulations. Energy including injected/escaped/stored accounted independently of frequency quadrature, maximum discrepancy 4.27436e-15. Truncated joint centroid-subtracted means at observation 8,32,128: equal coherent (.9999984900,1,1), delta=1/16 (1.1611470,1.4816819,1.7412660), delta=1/256 (.9998089670,1.0000206498,1.0029723751). At final horizon stored energy at 1/256 still .0003496951. All dephased means at 128 equal 2 within 1e-14. Initial local quadratic coefficient convergence test failed at 1/128 versus 1/256 (not yet asymptotic). Repeated the finite-window test with h=1/4096 and smaller detunings, five coherent runs, T=8; scaled coefficients at 1/256,1/512,1/1024,1/2048: -12.42057928,-13.06457634,-13.22883043,-13.27025090; last two within 1%, assertion passed, max energy discrepancy 6.55032e-15. Thus 17 time runs in final completed set; initial failed test retained here, not a claim all initial assertions passed. Fixed physical pulse sampled on meshes, not laboratory execution. Frequency quadrature uses independent continuous pulse expression.

Reproduction of completed tests (Python):
~~~python
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from numba import njit
from math import pi
def spectrum(om,w):
    x=om*w/(2*pi)
    return (np.sqrt(8/(3*w))*w*(.5*np.sinc(x)+.25*(np.sinc(x-1)+np.sinc(x+1))))**2
def weighted_moment(delays,w,weights,n=48,cut=100*pi):
    d=np.array(delays);v2=np.array(weights)/sum(weights);a=v2[0];z,wt=leggauss(n);total=0.;counts=0
    for s in [-1,1]:
        poles=sorted([float((2*j+(s==1))*pi/t) for t in d for j in range(int(cut*t/(2*pi))+2) if (2*j+(s==1))*pi/t<=cut])
        p=[0.]
        for x in poles:
            if x-p[-1]>1e-9:p.append(x)
        def y(om):
            x=om*d/2
            return np.dot(v2[1:]/2,1/np.tan(x) if s==-1 else -np.tan(x))
        for i,(lo,hi) in enumerate(zip(p[:-1],p[1:])):
            qlo=-pi;qhi=0. if i==0 and s==1 else pi
            qs=(qhi+qlo)/2+(qhi-qlo)/2*z;targets=a/2*np.tan(qs/2)
            roots=[brentq(lambda om:y(om)-v,lo+(hi-lo)*1e-10,hi-(hi-lo)*1e-10,xtol=1e-13) for v in targets]
            total+=np.dot(wt,spectrum(np.array(roots),w))*(qhi-qlo)/2;counts+=1
    return total/(2*pi),counts
@njit
def pulse_sim(m,S,f,N,coh):
    k=len(m);buf=np.zeros((2,k,max(m)));esc=np.zeros((2,N));stored=np.zeros(N);E=0.
    for t in range(N):
        for side in range(2):
            x=np.zeros(k+1)
            if side==0 and t<len(f):x[0]=f[t] if coh else f[t]**2
            for i in range(k):
                if t>=m[i]:x[i+1]=buf[1-side,i,t%m[i]]
            if side==0:x0=x
            else:x1=x
        for side in range(2):
            x=x0 if side==0 else x1;y=S@x
            esc[side,t]=y[0]**2 if coh else y[0]
            for i in range(k):
                E+=y[i+1]**2-x[i+1]**2 if coh else y[i+1]-x[i+1]
                buf[side,i,t%m[i]]=y[i+1]
        stored[t]=E
    return esc,stored
rng=np.random.default_rng(761205);phi=(1+np.sqrt(5))/2
for w in [.25,.5,.8]:
    for m in [0,16,64,256,1024]:
        delta=0 if m==0 else 1/m
        print(w,m,weighted_moment([1-delta,1+delta],w,[1,1,1],48))
    print('refine',weighted_moment([1-1/1024,1+1/1024],w,[1,1,1],96))
for weights in [[1,1,1],[2,.7,1.3],list(rng.uniform(.5,2,3))]:
    for delta in [0,1/64,1/1024,(phi-1)/(phi+1),(2**.7-1)/(2**.7+1),rng.uniform(.1,.35)]:
        print('control',weights,delta,weighted_moment([1-delta,1+delta],.5,weights))
for h,T,ds,cohs in [(1/1024,128,[0,1/16,1/32,1/64,1/128,1/256],[True,False]),(1/4096,8,[0,1/256,1/512,1/1024,1/2048],[True])]:
    N=int(T/h);t=(np.arange(N)+.5)*h;L=int(.5/h)
    f=np.sin(pi*(np.arange(L)+.5)/L)**2;f/=np.linalg.norm(f)
    S=np.ones((3,3))*2/3-np.eye(3);inp=np.zeros(N);inp[:len(f)]=f*f
    coeff=[]
    for delta in ds:
        m=np.rint(np.array([1-delta,1+delta])/h).astype(np.int64)
        for c in cohs:
            P,R=pulse_sim(m,S if c else S*S,f,N,c)
            bal=max(abs(np.cumsum(P.sum(axis=0)-inp)+R));assert bal<1e-9
            windows=[8,32,128] if T==128 else [8]
            vals=[np.dot(t[:int(W/h)]-.25,P[:,:int(W/h)].sum(axis=0)) for W in windows]
            print('time',delta,c,vals,R[-1],bal)
            if c:
                if delta==0:base=np.array(vals)
                else:coeff.append((np.array(vals)-base)/delta**2)
    print('coefficients',coeff)
    if T==8:assert abs(coeff[-1][0]/coeff[-2][0]-1)<.01
~~~

Lab discriminator: tune two equal-admittance path lengths symmetrically, keep input waveform and total path length fixed, collect both ports, include input centroid. Compare delay moments across fixed observation windows and a much longer window; change pulse width at fixed energy to change jump by w/3 for sin² shape, compare independent phase randomization. Finite material loss and detector noise may suppress the narrow late tail; no uniform infinite-time laboratory limit asserted. No autonomous arithmetic spectrum, golden preference or RH-specific physical law; no priority claim. No notification-level fundamental discovery.

RESUME HERE: independently audit (76.1), particularly Fourier sign and reflection degree; investigate scaling limit of *weighted late-energy tail* at detuning² times time, including fixed pulse, material loss and unequal admittance, rather than further root-union or half-power counting. Preserve old files/gates/workflows/schedules.
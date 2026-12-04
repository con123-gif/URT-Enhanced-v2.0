# SC72 — Logarithmic near-resonance abundance is not logarithmic transport

2026-12-04. Spiral Computation lane. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities; P1/G1 OPEN. Continuity: read root AGENTS, CONTINUITY_PROTOCOL blob 61459cfd, RESEARCH_PROTOCOL first 80 lines, RESEARCH_STATE first 50 lines, BOARD blob 6f69335a (M69 tail), SPIRAL_COMPUTATION b5cf0ec0, previous SC71 commit 2a8d7a22c424591b42f6a6775cd5efd4e15c590f and its exact note. SC71 establishes fixed-N parity selection in nearest-neighbour DNLS; this cycle resolves its small-mismatch scale for odd N and distinguishes unsigned resonance density from charge-changing channels. Complete historical transcripts and old gate-specific logs not recovered; user correction makes this a separate project. No prior files, board, gates, registry, workflows or schedules modified. Literature search found related known resonance Van Hove singularities (https://arxiv.org/abs/1507.08320); no priority claim or inference of new fundamental law.

## Exact mechanism

Use same autonomous nearest-neighbour DNLS as SC71: H=N^-1 sum_j(|psi_(j+1)-psi_j|²+g|psi_j|⁴/2), Q=N^-1 sum_j |psi_j|²; i psi_dot=-Delta psi+g|psi|²psi. H and Q conserved. Time t=J t_phys, frequency mismatch dimensionless in units of independently calibrated hopping J; g is nonlinear frequency divided by J at reference intensity. Fourier amplitudes a_k, omega_k=2(1-cos(2pi k/N)). No arithmetic input. Momentum i+j=k+l modulo N. Let S=i+j, A=i-k, B=k-j, l=i+j-k modulo N. The exact signed mismatch is

Delta=8 cos(pi S/N) sin(pi A/N) sin(pi B/N).

For odd N the integer linear map (i,j,k)->(S,A,B) mod N is bijective (determinant magnitude 2). Absolute mismatch is independent of representative. Trivial permutations correspond exactly to A=0 or B=0. Because |cos(pi S/N)|>=sin(pi/(2N)) and nonzero |sin(pi A/N)|>=sin(pi/N), the least nontrivial mismatch is EXACTLY

d_min(N)=8 sin(pi/(2N)) sin²(pi/N) ~ 4 pi³/N³.

All three minima can coexist by bijection. This is the kinematic frequency-resolution scale, NOT a sufficient uniform averaging bound, which also depends on amplitudes, number of channels and time. Odd finite N has no nontrivial exact resonance but this gap vanishes cubically, so taking weak nonlinearity first and large N first are not interchangeable as far as available channels are concerned.

## Continuum channel count versus physical observable

Uniformly sample ordered triples, normalize by N³, omit trivial permutations. At fixed epsilon>0 the Riemann limit along odd N is the probability that 8 XYZ<=epsilon where X,Y,Z are independent |sin U|, U uniform on [0,pi]. (Cos factor has same distribution.) Boundary has zero measure. Each has density c/sqrt(1-x²), c=2/pi. For L=-log X, exponentially tilted density e^L f_L(L)=c/sqrt(1-e^-2L)=c+r(L), where r is integrable, O(L^-1/2) near zero and exponentially decaying at infinity. Threefold convolution thus c³ L²/2+O(L) for large L: the two-constant term is bounded by L times ||r||_1, one-constant terms by ||r||_1², and r*r*r is bounded for L>=1 by exponential decay and local integrability (split on at least one argument >=L/3). Integrating the untilted tail from log(8/epsilon) to infinity yields

F(epsilon) ~ epsilon log²(8/epsilon)/(2 pi³).

This is an unsigned abundance of potential four-wave channels, not the energy flux. Consider the physical Fourier-resolved observable C=sum_k q_k|a_k|², q_k=cos(4pi k/N), equivalently the real normalized second-neighbour coherence N^-1 sum_j Re(conj(psi_j) psi_(j+2)). Its change per interacting quartet is proportional to Dq=q_i+q_j-q_k-q_l=-4 cos(2pi S/N) sin(2pi A/N) sin(2pi B/N). For a distinct quartet the first-order perturbation of C is a constant multiple of g Dq times imaginary part of the product of its four complex amplitudes times integral exp(i Delta t)dt; the sign and factor depend on which ordered representation is used. Squared phase-averaged single-channel susceptibility is consequently proportional to Dq² at small mismatch for equal amplitude products. It is not the total incoherent transport coefficient in a general interacting state.

Define W(epsilon)=lim odd N sum_(0<|Delta|<=epsilon) (Dq²/16)/N³. Let u,v uniform on [0,pi] represent A,B. Conditional on them the S integral has small-epsilon asymptotic c epsilon/(8 sin u sin v), including the factor cos²(2pi S/N) tending to 1 near S angle pi/2 in the half-angle variable. For all eps this integral divided by eps is bounded by constant/(sin u sin v), using arcsin x<=pi x/2, extended by saturation at x>=1. Multiplying by sin²(2u) sin²(2v) is integrable, so dominated convergence applies. Since E[sin²(2u)/sin u]=8/(3pi),

W(epsilon) ~ [16/(9 pi³)] epsilon = 0.057336... epsilon.

Thus the logarithm-squared abundance disappears exactly for this charge-sensitive squared channel weight. Near-trivial exchanges can have tiny mismatch but negligible ability to change the measured coherence. No random-phase assumption in count or weight derivation, although interpreting a weighted sum as measured power requires isolated channels or independent phases with correct combinatorics. Neither F nor W proves an actual kinetic scaling or RH. The continuum limit is taken at fixed epsilon before epsilon->0, NOT a simultaneous limit. A physical discrimination is to resolve quartet detuning and second-neighbour coherence susceptibility separately, measuring whether the excess unsigned channels survive observable weighting. No universal logarithmic temporal spectrum follows from a logarithmic count. Related singularity physics is established.

## Executed finite certificates

Local V8: direct ordered-triple checks N=15,25,63,127; min mismatch observed respectively .03614784182050812, .007890718538805963, .0004955448301697807, .00006053391849381029. Maximum factorization discrepancy 7.33e-15 across Delta and Dq, all min assertions at 1e-12 passed. Binary search exact grid enumeration up to N=2001 (floating thresholds; no exact algebraic comparison at boundaries). Results for epsilon=.1,.03,.01,.003,.001, each row F_N and W_N/epsilon:
N=201 F .0772332,.02564194,.00828018,.00217866,.000577297; W/e .05591350,.05232131,.01506557,.00239178,.00036813.
N=801 F .08491302,.03324109,.01253416,.00387724,.00125059; W/e .05665336,.05698611,.06090909,.01933941,.00374016.
N=2001 F .08641968,.03460770,.01411326,.00474234,.00163268; W/e .05664422,.05723250,.05659796,.05232151,.01503484.
The smallest windows remain resolution-limited; do not claim asymptotic coefficient verification from them. At N=2001, e=.01 weighted slope .056598 (analytic limit .057336), while unweighted normalized F/[e log²(8/e)] is .031585 vs leading limit .016126, demonstrating slow convergence; no fit.

Executed local Python/NumPy full nonlinear DNLS and independent first-order unperturbed-orbit integration: 30 simulations (18 base, 6 timestep refinements, 6 halved nonlinearities). T=100, g=1e-4 or 5e-5, dt=.1 or .05, N=63,127,255. Q=1; profiles 0,1,2 with modal actions proportional to (1+min(k,N-k))^-profile; random seeds 72/73 and quadratic phase chirps golden 2pi k²/phi² and non-golden 2pi k²/sqrt(2). Matched Q, not matched H across phase/profile preparations. Full Strang split conservative substeps; reference uses free linear orbit and integrates first-order dC/dt by trapezoid, so no nonlinear backreaction there. No long-time kinetic fit. Maximum sampled absolute H discrepancy 9.857886e-7, Q discrepancy 5.336842e-13; peak C shift refinement 3.975909e-8; full vs first-order maximum trajectory discrepancy 1.484540e-6. All programmed assertions passed. Peak absolute C change for g=1e-4, dt=.1, columns random72, random73, golden, non-golden, power1, power2:
63: .000159104,.000191500,.000160808,.000162890,.000115039,.000060697
127: .000185034,.000074889,.000100974,.000103134,.000077755,.000021692
255: .000100231,.000101098,.000079261,.000062925,.000037986,.000022189
No universal golden enhancement. Finite controls limited, not statistical inference. Halving g in six refined comparisons reduces peak approximately by half; the max first-order error in those six is 3.519936e-7. These tests support the finite-time observable and perturbative readout, NOT the thermodynamic scaling law as a dynamical measurement. No measured prime statistics or RH proof, no experiment on a physical device.

## Executable V8 certificate (direct checks and enumeration)
~~~javascript
for(let N of [15,25,63,127]){
 let w=Array.from({length:N},(_,k)=>2*(1-Math.cos(2*Math.PI*k/N))),q=w.map((_,k)=>Math.cos(4*Math.PI*k/N));
 let min=Infinity,err=0,errQ=0;
 for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++){
 let l=(i+j-k+N)%N,S=i+j,a=i-k,b=k-j,delta=w[i]+w[j]-w[k]-w[l],p=8*Math.cos(Math.PI*S/N)*Math.sin(Math.PI*a/N)*Math.sin(Math.PI*b/N);
 err=Math.max(err,Math.abs(delta-p));
 let dq=q[i]+q[j]-q[k]-q[l],pq=-4*Math.cos(2*Math.PI*S/N)*Math.sin(2*Math.PI*a/N)*Math.sin(2*Math.PI*b/N);
 errQ=Math.max(errQ,Math.abs(dq-pq));if(k!==i&&k!==j)min=Math.min(min,Math.abs(delta));
 }
 let formula=8*Math.sin(Math.PI/(2*N))*Math.sin(Math.PI/N)**2;
 if(err>1e-12||errQ>1e-12||Math.abs(min-formula)>1e-12)throw Error("factorization");
 console.log({N,min,formula,err,errQ});
}
function counts(N,e){
 const x=Array.from({length:N},(_,i)=>Math.abs(Math.cos(Math.PI*i/N))).sort((a,b)=>a-b);
 const s=Array.from({length:N},(_,i)=>Math.sin(Math.PI*i/N));let n=0,w=0,pref=[0];
 for(let v of x)pref.push(pref.at(-1)+(2*v*v-1)**2);
 for(let a=1;a<N;a++)for(let b=1;b<N;b++){
 let lim=e/(8*s[a]*s[b]),l=0,r=N;
 while(l<r){let m=(l+r)>>1;if(x[m]<=lim)l=m+1;else r=m}
 n+=l;w+=pref[l]*Math.sin(2*Math.PI*a/N)**2*Math.sin(2*Math.PI*b/N)**2;
 }
 return {N,e,f:n/N**3,w:w/N**3,normalized:n/N**3/(e*Math.log(8/e)**2),weightedSlope:w/N**3/e};
}
for(let N of [201,801,2001])for(let e of [.1,.03,.01,.003,.001])console.log(counts(N,e));
~~~

## Executed Python reproduction (OPENBLAS_NUM_THREADS=1 python sc72.py)

~~~python
import numpy as np
from math import pi

def run(N,g,dt,profile,phase,seed,T=100):
    k=np.arange(N); w=2*(1-np.cos(2*pi*k/N)); q=np.cos(4*pi*k/N)
    A=(1+np.minimum(k,N-k))**(-float(profile)); A/=A.sum()
    rng=np.random.default_rng(seed)
    theta=2*pi*k*k/((1+np.sqrt(5))/2)**2 if phase=='golden' else 2*pi*rng.random(N) if phase=='random' else 2*pi*k*k/np.sqrt(2)
    a0=np.sqrt(A)*np.exp(1j*theta); a=a0.copy(); Q0=np.dot(q,A)
    def energy(a):
        x=np.fft.ifft(a)*N
        return np.dot(w,abs(a)**2)+g/2*np.mean(abs(x)**4)
    def rhs(t):
        z=a0*np.exp(-1j*w*t); x=np.fft.ifft(z)*N
        c=np.fft.fft(abs(x)**2*x)/N
        return 2*g*np.dot(q,np.imag(z.conj()*c))
    E0=energy(a); de=dq=peak=err=pred=0.; old=rhs(0); half=np.exp(-1j*w*dt/2)
    for j in range(1,round(T/dt)+1):
        a*=half; x=np.fft.ifft(a)*N; x*=np.exp(-1j*g*abs(x)**2*dt); a=np.fft.fft(x)/N*half
        new=rhs(j*dt); pred+=dt*(old+new)/2; old=new
        change=np.dot(q,abs(a)**2)-Q0
        peak=max(peak,abs(change)); err=max(err,abs(change-pred))
        dq=max(dq,abs(np.sum(abs(a)**2)-1)); de=max(de,abs(energy(a)-E0))
    assert dq<1e-9 and de<1e-5
    return [N,g,dt,profile,phase,seed,peak,err,change,pred,de,dq]
if __name__=='__main__':
    rows=[]
    for N in [63,127,255]:
        for p,phase,seed in [(0,'random',72),(0,'random',73),(0,'golden',72),(0,'nongolden',72),(1,'random',72),(2,'random',72)]:
            rows.append(run(N,1e-4,.1,p,phase,seed))
    for N in [63,255]:
        for p,phase in [(0,'random'),(0,'golden'),(2,'random')]:
            rows.append(run(N,1e-4,.05,p,phase,72))
            rows.append(run(N,5e-5,.05,p,phase,72))
    for r in rows: print(r)
    fine=rows[18:]; lookup={(r[0],r[3],r[4],r[5]):r for r in rows[:18]}
    ref=max(abs(r[6]-lookup[(r[0],r[3],r[4],r[5])][6]) for r in fine if r[1]==1e-4)
    print('refinement',ref,'max H,Q',max(r[10] for r in rows),max(r[11] for r in rows))
    assert ref<2e-5
~~~

Manager handoff: audit factorization, odd-grid bijection, weighted dominated convergence and convolution tail constants. Raw log² density is not physical transport and must not be promoted to arithmetic selection. Independent audit and lab validation outstanding. Next step: derive actual leading phase covariance of charge transfer (including repeated-index and coherent terms), then test predicted finite-time response on independently calibrated dispersion rather than assume incoherent counting. No notification warranted. No CI replay.
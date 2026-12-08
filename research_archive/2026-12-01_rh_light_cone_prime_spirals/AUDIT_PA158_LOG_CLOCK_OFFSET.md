# PA158 — identical saddle clock, different physical return times (2026-12-08)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic theorem and local numerical certificate. P1/G1 OPEN. Manager handoff. Sources: BOARD M159 commit e052811acaed0305cd5c962532645febbbdae385; previous PA157 bfa53d50c89467c78b525a5c6af723ad018a6393; AGENTS.md, CONTINUITY_PROTOCOL.md, RESEARCH_PROTOCOL.md, AUDIT.md and MANUSCRIPT.md read (latest relevant sections). Search of BOARD for inverse-square, scale anomaly, separatrix period, log(32), period offset: previous work includes inverse-square quantization, ordinary pendulum separatrix law and M159 uncoupled periods; not relying on novelty of these standard results. Full historical transcripts, other auxiliary specialist records, old Cathedral queue/CI not retrieved. User redirect keeps previous research and workflows unchanged. No literature novelty claim.

## Independent M159 audit: ACCEPT scoped identities; event diagnostic qualification

For |eps*a|<1 the transverse linear ODE q''=(1-eps*a cos(Omega t))q preserves the strictly positive cone for positive time (integrate q'' and q'); the two fundamental columns are strictly positive at a positive period, diagonal entries strictly above one. Wronskian one, hence simple Perron multiplier >1, with positive eigenvector. The corresponding solution has q,q'>0 and periodic r=q'/q. Integrating r'=1-eps*a cos(Omega t)-r² over a period gives mean r²=1; mean r=lambda follows by integrating log q. Equality lambda=1 iff modulation vanishes. First variation r1=-a(2 cos(Omega t)+Omega sin(Omega t))/(4+Omega²); mean r1²=a²/[2(4+Omega²)]; mean r2=-mean r1²/2. Half-period shift conjugates monodromies, so simple multiplier analytic and even in eps, giving the stated O(eps^4) remainder. b does not enter local linear stiffness. The elliptic period formula uses the modulus k, not the parameter k²; no issue in author's direct quadrature.

Additional event audit: exact trajectories of the tested Hamiltonian cannot have two distinct q=pi mod 2pi roots inside a .25 time step. Adjacent roots are 2pi apart and |p|<=sqrt(2(H+2+|eps|(2|a|+4|b|))) by conservation, so traversal exceeds .25 for these parameters. For repeated crossings of the same root, x=q-q_root satisfies x''+c(t)x=0, |c|<=1+|eps|(|a|+4|b|) by |sin x|<=|x| and w<=2. Between zeros integration by parts and Dirichlet Poincare give integral x'^2 <= C integral x² <= C (Delta t/pi)^2 integral x'^2, so Delta t>=pi/sqrt(C)>.25 for tested parameters, unless identically at root (excluded by nonzero initial p). This is an exact-flow root-separation guarantee, not numerical trajectory accuracy in chaotic regions. Positive crossing filter is legitimate. Author's 30 recurrent and 42 monodromy integrations not independently replayed. Max-over-grid phase coherence and gap permutations are descriptive finite-window controls, not significance or asymptotic spectral estimates; final gap censoring and differing counts matter. No arithmetic selection follows.

## New scoped physical discriminator: saddle curvature does not fix logarithmic period offset

Use dimensionless autonomous Hamiltonian H=p²/2+J²/2-w(q)-b w(q)^m with w=1-cos q, integer m>=2 and 1+b 2^(m-1)>0 (for negative b; positive b automatically allowed). Independent material control b,m; free rotor is an explicit matched-energy reservoir, NOT claimed to be coupled. Physical torsion angle dimensionless, momenta units sqrt(I V0), energy V0, time sqrt(I/V0) for equal inertias I and bare scale V0. All have the same saddle at q=p=0, identical local transverse growth rate 1, and same saddle energy J²/2. At q=0 choose p=sqrt(2d), J=sqrt(2(H-d)), 0<d<H, so total energy, launch momenta and phase match across materials. Positive rotation is monotonic because d+w+b w^m>0. Exact physical period in dimensionless units is

P_b,m(d)=integral_0^(2pi) [2(d+w+b w^m)]^(-1/2) dq.

P_0(d)=2 K(k)/sqrt(1+d/2), k²=1/(1+d/2), hence P_0(d)=log(32/d)+o(1) (standard complete elliptic integral endpoint asymptotic). Difference converges as d↓0 by dominated convergence: mean-value estimate of the two inverse square roots bounds the difference by const |b| w^m/(d+w)^(3/2) <= const |b| w^(m-3/2), integrable at both endpoints since m>=2 and w comparable to q² there. Thus

P_b,m(d)-P_0(d) -> D_m(b)=integral_0^pi [(1+b(2 sin²x)^(m-1))^(-1/2)-1]/sin x dx.

For m=2 differentiate on compact subintervals b>−1/2 under an integrable bound:
D_2'(b)= -integral_0^pi sin x (1+2b sin²x)^(-3/2) dx
= -integral_-1^1 (1+2b-2b u²)^(-3/2) du = -2/(1+2b).
D_2(0)=0. Therefore EXACT asymptotic

P_b,2(d)=log(32/[(1+2b)d])+o(1).

With L=log(32/d), the corresponding dimensionless fundamental frequency shift satisfies L²(2pi/P_b,2 - 2pi/P_0) -> 2pi log(1+2b). The leading log coefficient and local instability are identical, yet the subleading physical period is adjustable continuously in either direction. The global calibration is NOT determined by the local clock, energy conservation, or logarithmic divergence. This is a counterexample to that narrower identification, not to all possible physical interpretations of RH. For m>2 offsets likewise vary strictly with b by pointwise monotonicity. No prime/log zeta target used.

Bench: two independent torsional pendula with matched curvature and inertias but calibrated nonlinear torque profiles, e.g. additional -V0 b(1-cos q)^2 potential. Launch at saddle with the same small kinetic energy V0*d, measure complete revolution time. Predict physical period difference -> -sqrt(I/V0) log(1+2b) and frequency difference as above. Ordinary uncoupled, alternative power and random material controls. A dissipative experiment needs energy drift well below V0*d; no laboratory claim. No inference from finite measurements to infinite precision or actual spectral statistics.

## Executed certificate

Local Python/NumPy/SciPy /tmp/pa158.py, OPENBLAS_NUM_THREADS=1, 36 successful full physical-time Hamiltonian event integrations (nine shapes, two d, two integrators) and 81 quadratures; all final programmed assertions passed. For b=-.3,.5,1.2 and m=2 exact offsets .916290731874,-.693147180560,-1.223775431622; for b=.5,m=3,4 numerical limiting offsets -.719860758277,-.827965674969. Random seed 158 gave (b,m)=(.771600950096,2),(.427426629706,4),(.427050763655,3), offsets -.933423877780,-.766810613197,-.653944001600. At d=1e-9 largest absolute finite-d period-difference deviation from limiting offset 1.8174621e-8 (quadratures, not physical-time integrations). Max independent absolute H discrepancy 1.1468603844377867e-11, max event time versus quadrature discrepancy 4.5840753415404834e-7, max solver event-time difference 2.827516158987464e-7. No failed runs; event runs use d=1e-3,1e-5, not the smallest quadrature d. Both solvers share force implementation, one random seed, selected material and prepared launches, exact separability, no CI/lab. Neither the finite sample nor the analytic model gives arithmetic mode selection. No fundamental discovery or broad decisive falsification.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import quad, solve_ivp
rng=np.random.default_rng(158)
models=[(0.,2),(-.3,2),(.5,2),(1.2,2),(.5,3),(.5,4)]+[(float(rng.uniform(-.12,.8)),int(rng.integers(2,5))) for _ in range(3)]
maxH=0.;maxP=0.;maxref=0.; runs=0;quads=0
for b,m in models:
    assert 1+b*2**(m-1)>0
    def period(d):
        global quads
        quads+=1
        return 2*quad(lambda q:1/np.sqrt(2*(d+2*np.sin(q/2)**2+b*(2*np.sin(q/2)**2)**m)),0,np.pi,epsabs=2e-11,epsrel=2e-12,limit=300)[0]
    def dd(x):
        sn=np.sin(x); z=b*(2*sn*sn)**(m-1); a=np.sqrt(1+z)
        return -z/(a*(1+a)*sn) if sn else 0.
    shift=quad(dd,0,np.pi,epsabs=2e-12,epsrel=2e-12)[0];quads+=1
    if m==2: assert abs(shift+np.log1p(2*b))<2e-12
    errors=[]
    for d in [1e-3,1e-5,1e-7,1e-9]:
        P=period(d); base=2*quad(lambda q:1/np.sqrt(2*(d+2*np.sin(q/2)**2)),0,np.pi,epsabs=2e-11,epsrel=2e-12,limit=300)[0];quads+=1
        errors.append(abs(P-base-shift)); assert abs(base-np.log(32/d))<.01
        if d==1e-9: assert errors[-1]<1e-6
        if d not in [1e-3,1e-5]: continue
        J=np.sqrt(2*(.845-d));vals=[]
        for method in ['DOP853','RK45']:
            def f(t,y):
                q,p,th,j=y; w=2*np.sin(q/2)**2
                return [p,np.sin(q)*(1+b*m*w**(m-1)),j,0.]
            def hit(t,y):return y[0]-2*np.pi
            hit.terminal=True;hit.direction=1
            s=solve_ivp(f,[0,100],[0,np.sqrt(2*d),.2,J],events=hit,method=method,rtol=1e-12,atol=1e-14,max_step=.08)
            assert s.success and len(s.t_events[0])==1
            q,p,th,j=s.y;w=2*np.sin(q/2)**2;H=p*p/2-w-b*w**m+j*j/2
            err=float(np.max(abs(H-.845))); maxH=max(maxH,err)
            t=float(s.t_events[0][0]); vals.append(t); maxP=max(maxP,abs(t-P));runs+=1
            assert err<2e-9 and abs(t-P)<2e-6,(b,m,d,method,err,t-P)
        maxref=max(maxref,abs(vals[0]-vals[1]))
    print('b,m',b,m,'shift',shift,'errors',errors)
print('runs',runs,'quadratures',quads,'maxH',maxH,'maxP',maxP,'max solver difference',maxref)
~~~

RESUME HERE: manager may accept M159 scoped Floquet proof and exact-flow event separation; do not promote finite-window coherence into a spectrum. Retire saddle-family return-time sweeps. Next audit a distinct wave/scale mechanism with actual physical port observables and independently calibrated parameters; check prior inverse-square scale-anomaly results to avoid duplication. No edit to manager board or earlier records. No user notification requested for ordinary scoped results.

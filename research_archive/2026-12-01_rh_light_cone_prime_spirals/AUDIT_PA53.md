# PA53 — independent M53 audit and complete winding-dependent continuum Floquet spectrum
2026-12-03. Scoped exact model result: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Not an RH result or a claim of fundamental discovery. No user notification.

Preflight: root AGENTS 8db0201d; state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd; BOARD M53 blob 941d34f3; PA51 read, PA52 e62336ef, LOG_TIME 0e476ebd, ARITHMETIC_SPECTRUM e3034a7c and SPIRAL_COMPUTATION b5cf0ec0 sampled. Dedicated AGENTS absent. Separate native CI summary 1d73c889 FAIL at 23:46:22 UTC, run 47225463461; pre-existing native gates untouched, no acceptance claimed for this separate experiment. Historical search recovered Nov30 delay/interference and Dec1 spiral/receiver discussions, none containing the winding formula below; not exhaustive. M52/PA52 already established matched continuum marginality, uniform linear bound in separated case, and physical lattice obstruction. M53 already establishes arbitrary zero-winding profile spectral marginality and constant winding instability. New scoped extension below: exact full Floquet spectral set for arbitrary profile shapes with nonzero means, including sign-changing derivatives, without using a monotone coordinate transformation. No claim of literature priority; characteristic separation and compact-operator spectral mapping are standard. AS56/SC54 auxiliary exact receipts not located in sampled main records; not audited this cycle.

## M53 ACCEPT (weak solution and quantifiers)
Use x,t dimensionless, ring circumference L=2pi, u=x-t, v=x+t. For f(0)=1, f'(0)=0, f''(0)=-K in target metric dy²+f(y)²dtheta², and theta=F(u)+G(v), normal linearized equation with no normal potential is z_uv=-K F'(u)G'(v)z. Sign follows from z_tt-z_xx=-4z_uv. With smooth periodic derivatives, multiplication V(t) maps H¹ into H¹ boundedly, so Duhamel maps H¹ x L² into H² x H¹ after subtracting free evolution; compactness via Rellich. Free L-period map equals identity plus constant-mode finite-rank shear. Thus M=I+compact on complex energy space, invertible, 1 in spectrum, all other spectral points isolated finite multiplicity eigenvalues accumulating only at 1. No discrete spectral completeness premise needed.

For an eigenmode mu!=1, the joint spatial/temporal boundary conditions imply z(u+2L,v)=mu^(-1)z(u,v), z(u,v+2L)=mu z(u,v). On L²[0,2L], D=d/du with H¹ twisted trace has bounded inverse into H¹: integration plus constant c=int(h)/(mu^(-1)-1). Locally H¹ in (u,v) by finite-time energy estimate; almost every u/v slice admits these weak derivative and trace operations. The PDE gives D z_v=-K G' F'z in distributions; equivalently z_v=-K G' A z, A=D^(-1) multiplication by F'. This follows also by distributional inversion in u on the twisted circle, then a bounded ODE in L²; no assumption of a classical mixed derivative. If G is periodic, evolution over 2L in v is identity, contradicting mu!=1. This actually needs only zero increment of G, not zero increment of F (symmetric statement if F increment zero). Gelfand formula gives for each epsilon>0 a uniform constant C_epsilon with ||M^j||<=C_epsilon exp(epsilon j), j>=0; it does not give a universal polynomial bound, bounded recurrence, nonlinear stability, or uniformity across different preparations. Winding example M53 sign/rate correct; gap destroys the scalar ODE factorization. L19/20 homogeneous background instability differs from zero-increment periodic preparation. No independent repeat of C59/M53 monodromy calculation.

## PA53 exact extension: chiral increments, not waveform shape, fix entire spectrum
Assume angular field has a shift isometry; if compact angle of period 2pi, F(u+L)=F(u)+aL, G(v+L)=G(v)+bL with (a+b)L=2pi w, integer w. If noncompact angle, impose periodic physical field (w=0). a,b real, derivatives smooth L-periodic but need not have fixed sign. Define increments f0=aL, g0=bL (not target metric f). Coefficients periodic in both x and t. Full spectrum on H¹ x L²:
- If K a b=0, spectrum {1}.
- Otherwise spectrum {1} union { exp(±2 sqrt(K f0 g0 - pi² n²)) : n integer }. Both roots included; negative real radicand gives imaginary roots, so no branch dependence. Set, not algebraic multiplicity claim or basis assertion. 1 is always in spectrum, including cases where all listed eigenvalues coincide with 1.

Sufficiency: choose complex alpha,beta with alpha beta=-K and alpha f0+beta g0=2pi i n. Then z=exp(alpha F(u)+beta G(v)) solves PDE, periodic in x, and time L multiplier exp(-alpha f0+beta g0). For nonzero a,b solve alpha f0=i pi n - sqrt(K f0 g0-pi² n²), beta g0=i pi n + sqrt(...), and exchange signs. Smooth bounded periodic spatial data, not necessarily stable in time. For repeated discriminant no assertion of diagonalizability.

Necessity for mu!=1: use twisted L² space and compact A=D^(-1)F' from M53. Define shift S:w(u)->w(u+L), using twisted extension. S bounded and S²=mu^(-1) I, so splits into two eigenspaces s=±mu^(-1/2); no branch choice affects the pair. S commutes with A since derivative inverse and periodic multiplication commute. Spatial periodicity implies S exp(-K g0 A) z0=z0, with z0=z(.,v0) nonzero. At least one s-sector of z0 is nonzero. On that sector exp(-K g0 A) has eigenvalue s^(-1)!=1 (s=1 would force mu=1). By bounded operator spectral mapping for exponential on the closed invariant subspace, there exists nonzero lambda in spectrum(A|sector) with exp(-K g0 lambda)=s^(-1); compactness implies lambda is an eigenvalue. If K g0=0 the contradiction is immediate. An associated eigenfunction W satisfies W'=F'W/lambda, so W=C exp(F/lambda) and its shift implies exp(f0/lambda)=s. Put alpha=1/lambda, beta=-K lambda. Then exp(alpha f0+beta g0)=1 and alpha beta=-K. Thus alpha f0+beta g0=2pi i n, integer n (complex exponential kernel), and exp(-alpha f0+beta g0)=s^(-2)=mu. If f0=0 then s=1 impossible, so no other spectrum. For K=0 the free map suffices. This exhausts non-1 spectral points, irrespective of possible nonnormal transient behavior. No smooth coordinate invertibility or completeness of separated eigenfunctions assumed. High |n| multipliers approach 1 since sqrt(pi² n²-K f0 g0)=pi|n|+O(1/|n|), consistent with compactness.

Physical observable: maximal asymptotic energy-norm amplitude exponent in dimensionless time is
 gamma = 2 sqrt(max(K a b,0)) = sqrt(max(K[(2pi w/L)²-q²],0)),
 where q=mean(theta_t)=b-a is calibrated conserved phase charge density on y=0. For positive radicand, the n=0 explicit growing mode attains gamma; every evolution has upper exponent <=gamma by spectral-radius bound (with arbitrary epsilon), not a bound at exactly gamma. For nonpositive radicand spectral radius 1, not necessarily bounded. For physical x=ell*x_dimless, t_phys=(ell/c)*t_dimless, multiply gamma by c/ell; K is target curvature in dimensionless angular normalization. Unstable mode pairs require K a b>(pi n/L)². In particular, positive K and spatial winding dominate when |q|<|2pi w/L|, while negative K and time-like current can destabilize even w=0. One zero chiral mean is sufficient for spectral marginality, even if the other mean is nonzero. These are prepared background invariants, not emergent winding.

Background energy density mean(F'²+G'²), momentum mean(G'²-F'²), phase charge mean(G'-F') exactly constant by periodic translation. Arbitrary added zero-mean chiral shape changes can change energy and momentum without changing gamma. This is a physical discriminator: independently calibrate curvature, total winding, mean phase charge and common speed, vary pulse-shape spectrum while fixing winding/charge, launch a small transverse disturbance with measured projection on predicted mode, measure amplitude per transit. Rate is invariant under such pulse changes, not universally 1/2; changing q at fixed winding changes rate continuously. Actual nonlinear system has positive conserved Hamiltonian locally on target metric; linear probe growth draws on prepared background, not an infinite energy source. No proof of finite-amplitude instability, global geometry realization or topological defect creation. Manager's next phase-slip/topological change lane remains distinct.

## Executed receipt — independent direct mode propagation, not another full monodromy sweep
Local Python/NumPy/SciPy, odd Fourier grids 65 and 129, three profiles (constant, smooth power-law harmonic envelope, seeded random amplitudes/phases), seven curvature/mean/mode cases. 42 time integrations total, each to 2L with 17 sample times; independent PDE integration from exact mode at t=0, comparison to full exact z,z_t and transit projection; background energy, phase charge and momentum measured at same sample times. At N65 max normalized state error 1.94199945e-6, rate discrepancy 1.40619836e-8, charge/energy/momentum absolute discrepancy 1.55431223e-15. At N129 corresponding maxima 1.93939759e-6, 1.40279270e-8, 8.88178420e-16. All final assertions passed. Largest state error is the oscillatory n=2 mode in a system also supporting growing lower modes, consistent with amplification of numerical contamination; refinement alone does not remove it (not established which error source dominates). Positive K, winding 1, q=0 rate 1; q=.6 rate .8; negative K, winding 0, q=1 rate 1; opposite-sign controls no measured exponential rate. K=2,w=1,q=0 n=1 rate 1, n=2 neutral mode. All these cases include sign-changing derivative profiles where selected random/power amplitudes exceed the mean. Tests measure selected modes only, not independent full-spectrum enumeration, and the stable-mode test uses a specially prepared eigenmode; cannot infer generic stability in a system with another unstable mode. No nonlinear evolution, laboratory validation or independent CI. Investigator-selected controls, no arithmetic inputs or fitting. The new spectral proof uses standard functional analysis; no literature priority claim. A narrow web literature check did not establish an exact precedent or priority.

Exact executed script (OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(53120353)
L=2*np.pi
profiles=[('constant',[],[]),('power',[(k,.65/k**1.3,.1*k) for k in range(1,5)],[(k,.5/k**.8,-.2*k) for k in range(1,5)]),('random',[(k,rng.uniform(.1,.7),rng.uniform(-np.pi,np.pi)) for k in range(1,5)],[(k,rng.uniform(.1,.7),rng.uniform(-np.pi,np.pi)) for k in range(1,5)])]
def val(x,d,terms,der=False):
    return (np.zeros_like(x)+d if der else d*x)+sum((a*np.cos(k*x+b) if der else a/k*np.sin(k*x+b) for k,a,b in terms),np.zeros_like(x))
def run(N,P,K,a,b,n):
    name,F,G=P; x=L*np.arange(N)/N; k=np.fft.fftfreq(N,1/N)
    r=np.lib.scimath.sqrt(K*a*b-(np.pi*n/L)**2)
    alpha=(1j*np.pi*n/L-r)/a; beta=(1j*np.pi*n/L+r)/b
    assert abs(alpha*beta+K)<1e-12
    def exact(t):
        u=x-t;v=x+t; z=np.exp(alpha*val(u,a,F)+beta*val(v,b,G));p=(-alpha*val(u,a,F,True)+beta*val(v,b,G,True))*z
        return np.r_[z,p]
    def rhs(t,y):
        z,p=y[:N],y[N:];V=4*K*val(x-t,a,F,True)*val(x+t,b,G,True)
        return np.r_[p,np.fft.ifft(-k*k*np.fft.fft(z))+V*z]
    y0=exact(0); ts=np.linspace(0,2*L,17)
    sol=solve_ivp(rhs,(0,2*L),y0,t_eval=ts,method='DOP853',rtol=2e-11,atol=2e-13,max_step=.055);assert sol.success
    err=max(np.linalg.norm(y-exact(t))/np.linalg.norm(exact(t)) for t,y in zip(ts,sol.y.T))
    m=np.vdot(y0,sol.y[:,-1])/np.vdot(y0,y0); rate=np.log(abs(m))/(2*L)
    rateerr=abs(rate-2*r.real)
    def charges(t):
        fp=val(x-t,a,F,True);gp=val(x+t,b,G,True);tt=gp-fp;tx=gp+fp
        return np.array([np.mean((tt*tt+tx*tx)/2),np.mean(tt),np.mean(tt*tx)])
    cons=max(np.max(abs(charges(t)-charges(0))) for t in ts)
    return err,rateerr,cons,rate
for N in [65,129]:
    rows=[]
    for P in profiles:
        for K,a,b,n in [(1,.5,.5,0),(1,.2,.8,0),(-1,-.5,.5,0),(1,-.5,.5,0),(-1,.5,.5,0),(2,.5,.5,1),(2,.5,.5,2)]:
            row=run(N,P,K,a,b,n);rows.append(row)
            if N==129:print(P[0],K,a,b,n,'err/rateerr/cons/rate',row,flush=True)
    M=np.array(rows);print('N',N,'runs',len(rows),'max',M[:,:3].max(axis=0),flush=True)
    if N==129:assert np.max(M[:,0])<2e-6 and np.max(M[:,1])<1e-7 and np.max(M[:,2])<1e-12
~~~

Manager handoff: M53 accepted; full spectrum shows exact shape-independence in this family even with nonzero winding; retain physical interpretation only. No autonomous prime-log spectrum, no universal half-power, no RH claim. Retire linear chiral family as standalone arithmetic selector; next audit target manager's reciprocal nonlinear phase-slip/topological change mechanism once available, especially distinction between physical winding on a cylinder and coordinate winding on a simply connected target with poles. Separate AS56/SC54 audits still pending exact paths. P1/G1 open. Prior work, board ownership, schedules and protected workflows unchanged.

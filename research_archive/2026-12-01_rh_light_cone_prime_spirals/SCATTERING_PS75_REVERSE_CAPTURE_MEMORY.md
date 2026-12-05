# PS75 — phase-sensitive reverse capture at the continuum edge
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-dimensional identities and executed envelope experiment; conditional on PS74 limiting spectrum for continuum prediction. No fundamental arithmetic discovery, no routine notification. Manager audit requested in this owned note.

Preflight: AGENTS.md and BOARD.md opening, PS74 full note at prior commit 54ef89ad15e39600a27ef2fa9803c79955139255, SCATTERING.md opening, docs/RESEARCH_STATE.md and RESEARCH_LOG.md openings, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL excerpts, CI summary at 4933443 (PASS for that older commit, not this experiment) read. PS73 static kernel, PS74 driven release and PS72 radiating rotor recovered from current conversation and PS74. Historical records not exhaustive. Separate RH lane supersedes native Cathedral queue and registry duties. No changes to prior files, board, gates, workflows or schedules. Related public prior art: Sokolovski and Pons, Phys Rev A 94 013410 (2016), https://doi.org/10.1103/PhysRevA.94.013410, abstract describes universal loss from a slowly driven bound state approaching continuum. No claim of literature novelty.

## Derivation and physical prediction

In the slow positive-frequency cusp envelope from PS74, i A_t = -A_xx + V A on x>=0, with real time-dependent Robin boundary A_x(0)=r(t)A(0), chosen with a linear ramp across a calibrated threshold. Units here are dimensionless; the physical time scale of PS74 is ell*tau/c, tau=2m*(Z/(2m*nu))^(2/3), m=1/2. In the envelope with kinetic coefficient one, the energy scale is rdot^(2/3), with local defect correction C^(4/3) (C is bounded threshold wave value at entrance relative to far field). Wave action is the conserved L2 norm. The quadratic energy form is integral(|A_x|^2+V|A|^2) dx + r|A(0)|^2, so dE/dt=rdot|A(0)|^2. This is an externally driven envelope, not autonomous geometry or a new physical law.

Finite real symmetric Hamiltonian H(t), real initial bound eigenvector b of unit norm, forward propagator U. Reverse the order of the Hamiltonians without reversing the sign: the reverse propagator is U^T (each exponential is symmetric, and product order reverses). The same holds exactly for midpoint Cayley steps. Let released state y=Ub, expanded as a_j in the real final eigenbasis. For an arbitrary injected final-basis packet c, reverse bound amplitude b^T U^T c_in= sum a_j c_j. Consequently:
* perfect conjugation a_j* followed by reverse ramp gives exact unit capture;
* conjugate and then wait d under final H: F(d)=|sum p_j exp(-i E_j d)|^2, p_j=|a_j|^2;
* passive reversal of ramp without phase conjugation: F_passive=|sum a_j^2|^2, generally not unity;
* random independent phases on the conjugated spectrum give E[F]=sum p_j^2 (exact average). In a smooth continuum with non-atomic weights this tends to zero as resolution tends to infinity; finite-bin values depend on box size and are not a material invariant.

Thus the energy spectrum alone cannot predict capture. The time-reversed wave requires an incoming field (active phase conjugation of the whole outgoing field); reversing the external spring alone does not reverse radiation. This is a discriminating control against claims of irreversibility or critical-line selection from norm conservation alone, but it is generic unitary mechanics.

Using PS74 reduced infinite-ramp outgoing energy density P(e)=2 sqrt(e) exp(-4 e^(3/2)/3) for e>=0, predict ideal phase-matched delayed capture F(D)=|integral P(e) exp(-i e D) de|^2 with D=physical delay*c/(ell*tau). Normalization follows by e^(3/2) substitution. Near zero P(e)=2 sqrt(e)+O(e^2). Subtract 2 sqrt(e) times a smooth cutoff equal to one near zero; the remainder has integrable second derivative and no boundary term on integrating twice by parts, hence O(D^-2). The leading cutoff Fourier integral is 2 Gamma(3/2) exp(-3pi i/4) D^-3/2 (Watson endpoint expansion, or subtract 2 sqrt(e) exp(-e), which has integrable second derivative remainder and exact gamma transform). Thus F(D)~pi D^-3. This is a conditional asymptotic of ideal capture using the PS74 spectral density, NOT a statement about unforced radiation tails or zeta resonance damping; convergence of full wave dynamics to that ideal remains open.

## Executed experiment (local Python/NumPy/SciPy)
Six finite-envelope configurations, each with four independently propagated trajectories: release, phase-conjugated return, passive return, conjugated return delayed by D=2. Also 2000 random-phase draws per configuration. Controls: uniform transformed cusp, truncated positive inverse-square potential, seeded random blocks; cusp resolution, larger domain and slower ramp. No primes, zeta or fitted data in any input. The flat scalar envelope is exactly the same operator as the transformed uniform cusp. The chosen rate, endpoint D and defects are experimental controls. The endpoint detuning is +/-4*rscale/C^2, so effective scaled endpoints +/-4; finite endpoint is not the infinite-ramp analytic law. The eigenbasis is finite-box standing modes, not a direct outgoing port measurement. Dirichlet far boundary and chosen box affect the incoherent result.

All final assertions passed in local execution. Max norm residual 2.66e-12, work residual 4.22e-14 (absolute normalized envelope energies), perfect capture deviation 5.33e-12. Direct delayed and passive return agree with predicted finite spectral overlaps to <1e-8 (asserted). Random phase sample means within five standard errors of exact average. Continuum quadrature at D=0,.5,1,2,4,8,16,32,64,128 gave F=1,.9384482447,.7799671279,.4028990883,.07296872582,.007371999821,.0008195861167,.00009815362271,.00001208424089,.000001502436504. D^3 F at 128=3.150837720, approaching pi, not a proof of asymptotic.

Finite experiment table: kind, rate, h, L; mean excess/scale, delayed capture D=2, passive capture, randomized exact average:
cusp .008 .25 100; .7446108783,.4011545054,.005565481797,.1450316221
power .008 .25 100; .6874724076,.4652674786,.006336236821,.1418400196
random .008 .25 100; .7159811986,.4369152851,.005717774575,.1426918952
cusp .008 .125 100; .7445429278,.4011950202,.005560478132,.1450538274
cusp .008 .25 200; .7446077350,.4011559202,.005579670014,.07294774568
cusp .001 .25 200; .7445429179,.4011950123,.005560473492,.1450538207

For first three C=1,1.1294122663,1.0787752194. Cusp delay D=2 differs by 0.42% from ideal prediction; power/random differ appreciably at tested rate even with contact scaling (no claim of universal convergence for controls). Doubling box nearly halves random-phase capture, while coherent delayed capture is almost unchanged. Slower cusp with scaled domain agrees with spatially refined cusp due to envelope scale invariance, not an independent proof of continuum convergence.

Falsifiable physical experiment: measure emitted complex wave quadratures, actively conjugate and reinject, vary delay relative to PS74 tau, measure recovered bound action; compare passive and scrambled-phase controls at equal injected action. Finite-bandwidth reversal, losses, external work, finite port and imperfect threshold calibration can all limit capture. No full-wave or laboratory verification. Next step: introduce a dynamical rather than prescribed spring with reciprocal work coupling, test whether a threshold crossing is self-sustained under conserved total energy and without external phase conjugation. No fundamental arithmetic discovery or decisive broad falsification established.

## Executed reproduction
Save as ps75.py and run OPENBLAS_NUM_THREADS=1 python ps75.py. No CI claim.
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal, solve_banded
from scipy.integrate import quad
from scipy.special import gamma

def model(kind,h,L):
    n=round(L/h); x=np.arange(n)*h
    d=np.full(n,2/h**2); o=np.full(n-1,-1/h**2); o[0]*=np.sqrt(2)
    if kind=='power': d[1:]+=.06/(1+x[1:])**2*(x[1:]<20)
    if kind=='random':
        a=np.random.default_rng(20261205).permutation(np.array([-.012,-.008,-.004,0,.004,.008,.012,.016]))
        d[1:]+=np.where(x[1:]<8,a[np.minimum(x[1:].astype(int),7)],0)
    u=np.ones(n)
    for i in range(n-2,0,-1):u[i-1]=-(d[i]*u[i]+o[i]*u[i+1])/o[i-1]
    crit=-o[0]*u[1]/u[0]; C=np.sqrt(2)*u[0]
    d[0]=crit
    return d,o,C

def sweep(d,o,r0,r1,T,dtmax,h,y):
    steps=int(np.ceil(T/dtmax)); dt=T/steps; z=.5j*dt
    ab=np.zeros((3,len(d)),complex); ab[0,1:]=z*o; ab[2,:-1]=z*o
    W=0.; prev=abs(y[0])**2; base=d.copy()
    for k in range(steps):
        d[0]=base[0]+2/h*(r0+(r1-r0)*(k+.5)/steps)
        ab[1]=1+z*d
        rhs=(1-z*d)*y; rhs[:-1]-=z*o*y[1:]; rhs[1:]-=z*o*y[:-1]
        y=solve_banded((1,1),ab,rhs,check_finite=False)
        new=abs(y[0])**2; W+=(r1-r0)/steps/h*(prev+new); prev=new
    d[0]=base[0]+2/h*r1
    return y,W

def energy(d,o,y):return np.sum(d*abs(y)**2)+2*np.sum(o*(y[:-1].conj()*y[1:]).real)

def run(kind,rate,h=.25,L=100,dt=.04):
    d,o,C=model(kind,h,L); base=d.copy(); rscale=(rate*C*C)**(1/3); escale=rscale**2
    det=4*rscale/C**2; T=2*det/rate
    d[0]-=2*det/h
    e,v=eigh_tridiagonal(d,o,select='i',select_range=(0,0)); b=v[:,0].astype(complex)
    d=base.copy(); y,W=sweep(d,o,-det,det,T,dt,h,b.copy()); E=energy(d,o,y)
    lam,U=eigh_tridiagonal(d,o); a=U.T@y; p=abs(a)**2; norm=sum(p); assert e[0]<0<lam[0]
    assert abs(norm-1)<1e-9 and abs(E-e[0]-W)<.003*max(1,abs(W))
    d=base.copy(); rec,_=sweep(d,o,det,-det,T,dt,h,y.conj().copy()); F=abs(np.vdot(b,rec))**2
    assert abs(F-1)<1e-8
    passive=abs(np.sum(a*a))**2
    d=base.copy(); pr,_=sweep(d,o,det,-det,T,dt,h,y.copy()); assert abs(abs(np.vdot(b,pr))**2-passive)<1e-8
    print("passive",kind,rate,h,L,passive,flush=True)
    delay=np.array([0,.5,1,2,4,8]); pred=abs(np.exp(-1j*np.outer(delay/escale,lam))@p)**2
    yd=U@(a.conj()*np.exp(-2j*lam/escale)); d=base.copy(); rec,_=sweep(d,o,det,-det,T,dt,h,yd)
    F2=abs(np.vdot(b,rec))**2; assert abs(F2-pred[3])<1e-8
    rng=np.random.default_rng(75); phase=rng.uniform(0,2*np.pi,(2000,len(p))); samples=abs(np.exp(1j*phase)@p)**2
    incoh=np.sum(p*p); se=np.std(samples,ddof=1)/np.sqrt(len(samples)); assert abs(np.mean(samples)-incoh)<5*se
    print(kind,rate,h,L,'C',C,'mean',sum(lam*p)/escale,'normerr',norm-1,'workerr',E-e[0]-W,'F',F,'F2',F2,'delay',pred,'incoh',incoh,'MC',np.mean(samples),'SE',se,flush=True)
    return pred,incoh

def char(t):
    f=lambda e: 2*np.sqrt(e)*np.exp(-4*e**1.5/3)
    if t==0:return quad(f,0,np.inf)[0]**2
    return quad(f,0,np.inf,weight='cos',wvar=t,epsabs=1e-11)[0]**2+quad(f,0,np.inf,weight='sin',wvar=t,epsabs=1e-11)[0]**2
if __name__=='__main__':
    for t in [0,.5,1,2,4,8,16,32,64,128]:print('continuum',t,char(t), 'scaled',t**3*char(t),flush=True)
    for kind in ['cusp','power','random']:run(kind,.008)
    run('cusp',.008,h=.125,dt=.02)
    run('cusp',.008,L=200)
    run('cusp',.001,L=200,dt=.04)
~~~

RESUME HERE: reciprocal autonomous spring with bounded mechanical potential and conserved envelope+mechanical energy. Read PS74/75; compare release/capture with externally prescribed ramp and no prime inputs. Manager audit requested, no direct dispatch or audit receipt.

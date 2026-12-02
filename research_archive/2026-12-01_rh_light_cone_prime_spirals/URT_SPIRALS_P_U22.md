# P-U22 — causal mediator radiation threshold for a mobile bound pair (2026-12-02 UTC)

P1 OPEN. URT Spiral Structure lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact linearized model and finite executed controls; independent audit requested. No user notification warranted. Read root AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), continuity protocol (61459cfddab270c187cf628ed60b84749d290a0c), current manager BOARD through M25, U19/U20/U21 (latest U21 recommends finite-speed reciprocal mediator), and cone-energy PCE16 (06e4f353b26266394006cc598ac645d65e162db1: fixed two-port polarization conversion, not this mobile-pair radiation problem). U21 found finite-radius binding from competing instantaneous Gaussian cross stresses, but frequency ratios varied with parameters. New premise here: local dynamical mediating fields with independent field energies and finite wave speed. U22 file absent at preflight. Unrelated Cathedral queues and full historical transcripts not reread. No other file, workflow, physical gate or schedule changed.

## Independent physical hypothesis and conserved dynamics

Can competing short/long-range reciprocal mediators retain a bound relative oscillation once radiation is allowed, and is the stability threshold an intrinsic arithmetic number? Use a 1D effective classical wave model (not the U21 optical PDE): two identical freely mobile particles with equal inertial mass M, positions X1,X2, two real massive scalar wave fields u_j, equal propagation speed c, gap frequencies m_a<m_r. Both fields have positive kinetic/gradient/mass energy. The long-range field couples with equal charges, short-range with opposite charges. Choose length unit c*t0, time t0, energy E0; all below dimensionless, physical masses M E0/c^2, gap angular frequencies m_j/t0, lengths multiplied by c*t0. Field units chosen to normalize the wave kinetic energy. Independently specified Gaussian source profile h_a(x) with integral 1 and Fourier transform exp(-a^2 k^2/2). Let S_a=g_a[h(x-X1)+h(x-X2)], S_r=g_r[h(x-X1)-h(x-X2)]. Hamiltonian
 H=sum_i P_i^2/(2M)+sum_j int (u_j,t^2+u_j,x^2+m_j^2 u_j^2)/2 dx + sum_j int S_j u_j dx.
Equations u_j,tt-u_j,xx+m_j^2 u_j=-S_j and P_i dot=-sum_j int (partial_Xi S_j)u_j dx. Translation and time invariance give conserved total momentum (including field momentum -int u_t u_x) and energy. Completing the square with L_j=-d_x^2+m_j^2 shows bounded energy below for fixed smeared source strengths. The mediator is a local hyperbolic PDE with speed 1; the rigid noncompact Gaussian source has tails and is an effective particle coupling, not a strictly local microscopic relativistic model. No imposed phase, damping or arithmetic frequencies. No lab validation or literature-priority claim.

Reflection-invariant breathing sector X1=r/2, X2=-r/2, field a even, field r odd, invariant by symmetry and uniqueness where the evolution exists. Reduced inertia mu=M/2. Minimize field energy at fixed r: u_j^0=-L_j^-1 S_j. Up to self constants, the static pair interaction is
 V(r)= - integral_0^infty (g_a^2 cos(kr)/(k^2+m_a^2) - g_r^2 cos(kr)/(k^2+m_r^2)) exp(-a^2 k^2) dk/pi.
Point source limiting potential is -g_a^2 exp(-m_a r)/(2m_a)+g_r^2 exp(-m_r r)/(2m_r) for r>0; point limit not used dynamically. Equal-sign scalar charges attract, opposite-sign repel. Select a computed positive nondegenerate local minimum r0, K=V''(r0)>0, not a desired separation.

Write x=r-r0, v_j=u_j-u_j^0(r0), b_j=partial_r S_j(r0). Linearized energy, after subtraction of static equilibrium energy, is exactly
 H2=mu xdot^2/2+K x^2/2+sum_j (||v_j,t||^2+||L_j^(1/2)(v_j+L_j^-1 b_j x)||^2)/2.
Thus H2 positive and conserved; local radiation does not violate total energy. Linear equations mu xddot=-[K+sum <b,L^-1 b>]x-sum <b,v>, v_tt=-Lv-bx. In Fourier space on R the squared derivative couplings (positive-k measure dk/pi) are
 B_a(k)=g_a^2 k^2 exp(-a^2 k^2) sin^2(kr0/2),
 B_r(k)=g_r^2 k^2 exp(-a^2 k^2) cos^2(kr0/2).
One continuum channel per reflection parity. This is an exact linearization about the static pair, NOT a finite-amplitude moving-orbit simulation. Physical radiation flux in each free mediator is -u_t u_x; the derivative source tails make the free-region interpretation approximate at finite distance.

## Exact spectral threshold prediction

For a mode x proportional to exp(-i omega t) with lambda=omega^2 below first gap m_a^2, the field amplitude is v=-x(L-lambda)^-1 b. Substitution gives
 F(lambda)=K-mu lambda-lambda I(lambda)=0,
 I(lambda)=sum_j int_0^infty B_j(k)/[(k^2+m_j^2)(k^2+m_j^2-lambda)] dk/pi.
F(0)=K>0 and F'(lambda)=-mu-sum_j int B_j(k)/(k^2+m_j^2-lambda)^2 dk/pi<0. At the lower edge I and F' remain finite because B_a=O(k^4); m_r>m_a. Thus define
 mu_c=K/m_a^2-I(m_a^2).
For mu>0 and mu>mu_c exactly one subgap breathing mode exists; for mu<mu_c no subgap breathing mode. If mu=mu_c>0, the edge mode itself is normalizable since B_a/(k^2)^2=O(1), with exponential Fourier cutoff. This statement concerns the breathing sector only and does not exclude embedded modes at frequencies where all on-shell overlaps vanish. At the first edge, if r0>0, the retarded self-energy imaginary part magnitude in the convention lambda=(omega+i0)^2 for m_a<omega<m_r is B_a(k*)/(2 k*), k*=sqrt(omega^2-m_a^2). It scales as g_a^2 r0^2 k*^3/8. A parity-swapped derivative with cos in place of sin has k* scaling instead and a divergent threshold norm; this is a detector/alternate-charge parity control, not the same bound equilibrium. The cubic suppression follows from destructive interference of the two source derivatives, not a golden angle or zeta zero. Frequency or mass threshold and edge exponent are physically distinct. The critical mass varies with source parameters; it is not the RH half-line or a universal energy threshold.

For the initial perturbation x=1, xdot=0, v=-L^-1 b, v_t=0 (unit linear response, actual displacement can be taken arbitrarily small), the projection amplitude onto the subgap mode is
 A_bound=[mu+sum_j int B_j/(W_j(W_j-lambda)) dk/pi]/[mu+sum_j int B_j/(W_j-lambda)^2 dk/pi], W_j=k^2+m_j^2.
This follows by mass-weighted orthogonal projection onto (1,-(L-lambda)^-1 b), no normalization fit. It predicts a persistent bound-mode component; no claim of uniform long-time decay of the complementary signal, nonlinear asymptotic stability or complete spectrum.

## Executed local numerical experiment

NumPy/SciPy CPU, OPENBLAS_NUM_THREADS=1. Two continuum quadratures (20001/40001 samples on [0,100]), seven full spatially reconstructed *linearized* field-particle dynamics (five inertia values, two joint box/grid/time refinements), eight seeded random material controls, three matched static power-law controls, four threshold norm quadratures and two edge slope fits. All asserted checks in main script passed. No CI run, no rigorous discretization bound.

Baseline a=.12, ma=1,mr=3,ga=1,gr=2. r0=.7507163540277522, K=.4785156674145434, mu_c=.31714907885033505. Subgap omega for mu=.4,.6,1.2: .9277372929644805,.7988386193843272,.5967258918714805. No subgap mode for mu=.12,.25. Time-domain fields expanded in standing Fourier modes in a periodic box of length 128, N=1536, dt=.01, T=50; measured bare field perturbation energy outside |x_space|>10 divided by initial full H2, not an absorbed or dissipated energy. Sampling before possible return from the periodic boundary at speed <=1, up to numerical dispersion and Gaussian tails. For mu=.12,.25,.4,.6,1.2 respectively:
 - late (40<=t<=50) particle displacement RMS: .1249367281,.5467680371,.6735255482,.6525012552,.7175411099.
 - outward-region field energy at T=50 / H2(0): .9212584367,.2458179357,.04682398336,.01991533040,.005021767202.
 - initial outside field fraction 3.28769e-10 in all five cases.
 - maximum sampled relative H2 deviations 7.00237e-5,3.69301e-5,2.52121e-5,1.77870e-5,9.41222e-6.
 - projected amplitudes for the three subgap modes .9527067341,.9799718519,.9949473370. RMS is not the projection amplitude and finite-window RMS depends on phase. Near-edge mu=.25 still retains substantial particle motion at T=50, as expected for weak on-shell coupling; no assertion of complete decay on this horizon.

Joint refinement L=192,N=3072,dt=.005 for mu=.12,.6: late RMS .1249404627,.6525032785; outside fractions .9213621542,.01991721342; H2 deviations 1.75070e-5,4.44675e-6. No separate isolation of numerical errors. At very large distance the source tails are negligible but the field-energy partition is not exact outgoing flux in a finite box.

Random material controls (seed 20261202, eight independent (a,mr,gr) with ma=ga=1): critical masses .2991313663,.1746925166,.2640837483,.05089007365,-.005012493142,.5790283382,.3060531628,.2797337832. All sampled static curvatures positive; the negative threshold means all positive inertias have subgap modes in that sampled model. No universal mass or golden relationship. Direct instantaneous power-law potential C/r^p-D/r^q, p>q>0, calibrated solely to the same r0,K for each of (p,q)=(4,2),(6,2),(3,1), has small-oscillation frequencies 1.9969052461 and .8930431750 for mu=.12,.6, with no radiation channel at all. This is a matched mechanical null, not a dynamical field control and not an arithmetic fit.

Additional threshold control: integrate B_a/k^4 with dk/pi, excluding zero, k on [0,100] with respectively 1001,2001,4001,8001 grid points: even-source derivative .1493439283,.1515855197,.1527066163,.1532672022; parity-swapped: 3.085701853,6.385521264,12.98886593,26.19740875. The latter diverges as the infrared cutoff decreases. Log-log fits of on-shell overlap B/(2k) over k=.001..05 (40 points) give slopes 2.9999763106 and .9999400481 for sin and cos respectively, supporting exact asymptotics only. These are not fitted fundamental exponents.

## Reproduction (executed locally; compact formatting)

~~~python
import numpy as np
from scipy.integrate import simpson
from scipy.optimize import brentq
from math import pi
def model(a=.12,ma=1.,mr=3.,ga=1.,gr=2.,n=40001):
    k=np.linspace(0,100,n); w=k[None,:]**2+np.array([ma,mr])[:,None]**2
    g=np.array([ga,gr])[:,None];sg=np.array([1,-1])[:,None];s2=np.exp(-(a*k)**2)
    def Vp(r):return simpson(np.sum(sg*g*g*k*np.sin(k*r)*s2/w,axis=0),x=k)/pi
    r=brentq(Vp,.1,5)
    K=simpson(np.sum(sg*g*g*k*k*np.cos(k*r)*s2/w,axis=0),x=k)/pi
    b2=g*g*k*k*s2*np.array([np.sin(k*r/2)**2,np.cos(k*r/2)**2]);lam=ma*ma
    def I(lam):
        v=np.zeros_like(b2);np.divide(b2,w*(w-lam),out=v,where=(w!=lam))
        return simpson(v.sum(axis=0),x=k)/pi
    muc=K/lam-I(lam)
    def eig(mu):
        if mu<=muc:return np.nan
        return np.sqrt(brentq(lambda l:K-mu*l-l*I(l),0,lam))
    return r,K,muc,eig
def run(mu,L=128,N=1536,dt=.01,T=50,a=.12,ma=1.,mr=3.,ga=1.,gr=2.,tag='base'):
    k=2*pi*np.fft.rfftfreq(N,L/N)[1:-1]
    w=k[None,:]**2+np.array([ma,mr])[:,None]**2
    g=np.array([ga,gr])[:,None];sg=np.array([1,-1])[:,None];s2=np.exp(-(a*k)**2)
    def vp(r):return 2/L*np.sum(sg*g*g*k*np.sin(k*r)*s2/w)
    r=brentq(vp,.1,5);K=2/L*np.sum(sg*g*g*k*k*np.cos(k*r)*s2/w)
    b=np.sqrt(2/L)*g*k*np.sqrt(s2)*np.array([-np.sin(k*r/2),np.cos(k*r/2)])
    kb=K+np.sum(b*b/w);x=1.;v=0.;q=-b/w;p=np.zeros_like(q)
    def accel(x,q):return -(kb*x+np.sum(b*q))/mu,-w*q-b*x
    def energy(x,v,q,p):return .5*(mu*v*v+K*x*x+np.sum(p*p+w*(q+b*x/w)**2))
    E0=energy(x,v,q,p);tall=[];xall=[];drift=0;outside=[]
    grid=(np.arange(N)+N//2)%N-N//2;mask=np.abs(grid*L/N)>10
    def field(z):
        f=np.zeros((2,N//2+1),complex)
        f[:,1:-1]=N/np.sqrt(2*L)*z*np.array([1,-1j])[:,None]
        return f
    for j in range(round(T/dt)+1):
        if j%round(.1/dt)==0:
            tall.append(j*dt);xall.append(x)
            drift=max(drift,abs(energy(x,v,q,p)/E0-1))
        if j%round(5/dt)==0:
            fq=field(q);fp=field(p);df=fq.copy();df[:,1:-1]*=1j*k
            u,ut,ux=(np.fft.irfft(f,n=N,axis=-1) for f in (fq,fp,df))
            ed=.5*(ut*ut+ux*ux+np.array([ma,mr])[:,None]**2*u*u)
            outside.append(float(ed[:,mask].sum()*L/N/E0))
        if j==round(T/dt):break
        av,ap=accel(x,q);v+=dt/2*av;p+=dt/2*ap
        x+=dt*v;q+=dt*p
        av,ap=accel(x,q);v+=dt/2*av;p+=dt/2*ap
    t=np.array(tall);xx=np.array(xall)
    early=np.sqrt(np.mean(xx[t<=10]**2));late=np.sqrt(np.mean(xx[t>=T-10]**2))
    _,_,muc,eig=model(a,ma,mr,ga,gr);omega=eig(mu);amp=np.nan
    if np.isfinite(omega):
        l=omega**2;norm=mu+np.sum(b*b/(w-l)**2)
        amp=(mu+np.sum(b*b/(w*(w-l))))/norm
    ret=dict(tag=tag,mu=mu,L=L,N=N,dt=dt,T=T,K=K,r=r,omega=omega,muc=muc,amp=amp,early=early,late=late,outside0=outside[0],outsideEnd=outside[-1],drift=drift)
    print(ret,flush=True);assert drift<.002;return ret
if __name__=='__main__':
    r,K,muc,eig=model()
    print('continuum',r,K,muc,[eig(m) for m in [.12,.25,.4,.6,1.2]])
    r2,K2,muc2,_=model(n=20001)
    assert max(abs(r-r2),abs(K-K2),abs(muc-muc2))<1e-8
    for m in [.12,.25,.4,.6,1.2]:run(m)
    for m in [.12,.6]:run(m,L=192,N=3072,dt=.005)
    rng=np.random.default_rng(20261202)
    for j in range(8):
        a=rng.uniform(.07,.17);mr=rng.uniform(2.5,3.5);gr=rng.uniform(1.5,3.2)
        r,K,muc,_=model(a=a,mr=mr,gr=gr)
        print('random',a,mr,gr,r,K,muc);assert K>0
    for p,q in [(4,2),(6,2),(3,1)]:
        r,K,_,_=model();D=K*r**(q+2)/((p-q)*q);C=q*D*r**(p-q)/p
        print('power',p,q,C,D,[np.sqrt(K/m) for m in [.12,.6]],flush=True)
    r,K,mc,eig=model();a=.12
    for n in [1001,2001,4001,8001]:
        k=np.linspace(0,100,n)[1:]
        b2=k*k*np.exp(-(a*k)**2)*np.sin(k*r/2)**2
        b2odd=k*k*np.exp(-(a*k)**2)*np.cos(k*r/2)**2
        print(n,simpson(b2/k**4,x=k)/np.pi,simpson(b2odd/k**4,x=k)/np.pi)
    k=np.geomspace(1e-3,.05,40)
    for f in [np.sin,np.cos]:
        y=k*np.exp(-(a*k)**2)*f(k*r/2)**2/2
        print(np.polyfit(np.log(k),np.log(y),1)[0],y[0],y[-1])
~~~

## Manager handoff / resume

A new scoped physical discriminator is the coexistence of a static bound separation with a dynamically mass-controlled radiation edge, including a symmetry-protected square-integrable threshold mode. Independently measure mediator wave speeds and gap frequencies from dispersion, source size and signed force calibration from static response, and the pair inertia. Use a small displacement perturbation and measure the relative displacement spectrum, outgoing energy and gap-edge overlap exponent. Varying only inertia keeps the equilibrium unchanged yet changes the existence of the subgap mode; reversing the coupling parity changes the gap-edge scaling. A direct matched static potential has no outgoing-energy channel. There is no arithmetic identification, no logarithmic frequency ladder, no universal threshold or golden selection. The system is a finite-parameter effective model, not a new fundamental law. P1 OPEN. No substantial discovery notification. Request independent audit of the edge eigenmode and mass criterion. Next distinct question: test nonlinear radiation via higher harmonics of the subgap motion and assess whether symmetry blocks every open channel or just the linear one, with the full energy balance and a small-amplitude null. Do not repeat static U21/U22 scans. Preserve evidence.

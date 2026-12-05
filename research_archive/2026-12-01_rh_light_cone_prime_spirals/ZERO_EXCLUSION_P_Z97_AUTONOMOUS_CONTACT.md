# P-Z97 — autonomous contact destabilization of a dark orbit
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (specified reduced model and leading instability). P1/G1 open. Manager audit requested. Not a notification milestone: no independent arithmetic or fundamental physical discovery.

Continuity: root AGENTS, openings of state/log/protocol/continuity, BOARD opening and ZERO_EXCLUSION.md fetched. Exact preceding P-Z96 commit bc5b551019847eeb8d5bb74531355e9ea5915f68 read in full; its resume asks for a positive autonomous contact and radiation sidebands. BOARD latest tail not successfully recovered; complete November transcripts and other lane notes not retrieved. No old files, board, physical gates, workflows or schedules changed. No claim of new native Cathedral result or literature priority.

## Positive autonomous wave/contact model
In the logarithmic line x=log(r/r0), dimensionless time tau=v t, reduce the trapped dark branch of P-Z96 to a unit-mass oscillator q of frequency w. Let z be an independent odd contact displacement (mass normalized to one), frequency O, and u the common line. The following is a new investigator-selected conservative reduced model, not a derived exact projection of the prior three-channel PDE:
H = (qdot²+w²q²+zdot²+O²z²)/2 + int (u_tau²+u_x²+m²u²)dx/2 + beta (u(0)+g q z)²/2.
m,beta,w,O positive; g dimensionless under chosen coordinate/energy units. Physical energy is a common chosen unit times H; physical frequencies v times dimensionless frequencies. The square includes the backreaction counterterm and guarantees positivity. In the full line u solves u_tt=u_xx-m²u-beta delta(x)(u(0)+gqz), and q_tt=-w²q-beta g z(u(0)+gqz), z_tt=-O²z-beta g q(u(0)+gqz). Differentiating H gives exact conservation, with outward line flux J=-u_t u_x. No external time modulation or drive. Exchange q,z -> -q,-z leaves u unchanged. The exact dark orbit q=A cos(wt), z=u=0 remains invariant; no deterministic departure from exactly symmetric initial data is possible. The question is transverse instability, not literal symmetry violation from zero seed.

Linearization about that orbit leaves q unperturbed to first order and gives a periodically coupled z and u. For a force at the origin at frequency nu in the exp(-i nu t) convention, the outgoing common line susceptibility is chi(nu)=1/(beta-2 i k(nu)), k=sqrt(nu²-m²), retarded branch with Im k>0 for Im nu>0. On the positive propagating axis Im chi=2 k/(beta²+4 k²), on negative axis its opposite, and in gap it is real. At leading order the two generated line sidebands have frequencies O+w and O-w; the latter is negative when w>O. Eliminating u gives the Floquet shift near O:
  nu-O = beta g² A²/(4 O) - beta² g² A²/(8 O) [chi(O+w)+chi(O-w)] + O(A^4).
In particular gamma=Im nu = -beta² g² A²/(8 O) Im[chi(O+w)+chi(O-w)] + O(A^4).
If w>O+m, the difference sideband is a radiation channel carrying away energy while permitting transverse growth; the sum sideband competes with it. The sign depends on both independently calibrated frequencies and the contact impedance, not merely whether the difference channel is open. If w>O but w-O<m the sum channel gives negative leading imaginary shift when open. Negative imaginary outgoing continuation is a resonance, not an L² growing eigenmode.

Derivation and small-amplitude existence: write z=exp(-i nu t) sum_n Z_n exp(-2inwt), u(0)=exp(-i nu t) sum_n U_n exp(-i(2n+1)wt). Then U_n=-(beta g A/2)chi_n (Z_n+Z_(n+1)), chi_n=chi(nu+(2n+1)w). With a=beta g²A²/4 the tridiagonal oscillator Floquet system has diagonal O²-(nu+2nw)²+2a-beta a(chi_(n-1)+chi_n), offdiagonal a(1-beta chi_n). If no sideband hits +/-m and O is not an integer multiple of w, the noncentral diagonal at A=0 is invertible on the natural weighted l² domain; its inverse is bounded (entries O(n^-2)). On a sufficiently small complex neighborhood of O the local outgoing branches are analytic and uniformly bounded, since high-frequency chi is O(1/|n|). The noncentral bounded perturbation is O(A²), so a Neumann inverse exists. The scalar Schur complement is analytic in nu and A² and has derivative -2O at A=0. The implicit function theorem gives a local root with the stated expansion (offdiagonal self-energy starts at A^4). If the leading gamma is strictly positive it lies in the upper half plane for small A, where every outgoing spatial sideband decays in |x|; the weighted harmonic coefficients and high-frequency susceptibility ensure finite-energy mode reconstruction. Thus a real linearized growing solution exists, despite positive total autonomous H, by drawing energy from the periodic dark orbit. This is a model-specific parametric instability, not a universal law. No nonlinear stability theorem or long-time attractor claimed.

## Executed numerical receipt
Local Python NumPy/SciPy /tmp/pz97.py, /tmp/pz97floq.py and /tmp/pz97big.py, exit 0. 30 continuum truncated Floquet roots (O=.6,.95, A=.025,.05,.1,.25,.5, N=1,2,4), two discrete roots; all root assertions passed. Max N=2 vs 4 difference 1.83e-13. m=.5,beta=g=1,w=1.3. At A=.025, O=.6 continuum gamma 3.20213825e-5 vs leading 3.20330151e-5; O=.95 gamma -1.78164507e-5 vs -1.78179101e-5. At A=.5 O=.6 gamma .01051010 (leading .01281321); O=.95 -.00685949 (leading -.00712716). Discrete dx=.2,.1 roots for O=.6,A=.5: .01033831,.01046791; measured full nonlinear small-seed amplitude growth slopes .01034027,.01046720 (dt=.05,.025). At O=.6,A=.25 slope .00303062; O=.95 A=.25/.5 slopes -.00180619/-.00702678. Slopes are diagnostic regressions, not fitted model constants.

15 full lattice integrations: 11 small seed (4 A/O scan, 3 flat/power/random spectral seeds, exact dark, g=0, joint refinement and independent time refinement) and four extended large-seed controls. All programmed assertions passed. Equal initial H=.5*w²*A² by adjusting q at initialization, not identical q displacement. Fixed seed z=1e-5, wave noise seeds normalized to tiny free-field energy, 24 band components with Gaussian localization, deterministic RNG. For O=.6 A=.5 slopes for flat/power/random .01034042/.01034144/.01034035; exact dark output zero, g=0 output zero and slope -1.78e-9. Independent time refinement dx=.2 dt=.025 slope .01033810. Max sampled relative H error .00105625 base, .00026382 finer dt. Wave-energy fraction at small seeds is below that global error, so it is not used alone as evidence of measurable energy transfer.

Extended T=550, z=1e-3, dx=.2 dt=.025, |x|<=610: O=.6 q oscillator retains .63814355 of H, z oscillator .04729015, exterior common energy |x|>10 .24936122, total free common energy .30153111; remaining energy in contact. O=.95 retains .99975644 with exterior .00000549004. Exact dark controls have zero common energy in both cases. Max sampled relative H error .00026405. The measured exterior stored energy is not integrated asymptotic outgoing flux; finite box, finite time, no numerical rigorous error bound or large-seed spatial refinement. The strong transfer exceeds sampled energy error by roughly three orders of magnitude. No laboratory validation. Parameters selected as two contrasting kinematic cases; they are not predictions of a parameter-free law. Generic initial-spectrum controls are finite deterministic noise profiles, not a claim about all stochastic processes.

## Reproduction (executed core consolidated)
~~~python
import numpy as np
from scipy.optimize import root
m=.5; beta=1.; w=1.3
def chi(nu,dx=0):
    k=np.sqrt(nu*nu-m*m+0j)
    if nu.real<0:k=-k if abs(nu.real)>m else k
    if abs(nu.real)<m and k.imag<0:k=-k
    if dx:k=k*np.sqrt(1-dx*dx*k*k/4)
    return 1/(beta-2j*k)
def rate(O,A,g=1,dx=0):
    return -beta**2*g*g*A*A/(8*O)*(chi(O+w,dx)+chi(O-w,dx)).imag
def floq(O,A,N,dx=0):
    def F(nu):
        k=np.arange(-N,N+1);u=nu+2*w*k
        ch=np.array([chi(nu+(2*j+1)*w,dx) for j in range(-N-1,N+1)])
        a=beta*A*A/4
        D=np.diag(O*O-u*u+2*a-beta*a*(ch[:-1]+ch[1:]))
        off=a*(1-beta*ch[1:-1]);D+=np.diag(off,1)+np.diag(off,-1)
        ix=np.arange(2*N+1)!=N
        return D[N,N]-D[N,ix]@np.linalg.solve(D[ix][:,ix],D[ix,N])
    sol=root(lambda x:[F(complex(*x)).real,F(complex(*x)).imag],[O,rate(O,A,dx=dx)],tol=1e-11)
    z=complex(*sol.x);assert abs(F(z))<1e-9
    return z
def run(O,A,seed='osc',g=1,dx=.2,dt=.05,T=280,z0=1e-5):
    n=round((T+60)/dx);x=np.arange(-n,n+1)*dx
    u=np.zeros(len(x));v=np.zeros_like(u);q=A;p=0.;z=z0;r=0.
    if seed not in ('osc','exact'):
        rng=np.random.default_rng(971205);k=np.arange(1,25)
        a=np.ones(24) if seed=='flat' else 1/k if seed=='power' else rng.uniform(.2,1.8,24)
        ph=rng.uniform(0,2*np.pi,24)
        u=np.exp(-x*x/32)*np.sum(a*np.cos(k*x[:,None]/5+ph),axis=1)
        u*=1e-6/np.sqrt(dx*np.sum(m*m*u*u)+np.sum(np.diff(u)**2)/dx)
    if seed=='exact':z=0.
    def forces(u,q,z):
        b=beta*(u[n]+g*q*z);f=-m*m*u
        f[1:-1]+=(u[2:]-2*u[1:-1]+u[:-2])/dx**2;f[n]-=b/dx;f[[0,-1]]=0
        return f,-w*w*q-g*z*b,-O*O*z-g*q*b
    def energy(u,v,q,p,z,r):
        ee=.5*dx*(v*v+m*m*u*u);b=np.diff(u)**2/(2*dx)
        ee[:-1]+=b/2;ee[1:]+=b/2
        return ee,.5*(p*p+w*w*q*q+r*r+O*O*z*z+beta*(u[n]+g*q*z)**2)+ee.sum()
    if seed!='exact':
        target=.5*w*w*A*A;ef=energy(u,v,0.,0.,z,r)[1]
        aa=w*w+beta*g*g*z*z;bb=beta*u[n]*g*z
        q=(-bb+np.sqrt(bb*bb+2*aa*(target-ef)))/aa
    H=energy(u,v,q,p,z,r)[1];f,fq,fz=forces(u,q,z);maxerr=0.;rec=[]
    for i in range(round(T/dt)):
        v+=dt*f/2;p+=dt*fq/2;r+=dt*fz/2;u+=dt*v;q+=dt*p;z+=dt*r
        f,fq,fz=forces(u,q,z);v+=dt*f/2;p+=dt*fq/2;r+=dt*fz/2
        if (i+1)%round(1/dt)==0:
            ee,e=energy(u,v,q,p,z,r);maxerr=max(maxerr,abs(e/H-1))
            rec.append([(i+1)*dt,.5*(r*r+O*O*z*z),.5*(p*p+w*w*q*q),ee[np.abs(x)>10].sum(),ee.sum()])
    rec=np.array(rec);t=rec[:,0];mask=(t>=60)&(t<=T-20)
    slope=np.polyfit(t[mask],np.log(rec[mask,1]),1)[0]/2 if seed!='exact' else 0.
    print(O,A,g,seed,dx,dt,'pred',rate(O,A,g,dx),'slope',slope,'end',rec[-1,1:]/H,'err',maxerr)
    assert maxerr<.002
    if seed=='exact':assert rec[:,1].max()==0 and rec[:,4].max()==0
    return slope,rec[-1,1:]/H,maxerr
if __name__=='__main__':
    for O in [.6,.95]:
        for A in [.025,.05,.1,.25,.5]:
            r=[floq(O,A,N) for N in [1,2,4]];assert abs(r[-1]-r[-2])<1e-7
            if A==.025:assert abs(r[-1].imag/rate(O,A)-1)<.003
            print(O,A,rate(O,A),r[-1],abs(r[-1]-r[-2]))
    print('discrete',floq(.6,.5,4,.2),floq(.6,.5,4,.1))
    for O in [.6,.95]:
        for A in [.25,.5]:
            s,e,err=run(O,A);assert s*rate(O,A)>0
    for seed in ['flat','power','random','exact']:
        s,e,err=run(.6,.5,seed)
        if seed!='exact':assert s>0
    run(.6,.5,g=0);run(.6,.5,dx=.1,dt=.025);run(.6,.5,dx=.2,dt=.025)
    for O in [.6,.95]:
        for seed in ['osc','exact']:run(O,.5,seed=seed,dx=.2,dt=.025,T=550,z0=1e-3)
~~~
The discrete susceptibility for positive-growth roots uses k_eff=k sqrt(1-dx²k²/4), the retarded continuation from the physical band; do not use a naive real square root above the discrete upper band. Only unstable discrete roots were evaluated; continuum outgoing roots for the damped case.

Physical test: couple a calibrated trapped mechanical mode to a second odd local oscillator and a logarithmic-speed acoustic line through a reciprocal quadratic spring extension u0+g q z; prepare q then remove drive. Measure line sidebands at w+O and w-O, transverse growth and conserved energy exchange under frequency/impedance scan, exact-symmetry and disconnected controls, and repeat at reduced amplitudes. Independent calibration of w,O,m,beta,g and the energy normalization is required. If a real device has extra channels or dissipation, these change the instability condition. This model can lose protection without external modulation, but does not select a golden or arithmetic hierarchy. Next: investigate whether repeated autonomous decay in a network can generate scale-free frequency statistics independently of assigned oscillator frequencies; use matched non-arithmetic controls and a conservation-law constraint on any cascade. Manager audit requested, no routine notification.

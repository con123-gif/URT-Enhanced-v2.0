# P-Z94 — logarithmic travel geometry with a conserved sub-threshold trapped mode
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model result; not an RH result, not a novelty claim. Manager audit requested, P1/G1 open. No notification milestone.

Continuity: read AGENTS.md, research state/log/protocol/continuity openings, board opening and current tail (M96), ZERO_EXCLUSION.md section index and Z1/Z2 opening, exact P-Z93 note at e1a67e0406843718faf93e2b0f84d643e736f1bb. Cathedral CI summary PASS 2026-12-05T18:17:32Z run 47550536419 at 44ce3fe; unrelated to this model. Prior conversation retrieval includes Golden Tunnel unitary dilation U_p f=p^-1/2 f(x/p), earlier P-G14 hyperbolic threshold 1/4, finite-chain logarithmic travel and M95–96 non-universality; raw historical receipts not recovered or reused. This work goes beyond merely reproducing a logarithmic coordinate or threshold: a compact density defect at fixed characteristic speed creates a genuine bound eigenmode at arbitrary subthreshold frequencies. Completed the P-Z93 resume question; M96's newest distinct handoff (protected degeneracy with reciprocal exchange) was read after the calculation; next step aligns with it. No old archive, gates, board, registry, workflows or schedules edited.

## Model, dimensions and exact conservative dynamics
An acoustic line r>0 with scalar displacement u(r,t), independent density per length mu(r)>0 and local tension tau(r)=mu(r)c(r)^2. Set c(r)=v r with v in inverse seconds, x=log(r/r0), mu(r)=m0 f(x)^2/r for arbitrary positive dimensionless f and constant mass m0. This is a deliberately selected scale-invariant speed profile, not a derivation of that material law from arithmetic. Time t is ordinary physical time; travel time along the line is |x2-x1|/v, not the arithmetic log coordinate itself. Action energy E=m0/2 int_R f^2 (u_t^2+v^2 u_x^2)dx, equation f^2 u_tt=v^2 (f^2 u_x)_x. Energy flux in x is -m0 v^2 f^2 u_t u_x. Set w=f u, q=f'/f. Then w_tt=-v^2 A w, A=(D-q)^*(D-q)=-D^2+q^2+q', with energy E=m0/2 int(w_t^2+v^2|w'-qw|^2)dx. Use the closed quadratic form on H^1(R) for bounded piecewise constant q, yielding a nonnegative self-adjoint operator and conserved energy. Across discontinuities w and w'-qw continuous, hence w' jump equals q jump times w. This corresponds to continuity of original displacement and traction, since f is continuous. Pure power-law mass density has f=e^(mx), q=m, and A=-D^2+m^2; continuous spectrum [m^2,infinity), dispersion omega=v sqrt(k^2+m^2). m=.5 gives dimensionless threshold 1/4 without any primes, but changing density changes m. Neither this spatial threshold nor the logarithmic wave coordinate is a temporal decay rate. Uniform density per length corresponds to m=.5. A generic speed law c=v r0 (r/r0)^b instead has dimensionless travel coordinate (r/r0)^(1-b)/(1-b) when b!=1, not logarithmic.

## Exact subthreshold trap at unchanged travel geometry
Fix m>0, L>0. Choose q=m outside [0,L], q=0 inside; f continuous by integration. Equivalently f=e^(mx) for x<0, f=1 on [0,L], f=e^(m(x-L)) for x>L. Both exterior power laws have same exponent and the same c(r) throughout. A=-D^2+m^2 outside, -D^2 inside, delta strengths -m at 0 and +m at L. Essential spectrum [m^2,infinity) follows from compactly supported perturbation in form/resolvent (or exterior matching). For eigenvalue lambda=k^2 in (0,m^2), kappa=sqrt(m^2-k^2), left decaying mode normalized to w(0)=1 has inside derivative kappa-m. Thus w(x)=cos(kx)+(kappa-m) sin(kx)/k. Right decay and jump imply w'(L-)=-(kappa+m)w(L). Substitution yields 2kappa cos(kL)-2k sin(kL)=0. Set k=m cos(theta), kappa=m sin(theta); ground branch satisfies
 theta = m L cos(theta), 0<theta<pi/2.
Unique by strict monotonicity, for EVERY L>0, and w positive throughout interval (its first zero is beyond kL=theta); tails positive. By one-dimensional oscillation theorem it is the lowest mode. No negative lambda by form positivity; zero would require w'=qw and w proportional to f, not square integrable at +infinity. The ground frequency is omega0=v m cos(theta); it tends continuously and strictly from vm to 0 as L goes 0 to infinity. Shallow defect kappa~m^2 L, m^2-lambda~m^4 L^2; wide defect k~pi/(2L). No external drive, dissipative loss, prescribed arithmetic frequencies or fitted constants. These are exact predictions in this model, not a novel physical law. A compact interval of changed density slope traps a mode despite identical exterior 1/4 threshold and identical logarithmic travel speed. Its normalized frequency is tunable by independent density geometry (physical extent ratio exp(L)); hence a universal critical spectral threshold plus causal logarithmic geometry and energy conservation alone cannot fix a universal spectral frequency or imply non-trapping. The compact defect breaks global dilation invariance; this does NOT falsify every exactly scale-invariant model or RH. Physical implementation requires calibrated varying tension and density; no lab or nonlinear backreaction test. Transfer H not identified with this wave operator; its signed zero-pole estimate remains unpaid.

## Executed receipt
Local container OPENBLAS_NUM_THREADS=1 python /tmp/pz94.py, exit 0, all programmed assertions passed. Conservative edge factor B w=(exp(-q dx/2) w_right-exp(q dx/2) w_left)/dx, A_h=B^T B, Dirichlet at finite padded endpoints. 36 lowest eigenvalue computations across m=.5,1,1.5, L=.5,1,2,4 and dx=.125,.0625,.03125; 12 pure-power-law controls; 8 random four-step density exponent controls; one additional eigensystem for propagation. Padding >=max(20,12/kappa) for defect sweep; not an independent boundary refinement. Max finest relative error 0.0001109750473; all refinements improved >8-fold over factor four smaller dx. Pure power-law controls matched finite FD formula to absolute 2e-11 and stayed above continuum threshold. At m=.5, L=.5,1,2,4 exact lambda=.2355640025,.2026652839,.1365617085,.06628906676. Random exponent controls at m=.5,L=4, seeds 94–101 lowest finite eigenvalues .2346812790,.2483782328,.2531341067,.2533791747,.2305511971,.2532838908,.2019304283,.2533437763; values above .25 are not proofs of no infinite-line bound state. The flat/power/random seed controls were three wave integrations each 16000 leapfrog steps, dt=.0125, on dx=.0625, m=.5,L=4,padding=40. Maximum relative staggered discrete energy error 3.78e-15, ground projection error 8.23e-12 relative to initial projection (against exact discrete cosine). Initial bound energy fraction 9.62e-7,1.23e-6,6.68e-7 respectively: these broadband rough seeds mostly excite high modes, not spontaneous coherent capture. No independent time-step refinement or boundary radiation model this cycle; finite box returns may occur. Bound-state proof, not finite propagation, establishes infinite-line trapping. Investigator-selected speed, density, defect shape and numerical controls; no arithmetic mechanism. The physical discriminator is change density slope while holding measured logarithmic travel times fixed and measure resonant frequency/decay using a localized low-band pulse; all units above.

## Exact executed replay
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
def exact(m,L):
    theta=brentq(lambda t:m*L*np.cos(t)-t,0,np.pi/2,xtol=1e-15)
    return (m*np.cos(theta))**2, m*np.sin(theta)
def grid(m,L,dx,pad,kind='defect',seed=94):
    n=int(round(pad/dx)); j=int(round(L/dx)); assert abs(j*dx-L)<1e-10
    x=np.arange(-n,j+n+1)*dx; mid=(x[1:]+x[:-1])/2
    q=np.full(len(mid),m)
    inside=(mid>0)&(mid<L)
    if kind=='defect': q[inside]=0
    elif kind=='power': q[:]=m
    elif kind=='random':
        rng=np.random.default_rng(seed); q[inside]=m*rng.uniform(0,2,4)[np.minimum(3,(mid[inside]*4/L).astype(int))]
    d=(np.exp(-q[:-1]*dx)+np.exp(q[1:]*dx))/dx**2
    off=np.full(len(d)-1,-1/dx**2)
    return x[1:-1],d,off
def apply(d,o,u):
    v=d*u; v[:-1]+=o*u[1:];v[1:]+=o*u[:-1];return v
maxerr=0
for m in [.5,1.,1.5]:
    for L in [.5,1.,2.,4.]:
        lam,kappa=exact(m,L);pad=max(20,12/kappa)
        errs=[]
        for dx in [.125,.0625,.03125]:
            x,d,o=grid(m,L,dx,pad); val=eigh_tridiagonal(d,o,select='i',select_range=(0,0),eigvals_only=True)[0]
            errs.append(abs(val-lam)/lam)
        maxerr=max(maxerr,errs[-1]);print('defect',m,L,lam,'errors',errs)
        assert errs[-1]<.001 and errs[-1]<errs[0]/8
        x,d,o=grid(m,L,.0625,pad,'power'); val=eigh_tridiagonal(d,o,select='i',select_range=(0,0),eigvals_only=True)[0]
        pred=(2*np.cosh(m*.0625)-2*np.cos(np.pi/(len(d)+1)))/.0625**2
        assert val>m*m and abs(val-pred)<2e-11
print('max fine relative eigenvalue error',maxerr)
for seed in range(94,102):
    x,d,o=grid(.5,4.,.03125,50,'random',seed); v=eigh_tridiagonal(d,o,select='i',select_range=(0,0),eigvals_only=True)[0]
    print('random lowest',seed,v)
x,d,o=grid(.5,4.,.0625,40); eig,vec=eigh_tridiagonal(d,o,select='i',select_range=(0,0)); phi=vec[:,0];omega=np.sqrt(eig[0]);dt=.0125;steps=16000
rng=np.random.default_rng(941205)
for kind in ['flat','power','random']:
    mask=(x>0)&(x<4); n=mask.sum(); freqs=np.fft.rfftfreq(n)*n
    amp={'flat':np.ones(len(freqs)),'power':1/(1+freqs),'random':rng.uniform(.1,1,len(freqs))}[kind]
    phase=rng.uniform(0,2*np.pi,len(freqs)); spec=amp*np.exp(1j*phase);spec[0]=spec[0].real
    u=np.zeros(len(x));u[mask]=np.fft.irfft(spec,n=n);u/=np.linalg.norm(u)
    u0=u.copy(); proj0=phi@u; assert abs(proj0)>1e-5
    un=u-.5*dt**2*apply(d,o,u)
    def energy(u,v):return .5*np.sum(((v-u)/dt)**2)+.5*u@apply(d,o,v)
    E0=energy(u,un); err=0; perr=0
    wdt=2*np.arcsin(dt*omega/2)
    for i in range(1,steps+1):
        nxt=2*un-u-dt**2*apply(d,o,un);u,un=un,nxt
        if i%100==0:
            err=max(err,abs(energy(u,un)/E0-1)); perr=max(perr,abs(phi@u/proj0-np.cos(i*wdt)))
    fraction=.5*eig[0]*proj0**2/(.5*u0@apply(d,o,u0))
    print('wave',kind,'energy error',err,'bound projection error',perr,'initial bound energy fraction',fraction)
    assert err<1e-9 and perr<1e-7
print('all assertions passed')
```

RESUME HERE: follow M96 distinct zero-exclusion handoff. Couple two identical logarithmic channels with reciprocal local elastic coupling and compare symmetry sectors; derive conditions for protected degeneracy or splitting, distinguish exact trapped modes from transient resonance. No more single-channel sweep. Manager audit requested in this owned note.

# PS16 — 2026-12-02: causal excitation, threshold branch and boundary-condition control

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scalar Robin model and scoped analytic endpoint calculation; OPEN for full continuum pulse on Hecke surfaces. Manager audit requested. No new arithmetic emergence or laboratory discovery. Preflight AGENTS.md, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md (eb517b145b73c80b2300e113dc270b75429112ae), and SCATTERING_PS15.md (commit 8c0fb80a25e4537d746cd937c454668d17d077fd) read. Board explicitly prioritizes this causal low-frequency branch check. Earlier full conversation/raw receipts not newly recovered; prior notes and supplied corrections suffice. No protected files, old physical gates, workflows, schedules or other lanes changed. No CI claim.

## Derivation and physically testable prediction

In the normalized cusp coordinate r=log(y/Y), conjugation of the scalar constant transverse mode by y^(1/2) gives a one-dimensional wave with operator -d_r^2+m^2, m=1/2, with physical time t_phys=ell*t/c_wave. Adopt Fourier time exp(-i omega t) in this note, the complex conjugate of PS15's positive-real-frequency convention. The outgoing wave exp(ik r) has k=sqrt(omega^2-m^2), positive on the positive continuum and Im k>0 in the upper omega half-plane near positive threshold. Eliminate compact interior and evanescent exterior modes as in PS15: let d(k)=D(k)/c be the real normalized Schur complement, even in k near zero when the eliminated system is invertible. The constant boundary forcing, divided by c, gives interface displacement Green function G=1/(d(k)-ik). For real k>0, Im G=k/(d^2+k^2). Physical scattering conserves flux; |R|=1 does not fix Im G or decay exponent. This is a collocated force/displacement response, NOT a reflected pulse spectral amplitude.

The continuum contribution of the retarded wave response to a unit force impulse is (2/pi) integral_m^infinity Im G sin(omega t) d omega, by the spectral theorem dmu/dlambda=Im G/pi, lambda=omega^2, with sin(t sqrt(lambda))/sqrt(lambda). This excludes all discrete spectral contributions, in particular the constant eigenfunction of the finite-area surface. A physical detector would need to subtract such modes or project its source/readout; do not equate the continuum response to the unprocessed total field. For causal force f(t)=1_{t>=0} t^9 exp(-t)/9!, transform F(omega)=(1+i omega)^(-10) in the convolution with sin(omega(t-u)). For t large, the complex integral Z(t)=(2/pi) integral Im G F exp(i omega t) d omega has physical output Im Z, up to the exponentially small forcing tail due to extending the convolution from u<=t to infinity. In the Robin model the impulse kernel is bounded: subtract its high-frequency 1/omega sine integral; difference is L1, including the integrable threshold singularity, and the remaining sine integral is uniformly bounded. Thus the extension error is bounded by a constant times the gamma survival probability. At t=80 this is already tiny. The band-windowed continuum kernel below is also bounded.

If d(0)=d0 !=0 and analytic in k^2, then Im G= sqrt(2m)/d0^2 (omega-m)^(1/2)+O((omega-m)^(3/2)). For a smooth cutoff identically one near threshold, Watson's endpoint expansion (e.g. integrate Abel-regularized monomials, integrate by parts on the interior) gives
Z_branch ~ (2/pi) sqrt(2m) Gamma(3/2) F(m) exp(i(mt+3pi/4))/(d0^2 t^(3/2)).
If d0=0 and d(k)=O(k^2), instead Im G~(2m)^(-1/2)(omega-m)^(-1/2), giving
Z_branch ~ (2/pi) Gamma(1/2) F(m) exp(i(mt+pi/4))/(sqrt(2m)*sqrt(t)).
The endpoint expansion alone is not a proof of full asymptotics of a hyperbolic response; poles, other threshold or discrete contributions and high-frequency uniformity require control. Threshold frequency in physical units is c_wave/(2 ell), NOT a decay rate.

Exact passive nonarithmetic control: half-line scalar Klein-Gordon field with energy E=1/2 integral_0^infinity (u_t^2+u_r^2+m^2 u^2)dr + a u(0)^2/2, a>=0. Boundary condition u_r(0)=a u(0)-f(t) follows from the boundary action. Integration by parts gives dE/dt=f(t) u_t(0) (no incoming power at infinity), so the post-forcing dynamics is positive and conservative. For outgoing field G_a=1/(a-ik); there are no bound modes for a>=0. The entire causal driven continuum response has the two asymptotic exponents above (smooth high-frequency tail, all derivatives integrable after source weighting). For small positive a, crossover scale t_c=2m/a^2 follows from the threshold substitution v=t(omega-m): k^2~2m v/t and relative denominator depends on a^2 t/(2m). This is a scale prediction, not an exact crossover time or fit. Neumann a=0 yields t^-1/2, any fixed positive Robin a yields eventual t^-3/2, with identical spectral threshold and bulk dynamics. Consequently neither a threshold nor positive energy determines a universal decay exponent. This is conventional boundary physics, not a novel law or broad falsification of RH as physical law. Power-law/random controls from PS6–8 and PS12 retained; here the sharper control changes only the boundary while keeping the bulk and threshold identical. Positive Robin a=|d0| matches leading density, not full reflection phase (the geometric d0 is negative); do not use a negative Robin model that would introduce an instability.

## Executed local receipts

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. PS15 mesh and DtN retained (H=1.25,J=4). d0 across N=16,24,36,52:
q3: -.5778457002, -.5778272920, -.5778191102, -.5778157019.
q7: -1.0393842781, -1.0386635255, -1.0383396293, -1.0382041032.
At N52, d(.01),d(.05),d(.1):
q3 -.5778470556,-.5785996000,-.5809519830;
q7 -1.0384618060,-1.0446591198,-1.0641811469.
Nonzero d0 in all meshes; no rigorous continuum enclosure. q7/q3 predicted asymptotic amplitude ratio (d03/d07)^2 about .310, no dependence on primes. This prediction is for equal normalized boundary forces, not equal flux incident packets.

Actual causal Robin model integrated over the entire continuum using weighted quadrature to infinity. The reported complex ratios are Z/predicted leading term, at t=80,160,320,640,1000 respectively. 
a=0: 1.052798-.033404i, 1.025705-.015292i, 1.012676-.007328i, 1.006294-.003589i, 1.004018-.002280i.
a=.5778157018881558: 1.153577-.159566i,1.076404-.069633i,1.037900-.032547i,1.018856-.015738i,1.012044-.009952i.
a=1.0382041032249845: 1.164930-.110797i,1.078752-.047759i,1.038434-.022240i,1.018983-.010740i,1.012095-.006789i.
a=.2: .882100-.438623i,.986895-.258732i,1.013183-.135871i,1.012574-.068113i,1.009479-.043407i.
a=2: 1.167147-.094365i,1.079198-.040544i,1.038535-.018857i,1.019007-.009101i,1.012105-.005752i.
Different independently chosen passive boundaries produce the predicted differing threshold powers. No fit of decay rate or coefficient. Quadrature not interval certified.

Hecke geometries: isolate only threshold branch by a C^3 frequency taper equal to 1 through .8 and 0 at/after 1.2, cubic spline of smooth Im G/sqrt(omega-m) and Fourier-weighted quadrature. This frequency projection is a diagnostic, NOT a causal full output. Actual causal input is the same gamma pulse. Mesh+sampling N16/201 and N24/401. At times above, N24 ratios:
q3 1.145233-.184784i,1.074604-.081035i,1.037496-.037940i,1.018759-.018360i,1.012005-.011613i.
q7 1.134478-.226625i,1.072378-.100153i,1.036983-.046979i,1.018636-.022744i,1.011956-.014388i.
Maximum absolute change in normalized ratios from N16 to N24 roughly .00009 (q7 t80); finer d0 computed separately. Both reproduce t^-3/2 threshold contribution. Exact continuum d0 and asymptotic full geometric pulse remain open. No zeta/primes input. Numerical branch agrees with ordinary nonarithmetic wave mechanics.

Failed/partial full-band attempt (preserved): 4-node Gauss panels in omega to W=6, first panel square-root substitution. q3 N16 step .02, N24/36 step .01 computed 1100/2200/2200 nodes. N36 normalized ratios t80/160/320/640/1000: 1.145360-.184024i,1.074585-.080807i,1.026702-.037976i,1.404156-1.140639i,1.962979+6.900222i. Last two grossly underresolved phase; do not interpret. The N36 finer grid to W=7 timed out before receipt, no q7 full-band claim. Threshold-only test above is a separate completed experiment, not a substitution claimed as full causality. Retire the inference that universal cutoff fixes time decay. PS15 finite-band resonance and PS16 low-frequency branch are distinct measurements; crossover in full geometric pulse not yet measured.

Physical discriminator: same positive bulk waveguide cutoff, tune passive end spring a from 0 to positive values while keeping speed and mass constant. Apply calibrated causal drive and measure coherent boundary displacement, not envelope squared as energy flux. Expected exponents -1/2 and -3/2 with phase shift pi/2 and amplitude coefficient above; finite loss, finite length reflections and residual drive must be controlled. Compare geometry with cusp using normalized force and continuum projection. This could distinguish threshold tails from resonant exponential ringdown but does not select arithmetic.

## Reproduction (executed locally; use PS15 mesh implementation)
Copy the mesh function from SCATTERING_PS15.md unchanged. That function returns solve(k)=(R,den/c,res) where den/c=d+ik. Set d(k)=real(solve(k)[1]) for real k, including zero. The executed code independently returned the identical Schur d directly without the unused R/res calculation; same matrix/mesh. Use H=1.25,J=4 explicitly, not PS15 defaults. This shortened replay uses the same formulas and quadrature. At k=0 solve may emit division warning if den=0; actual meshes nonzero.

~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
from scipy.interpolate import CubicSpline
# from the PS15 code import mesh
m=.5; order=10; times=np.array([80.,160.,320.,640.,1000.])
source=lambda w:(1+1j*w)**(-order)
def make_d(q,N):
    s=mesh(q,N,1.25,4)
    return lambda k:s(k)[1].real
def predict(d):
    return 2/np.pi*np.sqrt(2*m)*gamma(1.5)*source(m)/d**2*np.exp(1j*(m*times+3*np.pi/4))*times**(-1.5)
def calc(fun,end,neumann=False):
    vals=[]
    for t in times:
        def low(x):
            w=m+x*x
            if x==0:return 2*source(m)*np.exp(1j*m*t)/np.sqrt(2*m) if neumann else 0j
            return 2*x*fun(w)*np.exp(1j*w*t)
        z=quad(lambda x:low(x).real,0,.1,epsabs=1e-13)[0]+1j*quad(lambda x:low(x).imag,0,.1,epsabs=1e-13)[0]
        def Q(part,weight):
            return quad(lambda w:part(fun(w)),m+.01,end,weight=weight,wvar=t,epsabs=1e-12,limlst=200,limit=500)[0]
        z+=Q(np.real,'cos')-Q(np.imag,'sin')+1j*(Q(np.imag,'cos')+Q(np.real,'sin'))
        vals.append(2/np.pi*z)
    return np.array(vals)
for q in (3,7):
    for N in (16,24,36,52):
        d=make_d(q,N)
        print(q,N,[d(k) for k in [0,.01,.05,.1]])
for a in [0.,.5778157018881558,1.0382041032249845,.2,2.]:
    def fun(w):
        k=np.sqrt(w*w-m*m);return k/(a*a+k*k)*source(w)
    pred=predict(a) if a else 2/np.pi*gamma(.5)/np.sqrt(2*m)*source(m)*np.exp(1j*(m*times+np.pi/4))*times**(-.5)
    print('Robin',a,'ratio',calc(fun,np.inf,a==0)/pred)
for q in (3,7):
    for N,n in [(16,201),(24,401)]:
        d=make_d(q,N);w=np.linspace(m,1.2,n);k=np.sqrt(w*w-m*m)
        dd=np.array([d(z) for z in k])
        f=CubicSpline(w,np.sqrt(w+m)/(dd*dd+k*k))
        def fun(w):
            x=np.clip((w-.8)/.4,0.,1.)
            taper=1-35*x**4+84*x**5-70*x**6+20*x**7
            return np.sqrt(w-m)*f(w)*source(w)*taper
        print('geometry branch',q,N,n,'d0',dd[0],'ratio',calc(fun,1.2)/predict(dd[0]))
# Partial full-band diagnostic (do not use unresolved late times)
from scipy.special import roots_legendre
def quadgrid(W,step,ng=4):
    a=np.linspace(m,W,int(np.ceil((W-m)/step))+1);u,v=roots_legendre(ng)
    x=np.sqrt(a[1]-m)*(u+1)/2
    w0=m+x*x;v0=v*np.sqrt(a[1]-m)*x
    w1=(a[2:,None]+a[1:-1,None])/2+(a[2:,None]-a[1:-1,None])/2*u
    v1=(a[2:,None]-a[1:-1,None])/2*v
    return np.r_[w0,w1.ravel()],np.r_[v0,v1.ravel()]
for N,step,W in [(16,.02,6),(24,.01,6),(36,.01,6)]:
    d=make_d(3,N);d0=d(0.);w,wt=quadgrid(W,step);k=np.sqrt(w*w-m*m)
    dd=np.array([d(z) for z in k]);g=k/(dd*dd+k*k)
    Z=2/np.pi*np.exp(1j*times[:,None]*w)@(wt*g*source(w))
    print('geometry',3,N,step,W,'nodes',len(w),'d0',d0,'rat',Z/predict(d0))
~~~

Context reference for FEM cusp scattering: Levitin & Strohmaier, https://doi.org/10.1093/IMRN/RNZ157; continuum resolvent/Eisenstein conventions: https://doi.org/10.1007/s00208-023-02671-1. Endpoint derivation above is explicit, no novelty claim.

RESUME HERE: threshold branch exponent is boundary-condition dependent and nonarithmetic controls reproduce it. Full causal q7 geometric response still unpaid; numerical next step, if required, construct frequency-adaptive interpolation of spectral density with resonance-aware sampling and weighted quadrature, not brute-force uniform oscillatory mesh. For physics-first discovery, do not continue generic decay curves absent new arithmetic discriminator; investigate whether a phase-sensitive local physical probe can distinguish modular common scattering phase from ordinary passive delays under continuous compact perturbations, coordinating with manager's common-phase lane to avoid overlap. P1 OPEN. No routine user notification.

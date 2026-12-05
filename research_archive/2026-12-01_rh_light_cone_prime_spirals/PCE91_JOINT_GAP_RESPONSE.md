# PCE91 — joint discrete and radiative threshold response, with a fixed contrast identity
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped mathematical model and locally executed checks; P1/G1 OPEN. Manager audit requested. Continuation of PCE90 exact commit 7486a7f6bc62e4870cdc59ddcc98f0f5355ba867 (fetched). Root AGENTS, state 91e1c96f, research log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD e38a22a8 (M95), CONE_ENERGY 66f5f61a and ARITHMETIC_SPECTRUM e3034a7c inspected. Board includes prior inverse-square and threshold work; searched its text for Poisson kernel / Lorentzian threshold / log-periodic response, no exact matches in that search. Prior PCE90 derives detuning ratio and local residue; PCE91 instead calculates the combined observable when both sides of the threshold contribute. Prior Cathedral CI summary 7b077ed4 at 17:37 reports PASS for ae5c2ca, not for this certificate. Full historical records and all auxiliary files not exhaustively reconciled. No old project, workflow, gate, schedule or board edits.

## Model and positive energy

Same passive reciprocal half-line wave as PCE90: r>=1, Dirichlet at 1, wave speed and distributed mass normalized to one, potential D-G(log r)/r² positive, point inertia eta>=0 at r0, exact exterior G=nu²+1/4, nu>0, beyond a finite radius b. Scaled time in core length/wave speed units; D and spectral variable lambda are squared angular frequencies. Energy is half integral of u_t²+u_r²+(D-G/r²)u² plus eta u_t(r0)²/2; conserved. Spectral measure mu of collocated force-to-displacement response has residues v_n(r0)² under mass normalization, and positive continuum density. For eta=0 point evaluation is a form functional, not necessarily a Hilbert vector; resolvent is still finite off spectrum and mu has integrable (1+lambda)^(-1) weight. Let epsilon=lambda-D. Assume non-nodal port at threshold. F_lambda solves left boundary F(1)=0,F'(1)=1 and point jump -eta lambda F(r0). At threshold exterior F_D=sqrt(r)(a r^(i nu)+conj(a) r^(-i nu)), R²=4|a|²; PCE90 gives C=2 F_D(r0)²/(nu² R²)>0 and discrete residues w_n=C d_n(1+O(d_n)), where d_n=D-lambda_n>0 and d_(n+1)/d_n -> q=exp(-2pi/nu). Logarithmic matching gives log d_n=constant-2pi n/nu+O(d_n). Define theta(y)=arg[-a/conj(a)*Gamma(1+i nu)/Gamma(1-i nu)]+2nu log2-nu log y, modulo 2pi. Then theta(d_n)=0 mod 2pi up to O(d_n).

## Continuum density with the same phase and coefficient

For epsilon=k²>0 outgoing h=sqrt(r) H^(1)_(i nu)(k r). Its small-k exterior coefficients in the r^(±i nu) log basis are h_+=exp(pi nu)(k/2)^(i nu)/(sinh(pi nu) Gamma(1+i nu)), h_- = -(k/2)^(-i nu)/(sinh(pi nu) Gamma(1-i nu)), with relative analytic power-series corrections O(k²) on bounded r. These follow from the Bessel identity H^(1)_(i nu)=(exp(pi nu)J_(i nu)-J_(-i nu))/sinh(pi nu) and convergent J series (DLMF 10.4, 10.2). W=F h'-F' h=2i nu(conj(a)h_+-a h_-)+O(k²) relative to the nonzero coefficient scale. Flux Im(conj(h)h')=nu(|h_+|²-|h_-|²) at leading order, or by exact outgoing asymptotics. Green diagonal -F h/W with jump at port included in F'; its imaginary part equals F(r0)² times outgoing flux/|W|² for real epsilon>0. Thus
 rho_+(y)=rho0 P_r(theta(y))+O(y),
 rho0=C nu/(2pi), r=exp(-pi nu), P_r(theta)=(1-r²)/(1-2r cos(theta)+r²).
No fitted scale or independent continuum phase. Mean density per unit squared frequency is exactly the coarse logarithmic average of the bound ladder, C/(2pi/nu). The continuum Fourier coefficients are suppressed by exp(-pi nu |m|) relative to the logarithmic delta comb.

## Joint physical response: finite spectral resolution

Define B(y)=(1/pi) Im G(D+i y)= (1/pi) integral y/(epsilon²+y²) mu(d epsilon), y>0. This is a Lorentzian-resolution measurement around the gap, including bound and radiative modes; no separate postselection. Equivalently the causal displacement impulse response sin(sqrt(A)t)/sqrt(A), with port evaluation and mass-normalized source, transformed at complex frequency omega=sqrt(D+i y) (Im omega>0), yields G. Hence B is measurable via exponentially windowed impulse spectroscopy, or convolution of measured spectral weight, not the unwindowed late-time decay. In physical units y is squared frequency, approximately 2 sqrt(D) times the frequency resolution near the gap.

Set L=2pi/nu and u=log(|epsilon|/y). For the negative side the leading expression is C/pi times sum over integer n of 1/(2 cosh((theta(y)-2pi n)/nu)). For the positive side it is rho0/pi times integral P_r(theta(y)-nu u)/(2 cosh u) du. The elementary Fourier integral of 1/(2 cosh u) at frequency m nu is pi/[2 cosh(pi m nu/2)]. This follows from beta substitution v=exp(2u). Poisson summation (absolute exponential convergence) gives negative side rho0/2 times Fourier series with coefficients sech(pi m nu/2), positive side rho0/2 with coefficients r^|m| sech(pi m nu/2). Their sum uses (1+exp(-2x))/(2 cosh x)=exp(-x), proving
 B(y)=rho0 P_s(theta(y))+o(1), s=exp(-pi nu/2).
Errors from fixed-away-from-gap spectrum are O(y) by resolvent integrability. In a fixed small gap neighborhood the O(d_n) relative residue and O(d_n) log-location errors and the O(epsilon) density error give O(y log(1/y)) with model-dependent constants, by summing the geometric ladder and integrating y epsilon/(epsilon²+y²). Extending asymptotic ladder to all integers and continuum model to all positive energies adds O(y) outside the neighborhood. There is no threshold atom: the exterior threshold solutions grow as sqrt(r) times log-periodic oscillations, not mass-square-integrable. At a node C=0 this leading expression vanishes and a higher-order analysis is needed.

Observable discriminator: after independently measuring nu from the restoring tail, port static solution and gap, sweep resolution y logarithmically, test normalized first Fourier coefficient s, and relative max/min ratio ((1+s)/(1-s))². No adjustable frequency or contrast once calibrated. For nu=3 as in PCE90, s=.00898329, so relative sinusoidal amplitude approximately 1.80%; continuum alone has first coefficient s²=.00008070. The bound ladder materially enhances the contrast, but a finite outer boundary, damping, noise, finite spectral resolution and deep isolated modes alter it. The prediction concerns a scaled resolution limit before finite-size cutoff, not a universal temporal arithmetic law. Different nu changes the period and contrast continuously. Ordinary undamped bound modes persist in the raw impulse; do not claim its full late-time asymptotic decays. No phi, zeta, prime input or fitted coefficients. Inverse-square tail is assumed and the underlying scale anomaly is known, not a claimed novel fundamental law.

## Executed experiment and controls

Local Python mpmath 40-digit exact Bessel Green function for pure inverse-square tail with three chosen parameter cases plus three seeded random port/inertia/nu cases. 144 Green evaluations (12 log-spaced resolutions per case, both real continuum and complex broadened response). Max relative discrepancy 2.55697236609e-8. 30 separate joint asymptotic sum/integral comparisons (81 ladder terms and log quadrature over [-40,40]) gave maximum relative error 6.39712929845e-18. The latter checks the asymptotic convolution identity independently of the exact Green calculation; not an independent laboratory or trajectory experiment. Three free-string point-load controls (nine evaluations) yielded resolution exponents .4998157,.4996867,.4988207. Three generic positive spectral power-law controls with exponential cutoff (nine quadratures) yielded exponents -.30000042,-.00000194,.29996853 for prescribed -.3,0,.3. These are spectral controls rather than independently realized power-law interaction Hamiltonians. Randomized cases are compact/parameter controls, not random spatial tail profiles. All assertions executed successfully; no CI execution for this new note claimed. Six inverse-square C values 1.77565495,2.04487543,.00942270767,2.51826005,.23493674,4.31906343; contrasts .33301844,.12976434,.00898329,.12824434,.12582400,.24217323. Material values selected by investigator without fitting. No actual lab data, no discretization error enclosure, no microscopic derivation of inverse-square profile. No RH conclusion.

Replay (Python):
~~~python
import mpmath as m
import numpy as np
m.mp.dps=40
rng=np.random.default_rng(911205)
def setup(nu,r,eta):
    D=nu**2+1.25; x=m.log(r); f=m.sin(nu*x)/nu; d=m.cos(nu*x)-D*eta*r*f
    R2=f*f+(d/nu)**2; C=2*r*f*f/(nu**2*R2)
    a=(f-1j*d/nu)*m.exp(-1j*nu*x)/2
    theta0=m.arg(-a/m.conj(a)*m.gamma(1+1j*nu)/m.gamma(1-1j*nu))+2*nu*m.log(2)
    return D,C,theta0

def green(nu,r,eta,z):
    D=nu**2+1.25; k=m.sqrt(z); v=1j*nu
    def J(v,r):return m.sqrt(r)*m.besselj(v,k*r)
    def dJ(v,r):return J(v,r)/(2*r)+m.sqrt(r)*k*(m.besselj(v-1,k*r)-m.besselj(v+1,k*r))/2
    F=J(-v,1)*J(v,r)-J(v,1)*J(-v,r)
    Fp=J(-v,1)*dJ(v,r)-J(v,1)*dJ(-v,r)-eta*(D+z)*F
    H=m.sqrt(r)*m.hankel1(v,k*r)
    Hp=H/(2*r)+m.sqrt(r)*k*(m.hankel1(v-1,k*r)-m.hankel1(v+1,k*r))/2
    return -F*H/(F*Hp-Fp*H)

def P(a,t):return (1-a*a)/(1-2*a*m.cos(t)+a*a)
maxerr=0; count=0; maxearly=0
cases=[(.7,2.,0.),(1.3,2.4,.2),(3.,float(np.e),.1)]+[(float(rng.uniform(.65,2.2)),float(rng.uniform(1.3,3)),float(rng.uniform(0,.4))) for _ in range(3)]
for nu,r,eta in cases:
    D,C,th=setup(nu,r,eta); base=C*nu/(2*m.pi); errors=[]
    for j in range(12):
        y=m.mpf('1e-9')*m.exp(-2*m.pi*j/(12*nu));t=th-nu*m.log(y)
        for broad in [False,True]:
            val=m.im(green(nu,r,eta,1j*y if broad else y))/m.pi
            pred=base*P(m.exp(-m.pi*nu/(2 if broad else 1)),t)
            err=float(abs(val/pred-1));errors.append(err);count+=1
            assert val>0 and err<3e-5,(nu,r,eta,y,broad,err)
    errs2=[]
    for h in range(5):
        y=m.mpf('1e-8')*m.exp(-2*m.pi*h/(5*nu));t=th-nu*m.log(y);L=2*m.pi/nu
        n0=int(m.nint(t/(2*m.pi))); disc=C/m.pi*sum(1/(2*m.cosh((t-2*m.pi*(n0+j))/nu)) for j in range(-40,41))
        cont=base/m.pi*m.quad(lambda u:P(m.exp(-m.pi*nu),t-nu*u)/(2*m.cosh(u)),list(range(-40,41,2)))
        pred=base*P(m.exp(-m.pi*nu/2),t)
        er=float(abs((disc+cont)/pred-1));errs2.append(er);assert er<1e-10
    maxerr=max(maxerr,max(errors));print('case',nu,r,eta,'C',float(C),'contrast',float(m.exp(-m.pi*nu/2)),'max Green err',max(errors),'max joint err',max(errs2),flush=True)
for eta in [0,.2,.4]:
    r=2.; D=2.; vals=[]
    for y in [1e-4,1e-6,1e-8]:
        z=1j*y;k=m.sqrt(z);F=m.sin(k*(r-1))/k;Fp=m.cos(k*(r-1))-eta*(D+z)*F
        G=-F/(1j*k*F-Fp); vals.append(float(m.im(G)/m.pi))
    slope=np.log(vals[-1]/vals[-2])/np.log(.01);print('free',eta,vals,'slope',slope,flush=True);assert abs(slope-.5)<.005
for a in [-.3,0,.3]:
    vals=[]
    for y in [1e-4,1e-6,1e-8]:
        v=m.quad(lambda u:m.exp(a*u-y*m.exp(u))/(2*m.cosh(u)),[-100,-20,0,20,100])*y**a/m.pi
        vals.append(float(v))
    slope=np.log(vals[-1]/vals[-2])/np.log(.01);print('power',a,vals,'slope',slope,flush=True);assert abs(slope-a)<.005
print('FINAL',count,maxerr,flush=True)
~~~

RESUME HERE: manager audit phase matching, log convolution and observable distinction. Next concrete step: derive finite-aperture scaling of the joint port contrast, or test independently evolving medium generating the tail without imposing inverse square, prioritizing the latter if manager has a distinct task. Do not repeat static ladder scans. This is a testable scoped extension of conventional scale-invariant scattering, not a fundamental discovery or broad decisive falsification; no routine notification. Prior research and schedules unchanged.

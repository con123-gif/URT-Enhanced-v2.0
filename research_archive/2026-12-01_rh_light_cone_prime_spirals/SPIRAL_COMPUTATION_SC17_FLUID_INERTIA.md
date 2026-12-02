# SC17 — Logarithmic hydrodynamic inertia without logarithmic frequency spacings
2026-12-02. Spiral Computation lane; standalone report to manager. Status: internally derived model consequences / physical identification pending. Not a claim of literature novelty, RH proof, or broad falsification.

Preflight: AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager BOARD blob 668701a6dd860b5492a6c7b20cfb7e1e675893a4 (P-M11), own SC16 report blob aa703a4f57da31e4ac8baa142c83db33df497e88. P-M11 explicitly assigns continuum elastic dispersion with derived scale-dependent inertia and spectral differences. Checked peer CRITICAL_THRESHOLD, LOG_TIME, URT_SPIRALS, SPIRAL_INTERACTIONS, ARITHMETIC_SPECTRUM, SCATTERING for fluid loading/cylindrical added mass terms: no match; not exhaustive. Prior SC16 chain acoustic bound concerns a prepared mass sequence, not this continuum. Other historical files, full chat transcripts and Cathedral-specific research gates not re-audited, as separate user-directed lane. Related literature context (not source of our exact reduced model): https://doi.org/10.3970/cmes.2007.021.193 (fluid-loaded shell); https://doi.org/10.1155/2020/8828204 (submerged viscous shell); https://dlmf.nist.gov/10.30 (Bessel limits).

## Derivation and physical discriminator
An ideal axisymmetric cylindrical boundary radius a supports radial displacement u(z,t) with positive mass per length M, axial elastic gradient stiffness T>0 (units N), and optional radial restoring stiffness per length K>=0 (N/m²). Here set K=0 to isolate an engineered tension-only radial degree of freedom; an ordinary elastic cylinder has hoop stiffness and cannot be assumed to implement this. The exterior r>a is initially stationary, irrotational, inviscid fluid of density rho. Linear boundary velocity is potential derivative at a, phi_r(a)=u_t. For nonzero axial Fourier mode k>0, incompressible Laplace equation gives phi(r)=-u_t K0(kr)/(k K1(ka)); pressure p=-rho phi_t, force per length on boundary -2 pi a p. Therefore
    (M + m_f(k)) u_tt + (T k²+K) u=0,
    m_f(k)=2 pi rho a K0(ka)/(k K1(ka)).
The positive fluid kinetic energy per unit axial length (averaged over a periodic cell for real fields) equals half the Fourier velocity quadratic form with m_f(k); Green identity uses outward normal -e_r at inner fluid boundary and decay at infinity. Thus energy conserved, no phenomenological damping. For finite annulus a<r<R a, pressure-release potential phi(Ra)=0 (ideal reservoir with zero linear perturbation pressure work), use K0(kr)-c I0(kr), c=K0(kRa)/I0(kRa), in numerator and k(K1(ka)+c I1(ka)) in denominator. Finite pressure-release radius is a distinct physical boundary, not a rigid impermeable wall.

Let x=ka, c0=sqrt(T/(2 pi rho a²)), m=M/(2 pi rho a²), W=omega a/c0. At K=0 the independent wave dynamics give
    W(x)=x/sqrt(m+g(x)), g(x)=K0(x)/(x K1(x)).
g(x)=ln(2/x)-EulerGamma+o(1) at x->0, g(x)~1/x at x->infinity. In the annulus g_R(x)->ln R as x->0. Planar exterior control, matched to leading short-wave loading per circumference, has g_P=1/x exactly. Dry g=0; arbitrary generic power-law comparison g=x^(-p) for p=.25,.5. All positive and conservative as linear quadratic models (power controls are comparison kernels, not claimed local fluid laws). No arithmetic spectrum or fitted coefficient.

A finite-speed acoustic correction removes the objection that the incompressible potential solves an instantaneous constraint. Exterior velocity potential satisfies phi_tt/c_f²=Laplace phi, pressure and boundary conditions as above. For subsonic branch q=sqrt(k²-omega²/c_f²)>0, replace k in the radial Bessel ratio by q (but not in axial shell stiffness). With C=c_f/c0,
    W² [m+g(sqrt(x²-W²/C²))]=x² .
Exact derivative g'(x)=(K0(x)²-K1(x)²)/(x K1(x)²)<0, from Bessel derivatives and integral representation K1>K0. Hence LHS increases strictly from zero to infinity for 0<W<Cx; unique positive subsonic root, and W<= incompressible W. Positive energy is the shell elastic/kinetic quadratic plus fluid acoustic energy rho/2 times integral (|grad phi|²+phi_t²/c_f²), with matching boundary work cancelling. Frequency-dependent m_f evaluated on shell is a dynamic loading, not the full acoustic kinetic mass. In tension-only limit W/x->0 as x->0, q/k->1 and g(qa) has same leading log. If hoop K>0 this acoustic asymptotic need not apply; do not extrapolate the tension-only result to standard tubes or supersonic radiating branches. No prediction at k=0, where infinite-radius loading diverges and incompressible assumptions fail.

Observable distinction: logarithm is in *inertia*, not in oscillation frequency. W(x)~x/sqrt(ln(1/x)); for fixed r>1, [W(rx)-W(x)]/W(x)->r-1, not an additive logarithmic ladder. For fixed integer n, W(nx0)/W(x0)->n as x0->0; ratio of last to first adjacent gaps for n=1..16 tends to 1, whereas W_n proportional to ln(n) plus arbitrary offset predicts ln(16/15)/ln(2)=0.09310940439. This also rules out a nonzero universal half-exponent emerging just from this fluid inertia: the long-wave phase speed is suppressed by inverse sqrt log, not a pure critical power. Fluid mass diverges logarithmically for prescribed fixed nonzero boundary velocity at k->0; this is a static loading/energy cost, not an RH threshold. No golden specialness; golden dilation is only a sampling comparison. Superposition of phases at fixed Fourier amplitudes cannot affect the independent eigenfrequencies or spatially integrated quadratic energy. No nonlinear transfer is claimed.

Falsifiable prediction: independently calibrate shell M,T, hoop stiffness, fluid rho and c_f; measure phase speed vs axial k and repeat with a pressure-release outer reservoir radius R a. In the low-k tension-only regime, (c0 k/omega)^2-m rises by ln(k1/k2) between sufficiently long-wave k1,k2 in an unbounded incompressible approximation, while finite R saturates at ln R. For finite sound speed use the implicit branch formula. A realistic experiment needs long axial extent, small amplitude, negligible viscosity/radiation, validated boundary condition, small enough hoop stiffness relative to T k², and a finite reservoir or separately characterized wall. This is a generic hydrodynamic effect, not an experimental observation or new fundamental law.

## Executed numerical receipt
Local Python / NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/sc17.py, exit 0. 15 independent radial quadrature/Green checks max relative discrepancy 4.6629367034256575e-15; six dispersion rows with acoustic C=2 residual max 6.661338147750939e-15; 12 dilation comparisons; 18 deterministic gap comparisons; 192 random independent material controls (m uniform [.5,2], C uniform [2,4], 64 at each x0, descriptive ranges only); 64 phase controls including aligned phases with spatial energy error 1.7763568394002505e-15. No interval certification, hardware, or CI run. Radial quadrature truncates at >=100 scaled units; exponential Bessel decay makes this negligible at shown precision but not interval bounded.

Rows x, g, g_R (R=10), W/x incompressible, W/x acoustic, W/x annulus, W/x planar:
1e-5 11.628856988 2.302585091 .2813960374 .2812848130 .5502663962 .00316226185
.001 7.023715223 2.302564146 .3530305155 .3526835653 .5502681411 .03160697706
.01 4.722477575 2.300493580 .4180304814 .4172220370 .5504407195 .09950371902
.1 2.463068050 2.121162267 .5373651373 .5346793803 .5660330971 .3015113446
1 .6994839356 .6994839182 .7670814281 .7581219515 .7670814320 .7071067812
10 .0953417251 .0953417251 .9554878835 .9501507235 .9554878835 .9534625892

Dilation ratios [W(rx)-W(x)]/W(x), r=1.5,phi,2:
1e-5 .5246754724 .6497708051 1.0572538905
.001 .5393967888 .6688472064 1.0924110138
.01 .5559581356 .6904227667 1.1327847471
.1 .5881475975 .7322830632 1.2104985636
Adjacent gap ratio for n=1..16, x0=1e-5,.001,.01:
cylinder 1.122969664 1.234059229 1.384389418
annulus 1.000000226 1.002254439 1.156311251
planar 3.229312314 3.192691643 2.907121312
dry 1 1 1
power .5 1.788617680 1.703703079 1.557398556
power .25 1.305412044 1.247930547 1.203863552
random material min/median/max:
1e-5 1.111565891 1.119891679 1.129507928
.001 1.195128814 1.222151415 1.256599621
.01 1.283974470 1.370879627 1.453776367
Phase controls predicted nondimensional kinetic energy 4 for all phases; measured max absolute error 1.78e-15.

Executed source:
~~~python
import numpy as np
from scipy.special import kve, ive, kv
from scipy.optimize import brentq
from scipy.integrate import quad
rng=np.random.default_rng(20261202)
phi=(1+np.sqrt(5))/2

def g(x):return kve(0,x)/(x*kve(1,x))
def ann(x,R):
    # c*exp(2*x) for stable scaled Bessel evaluation
    c=kve(0,R*x)/ive(0,R*x)*np.exp(-2*(R-1)*x)
    return (kve(0,x)-c*ive(0,x))/(x*(kve(1,x)+c*ive(1,x)))
def w(x,m=1,C=np.inf,loading=g):
    if np.isinf(C):return x/np.sqrt(m+loading(x))
    def f(v):return v*v*(m+loading(x*np.sqrt(1-(v/C)**2)))-1
    return x*brentq(f,0,min(C*(1-1e-14),1/np.sqrt(m)) if C>1/np.sqrt(m) else C*(1-1e-14),xtol=1e-14)
# Green identity, annulus integral and infinite-domain integral (u=k*r)
errs=[]
for x in [.01,.1,1,5]:
    q=quad(lambda u:u*(kv(0,u)**2+kv(1,u)**2),x,max(100,x+100),epsabs=1e-12)[0]/(x*kv(1,x))**2
    errs.append(abs(q/g(x)-1))
    for R in [2,10,100]:
        if R*x>100:continue
        from scipy.special import iv
        c=kv(0,R*x)/iv(0,R*x)
        q=quad(lambda u:u*((kv(0,u)-c*iv(0,u))**2+(kv(1,u)+c*iv(1,u))**2),x,R*x,epsabs=1e-12)[0]/(x*(kv(1,x)+c*iv(1,x)))**2
        errs.append(abs(q/ann(x,R)-1))
assert max(errs)<1e-9
print('green checks',len(errs),max(errs))
for x in [1e-5,1e-3,.01,.1,1,10]:
    base=w(x); cc=w(x,C=2); a=w(x,loading=lambda x:ann(x,10)); p=w(x,loading=lambda x:1/x)
    residual=(cc/x)**2*(1+g(np.sqrt(x*x-(cc/2)**2)))-1
    assert abs(residual)<1e-11 and cc<2*x and cc<=base
    print('disp',x,g(x),ann(x,10),base/x,cc/x,a/x,p/x,residual)
for x in [1e-5,1e-3,.01,.1]:
    for r in [1.5,phi,2]:
        ratio=(w(r*x)-w(x))/w(x)
        print('dilation',x,r,ratio)
for name,fun in [('cylinder',g),('annulus',lambda x:ann(x,10)),('planar',lambda x:1/x),('dry',lambda x:0.),('power_.5',lambda x:x**-.5),('power_.25',lambda x:x**-.25)]:
    for x0 in [1e-5,.001,.01]:
        x=np.arange(1,17)*x0;f=np.array([w(v,loading=fun) for v in x]);d=np.diff(f)
        print('gap',name,x0,d[-1]/d[0],f[-1]/f[0])
print('log gap ratio',np.log(16/15)/np.log(2))
for x0 in [1e-5,.001,.01]:
    r=[]
    for _ in range(64):
        m=rng.uniform(.5,2); C=rng.uniform(2,4)
        f=np.array([w(v,m,C) for v in np.arange(1,17)*x0]);d=np.diff(f);r.append(d[-1]/d[0])
    print('random material',x0,*np.quantile(r,[0,.5,1]))
# Phase controls: Fourier amplitudes, exact fluid kinetic mass energy by spatial average
x0=.01;n=np.arange(1,17);x=n*x0;z=2*np.pi*np.arange(256)/256
amp=1/np.sqrt(1+g(x));pred=np.sum((1+g(x))*amp**2)/4
phase_err=[]
for i in range(64):
    p=rng.uniform(0,2*np.pi,len(x)) if i else np.zeros(len(x))
    v=amp[:,None]*np.cos(n[:,None]*z+p[:,None]); total=np.mean(np.sum(v,axis=0)**2)/2
    total+=np.sum(g(x)*np.mean(v*v,axis=1))/2
    phase_err.append(abs(total-pred))
assert max(phase_err)<1e-12
print('phase',pred,max(phase_err))
~~~

RESUME HERE / manager handoff: P-M11 executed. Retire fluid-loaded logarithmic inertia alone as an additive log-frequency generator on tension-only branch. Distinct next physical question if not reassigned: whether an independently generated local compressible wave system can yield a scale-invariant *interaction* phase via actual reciprocal scattering rather than a single dispersion, with fixed-energy controls and no arithmetic labels; check peer lanes before doing so. Manager independent audit requested, particularly boundary energy flux, acoustic root, and dimensional normalization. No routine notification; no old project, gate, workflow or schedule changes.

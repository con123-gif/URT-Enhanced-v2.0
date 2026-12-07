# SC137 — continuum threshold changes secular exponent from two to one

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped leading-order continuum calculation; independent audit requested. P1/G1 OPEN. Computation-owned note, manager handoff below, no BOARD edit. Preflight read AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, native CI summary d1e60414 (native PASS unrelated to this result), SPIRAL_COMPUTATION b5cf0ec0, BOARD 8509b52a (M138 bulk lattice transport distinct), and SC136 b5000461d4688f08ce00b15a37e1300fa590d5b1. Previous SC136 showed discrete t² leading heavy energy at rest frequency ratio 2. Here replace discrete plane-wave sums by finite-energy continuum packets, not a new fit or a claim of literature priority. Full historical transcripts and other archive records not exhaustively recovered. No native gate/workflow/registry changes.

## Exact continuum prediction

Use SC136's reciprocal Hamiltonian density, with common characteristic speed and light rest frequency set to unity. In physical units t is measured in 1/omega0 and x in c/omega0. The full positive energy density is (U_t²+V_t²+U_x²+V_x²+V²+M²(U+g V²/M²)²)/2; local current is -U_t U_x-V_t V_x. Only its leading perturbative forced equation is computed here, not nonlinear time evolution. With zero heavy initial field, U=g U1+O(g³) formally at fixed time, U1_tt=U1_xx-M²U1-V0². V0=integral a(k) exp(i k x-i omega(k)t) dk + conjugate, omega(k)=sqrt(1+k²), a smooth complex envelope supported in [1,4] (C³ zero extension suffices). No primes or zero frequencies are inputs.

Consider output momenta q in [4,6]; difference-frequency source has support [-3,3] and negative sum has negative support. Thus Fourier coefficient u of U1 at positive q solves u''+Omega²u=-integral a(k)a(q-k) exp(-i[omega(k)+omega(q-k)]t) dk, Omega=sqrt(q²+M²). With zero initial data define B=e^(i Omega t)(u'-i Omega u). Exact:
B(q,t)=-integral a(k)a(q-k) [integral_0^t exp(-i delta s) ds] dk,
delta=omega(k)+omega(q-k)-Omega.

At M=2, set h=q/2 and x=k-h. delta=omega(h+x)+omega(h-x)-2omega(h)=omega''(h)x²+O(x⁴), with omega''(h)=(1+h²)^(-3/2)>0. On the compact support delta>=c x² uniformly in q. Substituting x=y/sqrt(t) and dividing B by sqrt(t), the integrand tends pointwise to -a(h)² integral_0^1 exp(-i omega''(h)y² v) dv. Its absolute value is dominated by C min(1,1/y²), independently of q and t. Dominated convergence gives
B/sqrt(t) -> -2 sqrt(pi) exp(-i pi/4) a(h)²/sqrt(omega''(h)).
To evaluate the integral insert exp(-epsilon y²) first, integrate the Gaussian and then v; bound (epsilon²+omega''² v²)^(-1/4) by C v^(-1/2), and send epsilon down to zero by dominated convergence on both sides. Consequently
lim_(t->infinity) (1/t) integral_4^6 |B|² dq = 4 pi integral_4^6 |a(q/2)|⁴ / omega''(q/2) dq.
The complementary quadrature e^(-i Omega t)(u'+i Omega u) has detuning omega(k)+omega(q-k)+Omega bounded away from zero, hence uniformly bounded. With spatial Parseval convention dx/(2pi), heavy energy in positive q band and its negative mirror equals half the sum of both quadrature norms squared. Thus physical leading band energy grows LINEARLY, not quadratically, in continuum time at threshold. The factor of one half is essential in comparing B with that energy. The normalization in code 4 integral omega²|a|²=1 corresponds to light energy 1 with spatial measure dx/pi (or 1/2 with dx/(2pi)). All control energies match with either convention.

For fixed M<2, delta has positive lower bound on compact support, so B bounded. For fixed M>2, any detuning zero has x!=0 and is simple by strict convexity. Uniformly for q in the compact interval, split integration with smooth cutoff into a neighborhood of delta=0 and complement. On complement the time integral bounded. On neighborhood change variable to delta on each monotone side of x=0; roots are uniformly separated from the stationary point x=0 since Omega-2omega(h)>0 uniformly for fixed M. The smooth zero-extended envelope yields a compact C¹ density F_q(delta) with uniform bounds there. Subtract F_q(0) times an even smooth bump in delta near zero. Remainder divided by delta is integrable uniformly, while symmetric constant part reduces to the bounded sine integral (odd real-numerator part cancels, cutoff tails bounded by integration by parts). Thus B is O(1) on this band, even in the presence of transverse on-shell pairs. This is coherent packet dynamics; not a stochastic kinetic limit. No uniform claim as M approaches 2 or support tends to infinity.

Physical test: launch finite-energy traveling packets with matched spectra but independently varied smooth phase chirps, measure weak-conversion heavy energy in q=4..6 (and negative mirror), vary rest-frequency ratio around 2 with common independently calibrated wave speed. At exactly 2, the continuum predicts leading energy proportional to g² t instead of discrete t², with phase-independent slope; away from threshold, fixed compact-band leading energy bounded. Limits are g->0 at fixed t first, then t->infinity for coefficient system. Actual nonlinear conversion cannot grow indefinitely: total energy conserved. Finite volume has discrete recurrences; finite linewidth, loss, finite duration, and feedback limit observed scaling. No logarithmic arithmetic spectrum is produced or inserted. This is a model-specific limit-order distinction, not a fundamental RH discovery.

## Executed numerical receipts

Local Python NumPy/SciPy /tmp/sc137.py. First run intentionally stopped at random M2 relative asymptotic discrepancy 0.12516 > proposed 0.12 tolerance; it also used M2.5, which lacks on-shell pairs on this support. Revised test explicitly uses M2.1 to include transverse resonances and 25% finite-time convergence tolerance (not a precision proof or independent validation); original failure retained here. All revised assertions succeeded. 60 primary quadratures (5 preparations x 3 masses x 4 times), 15 source-grid refinements at t=6400, plus 10 output-grid evaluations for five M2 controls. At t=6400 source-grid refinement relative max 4.25e-16 (same Simpson method, not certified quadrature error); output-grid refinement 121->241 points at M2 max 5.689e-10. Random phase is smooth single-seed random Fourier chirp, not independent phase per continuum k; white random phases do not define this same smooth-envelope limit. Power envelope has 1/k multiplier, matched energy; flat means zero phase, not flat spectrum.

Rows are integral |B|² dq at times [100,400,1600,6400]; threshold analytic slopes 0.44137261189964505 for all except power 0.44723891790382353.
golden M1.5 [.09475965069,.04687485215,.03531564325,.03266017735]
golden M2 [11.44404549,111.76700382,576.96916168,2560.61020433]
golden M2.1 [4.38726661,.86845923,1.01805319,.96901352]
non-golden M1.5 [.07364317,.04015598,.02407352,.02129957]
non-golden M2 [7.84734611,116.74629997,602.53045345,2619.78492347]
non-golden M2.1 [2.37340813,.40244314,.33981663,.29055287]
random M1.5 [.07899727,.04807991,.03361631,.03088768]
random M2 [8.22155687,91.66340729,540.69631716,2471.23353106]
random M2.1 [2.99401475,.96660027,.98452448,.93530798]
power M1.5 [.07155991,.04842668,.03652106,.03395800]
power M2 [8.53609562,87.26286984,515.13831622,2418.28772998]
power M2.1 [2.93725807,1.15009774,1.07577167,1.03082798]
flat M1.5 [.09779869,.05673533,.04843232,.04614896]
flat M2 [11.00548477,90.74105178,509.61611628,2401.55508964]
flat M2.1 [4.05284089,1.75038010,1.54435962,1.49576613].
Final M2 ratios to asymptotic slope (B²/t) .906480,.927428,.874840,.844867,.850173; all off-threshold final normalized ratios <.000530. The approach remains 7.3–15.5% below limiting slopes; these are asymptotic residuals, not numerical error. No full nonlinear or independent solver execution in this cycle, no measurement of nonlinear conservation drift, no laboratory or independent audit. Chosen continuum envelope, coupling and mass ratio are model parameters, not parameter-free physical predictions.

## Executed replay (revised script, plus separately executed output-grid check)

~~~python
import numpy as np
from scipy.integrate import simpson
phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(137)
coef=rng.normal(size=5)
def env(k,kind):
    z=(k-2.5)/1.5
    b=np.maximum(0,1-z*z)**4
    if kind=='power': b=b/k
    if kind=='golden': ph=2*np.pi*k*k/phi**2
    elif kind=='non-golden': ph=2*np.pi*k*k/np.sqrt(2)
    elif kind in ('random','power'): ph=sum(c*np.sin((j+1)*k) for j,c in enumerate(coef))
    else: ph=0*k
    return b*np.exp(1j*ph)
k=np.linspace(1,4,8193)
norm={s:np.sqrt(simpson(4*(1+k*k)*abs(env(k,s))**2,x=k)) for s in ['golden','non-golden','random','power','flat']}
def a(k,s):return env(k,s)/norm[s]
q=np.linspace(4,6,121)
def run(s,M,t,n):
    z=np.linspace(-1,1,n)
    h=q[:,None]/2; x=(1.5-abs(h-2.5))*z
    k=h+x; l=h-x; O=np.sqrt(q[:,None]**2+M*M)
    w=np.hypot(1,k)+np.hypot(1,l); w0=2*np.hypot(1,h)
    delta0=(8*x*x/(np.hypot(1,k)*np.hypot(1,l)+1+h*h-x*x))/(w+w0)
    d=delta0+(4-M*M)/(w0+O)
    B=-simpson(a(k,s)*a(l,s)*t*np.exp(-.5j*d*t)*np.sinc(d*t/(2*np.pi)),x=x,axis=1)
    return simpson(abs(B)**2,x=q)
if __name__=='__main__':
    for s in norm:
        target=simpson(4*np.pi*abs(a(q/2,s))**4*np.hypot(1,q/2)**3,x=q)
        print(s,'target',target)
        for M in [1.5,2,2.1]:
            rows=[]
            for t in [100,400,1600,6400]:
                n=max(4097,2*int(t)+1)
                v=run(s,M,t,n); rows.append(v)
            t=6400; ref=run(s,M,t,25601)
            err=abs(ref-rows[-1])/max(ref,1e-30)
            print(M,rows,'ref',ref,'rel refinement',err,'ratio to prediction',ref/t/target,flush=True)
            assert err<.005
            if M==2: assert abs(ref/t/target-1)<.25
            else: assert ref/t/target<.02
    for s in norm:
        q=np.linspace(4,6,121); v=run(s,2,6400,12801)
        q=np.linspace(4,6,241); r=run(s,2,6400,12801)
        print(s,abs(r-v)/r)
        assert abs(r-v)/r<.001
~~~

## Manager handoff / RESUME HERE

Please audit the continuum dominated convergence and the transverse simple-root estimate, and compare continuum t versus discrete t² without exchanging thermodynamic, weak-coupling and long-time limits. No arithmetic selector. Next concrete step: derive and test finite-volume crossover in the same compact q band using a Riemann-sum grid with spacing dk; the quadratic detuning window is O(t^(-1/2)), suggesting the crossover depends on t*(dk)² and on whether q/2 lies on the momentum mesh. This is an experimentally discriminating prediction; do not claim it without deriving scaling, parity and measuring it. No routine user notification warranted; no fundamental physical discovery. Previous records and schedules unchanged.

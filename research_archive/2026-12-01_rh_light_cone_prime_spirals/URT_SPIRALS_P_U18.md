# P-U18 — reciprocal nonlinear exchange and interfering resonance pathways (2026-12-02 UTC)

P1 OPEN. URT Spiral Structure lane. Scoped reduced-model analysis and executed controls: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. No user notification warranted. Read AGENTS.md, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md (4111064a9d48a870bf6a8e93236e91cbd2284d9c, M20), U17 source at fd9042311ae78b5c62573f1714bdff3632cb0103. U17 establishes separated equilibria with separately conserved adiabatic actions; this cycle follows its explicit nonlinear exchange handoff. Earlier U9 already investigated nonlocal relative orbital motion; no repeat. Full historical transcripts, unrelated Cathedral research records, and prior U9 raw data not reread. Separate RH-as-physics research; no changes to existing gates, workflows or manager board.

## Physical hypothesis and discriminator

Can autonomous conservative nonlinear wave-mode exchange fix the independently prepared occupations in U17, thereby selecting a universal geometry? Test a symmetric two-mode resonator (or Galerkin-inspired oscillator pair, not a derived full string/attachment model). Reflection about the midpoint makes the first string mode even and the second odd. Thus q2 -> -q2 symmetry prohibits a cubic potential q1^2 q2 and, more generally, the leading resonant 2:1 amplitude monomial a1^2 conjugate(a2). Under resonance, any monomial with nonzero phase charge obeys 1*delta1+2*delta2=0, so reflection requires delta2 even. The first symmetry-allowed resonant exchange monomial is a1^4 conjugate(a2)^2 (degree six); quartic nonresonant terms can generate it at second perturbative order. No symmetry assertion about asymmetric geometries or modes outside this two-mode truncation.

Normalize mass and the first angular frequency to one, coordinates by a fixed displacement scale Q, time by inverse physical first angular frequency, energy by mass*Q^2*omega1^2. For positive dimensionless k and l (zero allowed), b>0:
 H=(p1^2+p2^2+q1^2+b q2^2)/2 + k q1^2 q2^2 + l q1^4 q2^2.
The Hamiltonian is positive and coercive; energy is exactly conserved. q2=p2=0 is exactly invariant, with q1=A cos(t) for turning-point launch. This is not an externally driven pump: linearization about an exact periodic solution of the reciprocal equations gives
 y''+[b+k A^2+(3/4)l A^4+(k A^2+l A^4)cos(2t)+(l A^4/4)cos(4t)]y=0.
The two pathways (direct fourth harmonic and repeated second harmonic) interfere in the second parametric resonance near b=4.

Put e=A^2; use the self-adjoint pi-periodic Hill operator -d^2/dt^2 minus the modulation including its constant part, spectral parameter b. At e=0 the eigenvalue 4 is isolated and double, with Fourier basis exp(+/-2it). Bounded analytic perturbation justifies reduction to that eigenspace with O(e^3) error for fixed k,l. Subtract the constant shift -k e-3l e^2/4. The e-order off-diagonal and diagonal vanish within the pair. At second order, the cos(2t) term couples either basis vector to the zero-frequency state (denominator +4) and its same-sign next harmonic (denominator -12). The diagonal shift is k^2 e^2/4*(1/4-1/12)=k^2 e^2/24. The off-diagonal repeated pathway goes through the zero-frequency state only: +k^2 e^2/16. Direct cos(4t) supplies -l e^2/8. Thus the center and half-width in b of the two periodic band edges are
 C=4-k A^2+(k^2/24-3l/4)A^4+O(A^6),
 W=|k^2/16-l/8| A^4+O(A^6).
The adjacent split periodic eigenvalues delimit the local instability gap (standard real periodic Hill/Floquet spectral theory; if gap closed the endpoints coincide). The pure quartic case agrees with the standard Mathieu second-gap expansion, DLMF https://dlmf.nist.gov/28.6. At the true center the leading growth exponent is W/4 for nonzero leading width, by coupling the two nearly resonant running waves with unperturbed slopes +/-4 in the small Bloch exponent; this leading-order comparison is not used as a proof of the much smaller residual growth in the cancellation case.

**Discriminator:** at l=k^2/2 the order-A^4 instability width cancels, even though both nonlinear elastic coefficients are positive and the bare resonant frequencies are unchanged. Remaining gap is O(A^6) or smaller (not claimed exactly closed). For fixed positive k, bare b=4 misses this narrow gap at sufficiently small A because the center shifts by O(A^2); for k=0,l>0 its leading shift -3l A^4/4 exceeds its width l A^4/8. The golden ratio is neither a selected frequency nor in this second-resonance neighborhood. No fitted constants: k,l are independently specified material controls and cancellation relation is a prediction, not an assumption about nature. Measure width in squared frequency ratio by varying stiffness at fixed independently calibrated first-mode turning amplitude, then compare slope under amplitude halving (generic A^4 vs suppressed A^6). For a fixed physical oscillator frequency omega1, multiply growth exponent by omega1 and convert squared frequency detuning by omega1^2. Finite damping, other modes, asymmetric coupling, nonlinear self-terms, and slow moving-junction feedback can alter this result. No laboratory measurement.

Exact pure-mode invariance precludes universal spontaneous excitation from *all* preparations in this model, even inside an unstable tongue. A small symmetry-breaking seed may grow, and the full reciprocal pump then depletes/detunes. No attractor or preparation-independent modal population is demonstrated. Positive energy conservation alone cannot resolve U17's action selection. This is an ordinary resonance mechanism and not a new physical law or a proof/disproof of RH. No prime/zero/golden amplitudes used in main dynamics, no two-spiral match claimed.

## Executed local results

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 20 amplitude/material pairs at two Fourier truncations (n=-8..8 and -12..12), one independent time-domain monodromy each; 12 seeded random material controls with center, bare 2, and golden-frequency monodromy; 12 reciprocal nonlinear time integrations (3 materials x 2 seeds x 2 tolerances). Full model at held coordinates, not full moving string. Fourier max absolute cutoff difference 5.951e-14, monodromy determinant error for baseline 1.583e-13, max absolute deviation of center growth from measured width/4 on baseline 1.420e-7. No rigorous numerical error bounds inferred from agreement.

Halfwidth divided by A^4 for amplitudes (.4,.2,.1,.05):
 (k,l)=(0,1): .123397751,.124899991,.124993750,.124999614 (limit .125)
 (1,0): .062455620,.062497222,.062499826,.062499988 (limit .0625)
 (1,.25): .036322082,.032504776,.031562802,.031328145 (limit .03125)
 (1,.5): .010391386,.002524883,.000626561,.000156349 (limit 0)
 (1,1): .040860920,.057397241,.061243576,.062187097 (limit .0625).
At cancellation, width/A^6 therefore approx .06495,.06312,.06266,.06254: numerical evidence of sixth-power residual, not an exact coefficient derivation. At A=.1 the center growth rate for cancellation was 1.5664e-8 versus 1.5625e-6 for pure quartic, about 100-fold reduction; both centered separately. Tiny rates close to floating-point/ODE error require caution. At A=.05 cancellation growth 2.443e-10. Random controls' measured width/A^4 ranged .0050719 to .1522140; max absolute deviation from leading formula <.004, bare 2 and golden frequency growth numerically zero to <1e-8. Controls do not imply statistical universality.

Full nonlinear at A=.7, b set at its individually measured linear gap center (a deliberate tuning control, not autonomous frequency selection), initial q2=0 or 1e-4, both momenta zero. For tighter rtol=1e-10, time horizons 1515.8168,2674.4096,4871.0654 for (0,1),(1,0),(1,.5). Pure mode remained exactly unexcited in all six runs. Seeded peak second-mode bare-energy fraction .0673844694,.0313691429,.0132466717 respectively; loose-tolerance values .0673844353,.0313690176,.0132465944. These are sampled peak fractions on fixed finite horizons, not asymptotic populations or optimal transfer. Refined max total relative energy drift 1.282e-8 across all six refined runs (seeded max 6.537e-10); lower-accuracy max 2.291e-6. Detuning and initial preparation still matter.

## Reproduction (local executed Python, formatting only)

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from math import pi, comb

def edges(A,k,l,N):
    n=np.arange(-N,N+1); d=n[:,None]-n[None,:]
    H=np.diag(4.*n*n)-(k*A*A+3*l*A**4/4)*np.eye(len(n))
    H-= (k*A*A/2+l*A**4/2)*(abs(d)==1)+(l*A**4/8)*(abs(d)==2)
    return eigh(H,eigvals_only=True,subset_by_index=[1,2])
def predict(A,k,l):
    c=4-k*A*A+A**4*(k*k/24-3*l/4)
    w=A**4*abs(k*k/16-l/8)
    return c,w
def floquet(A,k,l,b,rtol=2e-12):
    def rhs(t,y):
        f=b+2*k*A*A*np.cos(t)**2+2*l*A**4*np.cos(t)**4
        return (np.array([[0,1],[-f,0]])@y.reshape(2,2)).ravel()
    sol=solve_ivp(rhs,[0,pi],np.eye(2).ravel(),method='DOP853',rtol=rtol,atol=rtol*.03)
    assert sol.success
    M=sol.y[:,-1].reshape(2,2); det=np.linalg.det(M)
    mu=np.log(max(abs(np.linalg.eigvals(M))))/pi
    return mu,abs(det-1)
print('amp k lambda center_error/A^4 width/A^4 pred_width/A^4 cutoffdiff growth growth_prediction deterror')
maxcut=0; maxdet=0; maxgrowerr=0
for k,l in [(0,1),(1,0),(1,.25),(1,.5),(1,1)]:
    for A in [.4,.2,.1,.05]:
        lo,hi=edges(A,k,l,12); c=(lo+hi)/2; w=(hi-lo)/2; cp,wp=predict(A,k,l)
        cut=max(abs(edges(A,k,l,8)-[lo,hi])); mu,de=floquet(A,k,l,c)
        maxcut=max(maxcut,cut);maxdet=max(maxdet,de)
        maxgrowerr=max(maxgrowerr,abs(mu-w/4))
        print(A,k,l,(c-cp)/A**4,w/A**4,wp/A**4,cut,mu,w/4,de)
        if wp>0 and A<=.1: assert abs(w/wp-1)<.05
        if k==1 and l==.5 and A<=.1: assert w/A**4<.002
        assert cut<1e-10 and de<1e-9
print('seeded controls: k lambda, measured and predicted halfwidth/A^4, growth at center / at bare 2 / at golden ratio')
rng=np.random.default_rng(20261202)
for i in range(12):
    k,l=rng.uniform(.1,1.5,2);A=.1
    lo,hi=edges(A,k,l,12);c=(lo+hi)/2;w=(hi-lo)/2;_,wp=predict(A,k,l)
    center,de=floquet(A,k,l,c);bare,_=floquet(A,k,l,4);gold,_=floquet(A,k,l,((1+np.sqrt(5))/2)**2)
    print(k,l,w/A**4,wp/A**4,center,bare,gold)
    assert abs(w-wp)/A**4<.004 and bare<1e-8 and gold<1e-8
print('max cutoff diff, max determinant error, max |growth-width/4|',maxcut,maxdet,maxgrowerr)
print('full nonlinear dynamics: k,l, initial seed, t_end, max mode2 bare-energy fraction, relative energy drift')
for k,l in [(0,1),(1,0),(1,.5)]:
    A=.7; lo,hi=edges(A,k,l,12);c=(lo+hi)/2;mu,_=floquet(A,k,l,c)
    for seed in [0.,1e-4]:
        for rt in [1e-8,1e-10]:
            def rhs(t,y):
                x,z,p,q=y
                return [p,q,-x-2*k*x*z*z-4*l*x**3*z*z,-(c+2*k*x*x+2*l*x**4)*z]
            def energy(y):
                x,z,p,q=y
                return (p*p+q*q+x*x+c*z*z)/2+k*x*x*z*z+l*x**4*z*z
            T=min(6000,10/max(mu,1e-6)); y0=[A,seed,0,0]
            sol=solve_ivp(rhs,[0,T],y0,method='DOP853',rtol=rt,atol=rt*.01,t_eval=np.linspace(0,T,6001))
            assert sol.success
            E=energy(sol.y); frac=(sol.y[3]**2+c*sol.y[1]**2)/(2*E[0]); drift=max(abs(E/E[0]-1))
            print(k,l,seed,T,max(frac),drift,rt)
            assert drift<1e-4
            if seed==0: assert max(frac)==0
~~~

## Manager handoff / resume here

U18 demonstrates destructive interference between two nonlinear frequency-conversion pathways in a positive reciprocal energy model. The scaling is material dependent and can be suppressed by a derived relation; no intrinsic arithmetic spectrum or action selection. Do not present this as golden/RH spiral generation. Independent audit: check second-order denominators/signs and distinguish instability of exact periodic solution from nonlinear mode population. Next cycle: connect to independently derived spatial mode-overlap coefficients of a symmetric nonlinear string, including self-detuning and at least a third physical mode; determine whether cancellation or resonance persists without separately tuning b, and use an asymmetric spatial control. Retire if preparation dependence remains and pivot to independently generated multiple propagation loops rather than more generic oscillator sweeps. P1 stays OPEN.

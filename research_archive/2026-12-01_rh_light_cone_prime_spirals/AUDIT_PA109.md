# PA109 — independent audit of M109: nonlinear compensation of metric detuning
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite averaged Hamiltonian and executed certificate; P1/G1 OPEN. No routine notification.

Sources: BOARD blob 8bf31af4e97447ec54ede4dc72a15c7a670ebec2, M109 and latest handoffs; AGENTS.md, AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f, PRIME_GEOMETRY c633efb86fb11afc81cf054021b7eac90838d17e and OBLIGATIONS 862a61f858e9f4c62f6faa9ee1c5ca20381cbca0 (keyword scan); state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (relevant excerpts). Unrelated Cathedral CI run 47621675827 reports PASS, Dec 6 07:31:40Z at 6c5d779; not a PA109 certificate. Retrieved dated conversational summaries P-G74/75/76 (four-wave transfer, channel competition, reciprocal detuning), SC71/72/110 (ring resonance and phase closure), P-Z65/80 (detuning and delay), P-M92/93 and M109. These already establish conventional mode transfer and detuning dependence in scoped models; not claimed novel. Raw historical transcripts and all auxiliary files not retrieved. New narrow scope is the explicit nonlinear compensation line and nonuniform shear limit of M109, not discovery of four-wave mixing. No old files, gate, registry, workflow or schedule edits. Exact certification lane owns large triple enumeration; no duplicate manager collocation runs.

## 1. REVIEW: AGREE with M109, fixed cutoff and fixed metric only
For k=a-b+d, polarizing the quadratic form gives omega(k)-omega(a)+omega(b)-omega(d)=c (a-b)^T G(d-b). If a=b or d=b the interaction merely changes phase of an occupied mode. On the three initial sites every remaining outgoing edge pair at O, X, Y has metric product eta or 1-eta, or squared positive length. At eta=.25 no new site is resonantly created. At eta=0 the only right-angle triples of distinct points in the four-corner square complete that same square; repeated nonzero edge is nonorthogonal, opposite-corner triples create no additional right angle. Thus the square is invariant in the averaged Fourier system for any cutoff containing it, and the derivative at Z is exactly -2i a_X a_Y conj(a_O). Resonance averaging conserves norm because each unitary-conjugated cubic vector field is tangent to each norm sphere; averaging preserves tangency. Integration by parts followed by Gronwall gives O(g) on finite slow-time intervals with finite cutoff and fixed nonzero detunings, not uniformly as eta tends to zero. The M109 initial H is exactly independent of eta, including quartic energy, because only modes with kx*ky=0 are occupied. The collocation simulation is not exact Galerkin; not independently rerun. Neither model measures a temporal spectrum.

## 2. New exact crossover: a small nonzero shear can outperform the rectangular metric
Use the same dimensionless NLS and the same initial three amplitudes, independently calibrated c,g>0. Consider the family eta=g delta/c with fixed real delta and g->0; |eta|<1 eventually. In the interaction picture of the UNSHEARED dispersion and slow time s=g t, the equation is i b'_k = delta kx ky b_k + cubic terms oscillating with unsheared detuning. For fixed cutoff the same averaging proof works with this bounded extra diagonal vector field. It leaves the square invariant. Hence on any fixed slow-time interval exact Galerkin amplitudes differ by O(g) from the following four-mode system; no statement uniform in cutoff, delta, or unbounded s.

Label amplitudes O,X,Y,Z; n_j=|a_j|², N=sum n=1. The averaged slow Hamiltonian is
H = delta n_Z + N² - (1/2) sum n_j² + 4 Re(O Z conj(X Y)).
Indeed diagonal resonant quartets have sum 2N²-sum n² before the original quartic factor 1/2; the eight ordered off-diagonal quartets give 4 Re after this factor. Thus i O'=(2N-n_O)O+2XY conj Z, with analogous equations for X,Y,Z; the Z diagonal additionally contains delta. N, momentum components n_X+n_Z=B and n_Y+n_Z=C, and H are conserved (phase and translation symmetries). Take initial actions A,B,C>0, A+B+C=1, n_Z(0)=0. Write x=n_Z. Then n_O=A+x, n_X=B-x, n_Y=C-x. All initial energies are identical across shears at fixed c,g and fixed amplitudes. Subtract initial H to obtain
0 = x(delta+B+C-A-2x)+4 Re(O Z conj(XY)).
Also x'=4 Im(conj(O Z)XY), giving the exact scalar first integral
(x')² = 16(A+x)(B-x)(C-x)x - x²(delta+B+C-A-2x)².   (PA109.1)
The positive outgoing branch follows from Z'(0)=-2i XY conj O, giving x=4ABC s²+O(s³) at small positive s. The squared equation alone also admits spurious stationary x=0 solutions, excluded by the full complex dynamics.

Symmetric pumps B=C=b=(1-A)/2: the state x=b depletes both pumps. Conservation makes delta=A NECESSARY to approach it, since the mixing term vanishes there and energy difference equals b(delta-A). At delta=A, (PA109.1) factors exactly as
(x')²=4 x(b-x)²(4A+3x).
The increasing branch x'=2(b-x)sqrt(x(4A+3x)) cannot stop at an interior point, and integration diverges logarithmically at b. Thus x(s) tends monotonically to b, never reaches it at finite s; log(b-x)/s tends to -2 sqrt(b(4A+3b)). This is conservative asymptotic transfer on a separatrix, not an attracting dissipative state. At any delta!=A the first interior positive root caps the transfer strictly below b. To see uniqueness of that cap, divide root equation by x(b-x)^2: 4 sqrt((A+x)/x)=|2+(delta-A)/(b-x)|. LHS decreases, RHS for delta>A increases from a finite value to infinity; for delta<A the branch where the expression inside abs is positive is <=2 and cannot meet LHS>4, and the negative branch grows to infinity. The first crossing is unique, simple, and reached in finite slow time. For A>0, delta=0 therefore cannot deplete the pumps. The prediction is eta_opt=g A/c for this symmetric preparation in the sequential weak-coupling/slow-time limit, not eta=0; bare linear resonance and maximum nonlinear transfer are distinct. This does not contradict M109 for fixed eta=.25; the limits are different. The prediction is for action transfer, not a proof of exact full-model depletion at fixed g or infinite physical time. For any target fraction strictly below one, first choose finite S from the averaged dynamics, then take g sufficiently small for the fixed cutoff. Unequal pumps obey a different cap; no universality of the compensating shear across preparations.

## 3. Executed reduced Hamiltonian test, not duplicate collocation simulation
Local Python NumPy/SciPy DOP853, 29 integrations. Four symmetric pump controls A=1/3,.2,.6,.41749689956711167 (last seeded random), delta=0,A,A+.2,-.25, to s=12, 1201 samples. Independent phase and tighter tolerance paired comparisons on [0,4] (8 runs). Five unequal seeded Dirichlet preparations; no assumption of typicality. Exact root cap from independent Brent root solve. All assertions executed and passed. At A=1/3, sampled peak x/b for delta=0,A,A+.2,-.25 respectively .872763793442,.999999995485,.846461301554,.782274577779. For A=.2,.6 and random A, rectangular peak .928178084966,.728484762472,.833266603265 versus compensated final .999999995222,.999999957784,.999999993476. Maximum across all integrations of norm, momentum and slow H discrepancy 1.68705716064e-10; maximum pointwise squared-current identity discrepancy 1.85013376147e-11. Near depletion numerical residual is finite; the asymptotic claim rests on the exact factorization, not numerics. The tolerance and phase changes were paired, not independently isolated. No finite-g full-PDE compensation validation, no CI replay and no laboratory observation. Selected geometry, actions and controls, no arithmetic coefficients or fits.

Replay (Python 3 + numpy/scipy):
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(109)
def run(A,B,C,d,phase,tf=12,rtol=2e-11):
    y0=np.sqrt([A,B,C,0])*np.exp(1j*np.r_[phase,0])
    def f(t,y):
        o,x,z,w=y
        n=abs(y)**2
        return -1j*((2-n+np.array([0,0,0,d]))*y+2*np.array([x*z*w.conjugate(),o*w*z.conjugate(),o*w*x.conjugate(),x*z*o.conjugate()]))
    sol=solve_ivp(f,[0,tf],y0,rtol=rtol,atol=rtol/100,method='DOP853',t_eval=np.linspace(0,tf,1201));assert sol.success
    o,x,y,z=sol.y;n=abs(sol.y)**2;w=n[3];N=n.sum(axis=0)
    H=d*w+N*N-.5*(n*n).sum(axis=0)+4*np.real(o*z*np.conj(x*y))
    error=max(np.max(abs(N-1)),np.max(abs(n[1]+w-B)),np.max(abs(n[2]+w-C)),np.max(abs(H-H[0])))
    v=4*np.imag(np.conj(z*o)*x*y)
    F=16*(A+w)*(B-w)*(C-w)*w-w*w*(d+B+C-A-2*w)**2
    residual=np.max(abs(v*v-F));assert error<2e-8 and residual<2e-8
    return w,error,residual
def cap(A,b,d):
    if d==A:return b
    return brentq(lambda x:16*(A+x)*(b-x)**2-x*(d+2*b-A-2*x)**2,0,b,xtol=1e-14)
mx=mr=0; count=0
for A in [1/3, .2, .6, float(rng.uniform(.2,.6))]:
    b=(1-A)/2;phase=rng.uniform(0,2*np.pi,3)
    for d in [0,A,A+.2,-.25]:
        w,e,r=run(A,b,b,d,phase);mx=max(mx,e);mr=max(mr,r);count+=1
        q=cap(A,b,d);assert w.max()<=q+2e-8
        if d==A:assert w[-1]/b>.99999
        else:assert abs(w.max()-q)<3e-4
        print('symmetric',A,d,'cap',q/b,'peak',w.max()/b,'end',w[-1]/b)
    a,e,r=run(A,b,b,A,phase,tf=4);v,e2,r2=run(A,b,b,A,rng.uniform(0,2*np.pi,3),tf=4,rtol=2e-12)
    assert max(abs(a-v))<1e-8;mx=max(mx,e,e2);mr=max(mr,r,r2);count+=2
for _ in range(5):
    A,B,C=rng.dirichlet(np.ones(3)*3);d=A
    w,e,r=run(A,B,C,d,rng.uniform(0,2*np.pi,3));mx=max(mx,e);mr=max(mr,r);count+=1
    assert w.max()<=min(B,C)+2e-8
    print('unequal',A,B,C,'peak',w.max())
print('runs',count,'conservation',mx,'identity',mr)
```

Physical discriminator: calibrate c by linear dispersion and g by nonlinear frequency shift independently; prepare three equal-phase or arbitrary-phase carriers with matched X,Y actions; compare eta=0, eta=g A/c, and detuned positive/negative controls at fixed c,g and initial norm/energy. Measure time-resolved Fourier modal occupations, transfer cap and slow-time dependence, change initial A and predict shift of optimal shear; random and power-like action controls must be matched for pump symmetry before testing separatrix. No prime indices, zeta frequencies or RH premise. Ordinary conservative nonlinear optics, no literature novelty claim and no independent arithmetic signature. No substantial fundamental discovery or decisive broad falsification.

RESUME HERE / manager handoff: M109 accepted with finite-cutoff scope. PA109.1 rules out using bare linear resonance as unconditional maximum-transfer selector. It further cautions against taking the fixed-detuning weak-coupling limit uniformly when geometry is adaptive. Do not repeat four-carrier tuning as arithmetic search; next inspect unprepared broadband autonomous systems for actual temporal spectra and independent observables, as M109 requests. P1/G1 remain open.

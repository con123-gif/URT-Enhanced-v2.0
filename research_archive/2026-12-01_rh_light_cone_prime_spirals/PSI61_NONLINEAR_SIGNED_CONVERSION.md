# PSI61 — 2026-12-04 — autonomous nonlinear two-receiver conversion, signed detuning is not enough

Preflight: read root AGENTS (a45bff80), RESEARCH_STATE (91e1c96f opening), research log (4fccb595 opening), protocol (ca67d897 opening), continuity (61459cfd), own SPIRAL_INTERACTIONS tail (63cdcb79), latest manager BOARD M71 tail (ac611aa6), PSI60 exact commit 8c5fb473eba983dee005f7ed0ced2d39c5d67bf1. Dedicated AGENTS absent (404). M71 assigns calibrated joint escape distributions; this is a closed two-receiver conversion precursor with joint populations, not an actual escape network. PSI60 next asks for autonomous anharmonic frequency generation; here two reciprocal sum-frequency triads share the same sources. Prior full conversations not recovered beyond supplied history and repo. No old queue, workflow, gate, registry or schedule changes. Standard nonlinear three-wave mixing and Manley–Rowe conservation are established physics (background: G. New, Second-Order Nonlinear (Three-Wave) Frequency Mixing, https://doi.org/10.1093/acprof:oso/9780198702764.003.0003, abstract checked). No priority claim.

## Model and exact results

Classical canonical complex mode amplitudes a,b,c1,c2 with i zdot=partial H/partial z*. Physical bare positive angular frequencies wa=10, wb=13, wcj=23+delta_j in a common frequency unit (all sampled detunings have positive wcj); action unit sets initial |a|²=|b|²=1. Hlab=wa |a|²+wb |b|²+sum wcj |cj|²+2 Re(ab sum gj cj*). This is a lossless autonomous rotating-wave coupled-mode model, not a full microscopic field theory. g real with units frequency per square root action; G=sqrt(g1²+g2²) set to 1 for runs, no fitting. In rotating frame at wa,wb,wa+wb the conserved Hamiltonian is H= sum delta_j |cj|²+2 Re(ab sum gj cj*), and i adot=b* sum gj cj, i bdot=a* sum gj cj, i cjdot=delta_j cj+gj ab. Initial a=b=1, c=0. With S=sum |cj|², Manley–Rowe actions |a|²+S=|b|²+S=1 exactly, so the orbit is compact and H=0. Hlab=wa+wb+H on this sector, so genuine energy conservation includes interaction energy. The two generated receivers start empty; no zeta frequencies or amplitudes are imposed. Frequency carriers are illustrative independent material parameters, not claimed derived from nature.

Same-sign detunings delta_j>=d>0: conservation and Cauchy–Schwarz give d S <=2G(1-S)sqrt(S). Thus S<=C(d)=[4G/(sqrt(d²+16G²)+d)]². For equal detunings the dark combination -g2 c1+g1 c2 is identically zero, so the system reduces to one bright receiver. Writing the bright amplitude in real/imaginary components or using H=0 yields Sdot²=4G²(1-S)² S-d² S²; from vacuum S initially increases, the nonzero simple root is attained in finite time, and C(d) is the exact maximum. At d=0 complete conversion is approached asymptotically, not a finite-time crossing.

Opposite symmetric detunings (+d,-d), equal g1=g2=g=G/sqrt(2), d>0: uniqueness preserves b=a real, c1=x+iy, c2=-x+iy. Then detuning energy cancels identically and H=0 identically. Nevertheless xdot=d y, adot=2g a y, ydot=-d x-g a². Since a stays positive for any finite time by its multiplicative differential equation, x=(d/(2g)) log(a), and S=1-a²=2(x²+y²). Therefore

    d²/(4G²) [log(1-S)]² <= S.

The exact maximum S*=unique nonzero root of equality in (0,1). Proof: set L=-log(1-S)>0; (1-exp(-L))/L² strictly decreases from infinity to 0 (differentiate, using exp(L)>1+L). The accessible branch starts with y<0 because ydot(0)=-g, a decreases, and y²=[1-a²]/2 - [d²/(4g²)]log²(a) stays positive until its nonzero simple root. The time integral to that root is finite by the inverse-square-root behavior at both endpoints; hence bound attained. Signed detuning cancels the total bare-energy mismatch perfectly, but cannot by itself give full transfer. For d/G→0, 1-S* ~ exp(-2G/d): set L=(2G/d)sqrt(S*), then S*→1 and (2G/d)(1-sqrt(S*))→0 by exponential smallness. Equal positive detuning instead gives 1-C(d) ~ d/(2G). For d/G→infinity both maxima ~4G²/d². These are model identities, not a universal physical exponent or a logarithmic spectral law.

Physical discriminator: two independent empty sum-frequency receiver modes, symmetric detuning around source sum, fixed total calibrated coupling, equal source actions. Measure peak joint receiver action S and signed difference of their detuning energies; compare with equal positive detuning. At d/G=1, signed cancellation improves maximum conversion from .6096117968 to .8400869687 but does not reach 1 even with detuning energy exactly zero. Population alone is insufficient to diagnose phase-locking; the relative phase between receivers can be measured via bright/dark rotation. The natural logarithm here is an integrated nonlinear amplitude invariant, not log of integer label or a temporal frequency hierarchy. A subsequent test should use a multi-stage network with dynamically selected receiver frequencies from an independently specified dispersion and genuine escape ports, not simply add prescribed sum-frequency labels.

## Executed numerical certificate

Local Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. First larger sweep (96 main cases, T=80) exceeded execution timeout; no receipt claimed for that run. Reduced declared coverage to 28 main cases (T=20) plus 6 tighter tolerance repeats, all 34 completed and assertions passed. Four detuning scales (.25,1,4,8); equal coupling for all; at d=1 also golden reciprocal .61803398875, generic power .61557220667 and seeded random .49962685508, all with fixed total coupling norm. Four detuning patterns: equal positive, equal opposite, generic positive power-law ratio 2^.7, seeded unequal negative detuning. Random detunings regenerated per case, so the random controls are not paired across coupling ratios; no statistical golden ranking. Peak uses event-located local maxima plus sampled grid; finite-window peaks for asymmetric controls need not be global maxima. Exact symmetric/equal peaks checked separately. Max conserved rotating H drift 7.296025172909282e-10, action invariant drift 3.7018543785904967e-10, symmetric conjugacy residual <=1.56e-15 in printed equal-coupling cases. The dark population can be near total receiver population in signed control, whereas equal-detuning dark null is exact. Numerical finite-window results for equal coupling (d, same peak, signed peak, generic power peak, random peak):
.25 .882568597336 .999664086292 .854317305527 .986473286872
1 .609611796805 .840086968760 .546472325129 .775366996317
4 .171572875312 .200669457129 .129488311845 .205045473573
8 .055728090024 .058840497898 .039655332968 .082781317117
Tight repeat signed peaks .999664086285369, .840086968750091, .058840497880956 for d=.25,1,8. First turning times respectively 6.99574562533, 2.29548457372, .38687778548. No lab execution, full microscopic derivation, CI or independent manager audit.

Reproduction (executed final sweep, unused duplicate common function omitted):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def cap(d,G=1):
    L=brentq(lambda L: d*d*L*L/(4*G*G)+np.expm1(-L),1e-10,max(20,4*G/d))
    return -np.expm1(-L)
def common(d,G=1):return (4*G/(np.hypot(d,4*G)+d))**2

def run(delta,r,T=20,rtol=2e-10):
    g=np.array([1.,r]);g/=np.linalg.norm(g);delta=np.asarray(delta)
    def rhs(t,z):
        a,b=z[:2];c=z[2:];v=g@c
        return -1j*np.r_[b.conjugate()*v,a.conjugate()*v,delta*c+g*a*b]
    def turning(t,z):
        c=z[2:];return 2*np.real(np.vdot(c,rhs(t,z)[2:]))
    turning.direction=-1
    z0=np.array([1,1,0,0],complex)
    sol=solve_ivp(rhs,(0,T),z0,method='DOP853',rtol=rtol,atol=rtol/100,max_step=.2,events=turning,dense_output=True)
    assert sol.success
    z=sol.sol(np.linspace(0,T,1001)); a,b=z[:2];c=z[2:];S=np.sum(abs(c)**2,axis=0)
    H=delta@abs(c)**2+2*np.real(a*b*np.conj(g@c));inv=max(np.max(abs(abs(a)**2+S-1)),np.max(abs(abs(b)**2+S-1)))
    assert inv<2e-7 and np.max(abs(H))<2e-7
    peaks=sol.y_events[0];peak=max(float(max(S)),float(np.max(np.sum(abs(peaks[:,2:])**2,axis=1))) if len(peaks) else 0)
    symerr=np.max(abs(c[1]+c[0].conj())) if r==1 and delta[0]==-delta[1] else None
    dark=np.max(abs(-g[1]*c[0]+g[0]*c[1])**2)
    if min(delta)>0:assert peak<=common(min(delta))+2e-7
    if r==1 and delta[0]==-delta[1] and delta[0]>0:
        assert abs(peak-cap(delta[0]))<2e-7
        assert symerr<2e-7
    if delta[0]==delta[1] and delta[0]>0:
        assert abs(peak-common(delta[0]))<2e-7 and dark<2e-15
    return dict(peak=peak,H=float(max(abs(H))),inv=float(inv),sym=symerr,dark=float(dark),first=float(sol.t_events[0][0]) if len(peaks) else None)
if __name__=='__main__':
    rng=np.random.default_rng(611204);phi=(1+np.sqrt(5))/2
    ratios=[1,1/phi,2**(-.7),rng.uniform(.3,1.2)];rows=[]
    for d in [.25,1,4,8]:
        for r in ratios if d==1 else [1]:
            for kind,delta in [('same',(d,d)),('signed',(d,-d)),('power',(d,2**.7*d)),('random',(d,-rng.uniform(.5,1.5)*d))]:
                x=run(delta,r);rows.append(x)
                if r==1:print(d,kind,x,'analytic',cap(d) if kind=='signed' else common(d) if kind=='same' else None)
    for d in [.25,1,8]:
        for delta in [(d,d),(d,-d)]:
            a=run(delta,1,rtol=2e-12);rows.append(a);print('refine',delta,a)
    print('ratios',ratios,'runs',len(rows),'max H',max(x['H'] for x in rows),'max inv',max(x['inv'] for x in rows))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite model exact identities and numerical certificate. P1/G1 OPEN; no prime spectrum, golden uniqueness or RH-specific physical law established. Signed conservation alone does not force optimal transfer; this is a scoped result in conventional nonlinear wave mixing, not a decisive falsification of the general RH physical hypothesis. No substantial discovery notification. Manager handoff: joint receiver populations and phase-sensitive dark combination separate signed detuning cancellation from actual nonlinear conversion. RESUME HERE: replace prescribed receiver detunings with an independently specified dispersive nonlinear network and measure actual joint outgoing channel energy; retain physical dimensional controls and no imposed arithmetic spectrum.

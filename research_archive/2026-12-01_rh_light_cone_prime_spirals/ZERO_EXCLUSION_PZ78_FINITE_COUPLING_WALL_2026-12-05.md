# P-Z78 — finite-coupling moving wall: independently computed reflection and controlled eikonal action
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the eikonal estimate and finite numerical experiment; exact scattering asymptotic OPEN. P1/G1 OPEN. No notification warranted. Manager: audit the uniform action estimate, then prioritize native reciprocal energy exchange rather than repeating static wall sweeps.

Continuity: root AGENTS read, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (initial 60 lines each), CI summary f23c56dd (prior unrelated PASS run 47462161291, not evidence for this work); BOARD latest M79/M80 read; ZERO_EXCLUSION 9dcabf1b initial 60 lines (Z1/Z2/Z3). P-Z77 exact commit ee674cb1bd2ddb7cc6e2217990955abeed488966, full patch read; prior P-Z76 arithmetic witness as cited in that record, not independently replayed here. Current conversation retains earlier P-Z67–77 summaries; complete older auxiliary records/transcripts not recovered. M80 asks native symmetry-protected degeneracy with reciprocal energy exchange; deliberately finish the first unpaid finite-strength test from P-Z77 before switching. Static scalar medium is not that dynamic exchange model. No old file, board, workflow, gate or schedule edited.

## Exact finite-strength eikonal estimate (not an exact scattering theorem)

Use the same independently selected reciprocal medium as P-Z77: u_tt=c²(u_xx - a² V(ax)u), V(X)=exp(2X)+b exp(qX) F(X), a inverse length, c speed, b>=0 dimensionless, F bounded nonnegative real smooth with bounded derivative. Dimensionless frequency k=omega/(ac). Real potential implies conserved local wave energy with density (|u_t|²/c²+|u_x|²+a²V |u|²)/2 and flux -u_t u_x. For decaying right solution and incident/outgoing plane waves on left, reflected power equals incident power by the Wronskian; no prime or zeta input.

For q=1 define L=log k, z=exp(X)/k, d=b z F(L+log z)/k, A=1-z². Define twice the subtracted classically allowed action
D(k)=2k int_0^1 [sqrt((A-d)_+) - sqrt(A)] dz/z.
The positive-part convention is well-defined even without assuming unique turning point. For bounded F,F', the derivative of z²+d is positive near z=1 for sufficiently large k, and it is below 1 away from that neighborhood. Thus the usual single turning point interpretation holds eventually. The integrand converges at zero since d=O(z). This is a classical eikonal quantity; the exact reflection coefficient has not been replaced by it as an identity.

Let B=b||F||_infty, fixed, B>0; the zero case is exact. Split the integral at 1-z²=delta=2B/k (<1/2 for k>4B). Where A>=delta, d<=A/2 and Taylor's theorem with bounded second derivative gives |sqrt(A-d)-sqrt A + d/(2sqrt A)| <= C d² A^(-3/2). Integrate with measure 2k dz/z: bound C B²/k int_0^sqrt(1-delta) z (1-z²)^(-3/2) dz <= C B²/(k sqrt delta). On the remaining interval z>=sqrt(1-delta)>1/sqrt 2, bound the exact difference by sqrt A and the linear term by d/(2sqrt A). After substituting A=1-z², the remainder is bounded by C(k delta^(3/2)+B sqrt delta). Both regions yield O(B^(3/2)/sqrt k), uniformly for bounded profiles with that B. Therefore
D(k) = P(k)+O(B^(3/2)/sqrt k),
P(k) = -b int_0^1 F(log k+log z)/sqrt(1-z²) dz.
No small-b limit is needed for this action estimate. In particular |P'(k)| <= pi b||F'||_infty/(2k). Hence exp(iD(k)) has vanishing fixed-additive-step differences as k->infinity, and differs by o(1) from the slowly varying phase exp(iP(k)). This strengthens the P-Z77 infinitesimal action result to fixed finite b, but only for the action. Combining with its arithmetic mean-square witness would exclude the actual reflector IF a uniform scattering estimate R_b/R_0=exp(iD(k))+o(1) is proved. No such uniform theorem is claimed here. The positive-part proof is independent of WKB and makes no exchange of b and k limits. For q != 1 the corresponding linear action integral uses z^(q-1) and coefficient b k^(q-1); do not assume its error tends to zero for all q.

## Executed independent finite-strength scalar wave integration

Solve y''+(k²-V)y=0 backwards from Xr=log k+.65 to Xl=-16 with initial real y=1,y'/k=-sqrt(V(Xr)/k²-1), approximate decaying logarithmic derivative at right. Read plane-wave reflection R=exp(2ik Xl)(y+i y'/k)/(y-i y'/k). Finite endpoints approximate the ideal infinite wall, not an exact boundary condition. Compute unperturbed reflection with the same solver at each k/tolerance and divide. Compare to the independently integrated subtracted action, the analytical leading P(k), and the exact constant-profile Morse reflection from P-Z77. This is a finite-b calculation at b=1.1, not a finite difference around zero.

56 independent DOP853 integrations: 8 baseline and 48 perturbed (24 distinct frequency/profile/exponent cases at two tolerances), k=16,32,64,128. Profiles constant, positive periodic, seeded randomized finite Fourier, decaying profile, plus q=.5 and q=1.5 periodic power controls. No arithmetic frequencies or fitted parameters. All final assertions passed.
- Max complex relative-reflection refinement discrepancy 1.0964421074522476e-8.
- Constant Morse exact comparison max 7.722174278823945e-9; max unit modulus residual 5.551115123125783e-16 (algebraically enforced by real standing-wave readout, not independent flux validation).
- At k=128 max action-vs-ODE phasor discrepancy 7.995106977390898e-6 (q=1.5); among q=1 cases max leading P-vs-ODE discrepancy .002570418602699423 (random), constant .002363286452081839, periodic .0009619491282988597, decaying 5.542320000573893e-7.
- q=1.5 leading linear action phasor discrepancy .148195296353865 at k=128 despite accurate full-action comparison. Do not extrapolate leading linear action to growing perturbation response. q=.5 perturbation phase magnitude falls from .738 to .151 over frequency range; finite left endpoint truncation is especially relevant for q=.5. Periodic q=1 leading discrepancy not monotone across samples, so no fitted decay slope asserted.

Parameters, controls, tolerances and cutoffs investigator-selected; no laboratory validation; right/left endpoint convergence not independently varied (Morse control is not proof for all profiles), no interval numerical bounds. Numerical results cannot supply the missing uniform scattering theorem. Physical prediction: measure complex reflection with calibrated static graded restoring coefficient and independently varied b at fixed q=1. After subtracting the b=0 reflection, the finite-strength eikonal action predicts the explicit log-frequency phase P(k) and vanishing additive-step change at high k. Test multiple non-arithmetic profiles and q controls; persistent additive-frequency modulation in the calibrated high-k response would refute the conditional scattering prediction. Power reflection remains unity in ideal lossless one-port model, not a universal temporal energy law. Finite sample bandwidth, transverse propagation, finite grading, calibration, absorption and active exchange are separate effects. No prime spectrum, general RH mechanism, or fundamental discovery.

## Executed replay (local Python/NumPy/SciPy; OPENBLAS_NUM_THREADS=1)

~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import loggamma
rng=np.random.default_rng(781205)
bs=rng.uniform(.2,3,5); w=rng.uniform(.1,1,5);w*=.7/w.sum(); ph=rng.uniform(0,2*np.pi,5)
profiles={'constant':lambda x:1.,'periodic':lambda x:1+.7*np.cos(.8*x),'random':lambda x:1+np.dot(w,np.cos(bs*x+ph)), 'decaying':lambda x:1/(1+np.exp(x))}
def ref(k,b,F,q,tol):
    L=np.log(k); xr=L+.65; xl=-16.
    def V(x):return np.exp(2*x)+b*np.exp(q*x)*F(x)
    def f(x,y):return [k*y[1], (V(x)/k-k)*y[0]]
    y0=[1.,-np.sqrt(V(xr)/k**2-1)]
    sol=solve_ivp(f,[xr,xl],y0,method='DOP853',rtol=tol,atol=tol*.01)
    assert sol.success
    a,d=sol.y[:,-1]; R=np.exp(2j*k*xl)*(a+1j*d)/(a-1j*d)
    return R
def phase_as(k,b,F,q):
    return -b*k**(q-1)*quad(lambda th:np.sin(th)**(q-1)*F(np.log(k*np.sin(th))),0,np.pi/2,epsabs=1e-10,limit=200)[0]
def action(k,b,F,q):
    from scipy.optimize import brentq
    def v(z):return z*z+b*k**(q-2)*z**q*F(np.log(k*z))
    zt=brentq(lambda z:v(z)-1,1e-10,1.)
    def diff(z):
        a=1-z*z; d=b*k**(q-2)*z**q*F(np.log(k*z))
        return -d/(np.sqrt(a)+np.sqrt(max(0,a-d)))/z
    return 2*k*(quad(diff,0,zt,epsabs=2e-11,limit=200)[0]-quad(lambda z:np.sqrt(1-z*z)/z,zt,1,epsabs=2e-11)[0])
rows=[]; refs={}; b=1.1
for k in [16.,32.,64.,128.]:
 for tol in [2e-8,2e-10]:refs[k,tol]=ref(k,0,profiles['constant'],1,tol)
 for name,F in profiles.items():
  for q in ([.5,1.,1.5] if name=='periodic' else [1.]):
   a=ref(k,b,F,q,2e-8)/refs[k,2e-8]; c=ref(k,b,F,q,2e-10)/refs[k,2e-10]
   pred=phase_as(k,b,F,q); act=action(k,b,F,q)
   err=abs(c-np.exp(1j*pred)); erract=abs(c-np.exp(1j*act)); conv=abs(a-c)
   morse=abs(c-np.exp(-2j*(loggamma(.5+b/2+1j*k)-loggamma(.5+1j*k)).imag)) if name=='constant' else 0
   rows.append((name,q,k,err,erract,conv,morse,abs(c)-1,pred,act));print(rows[-1],flush=True)
print('max conv',max(x[5] for x in rows),'max Morse',max(x[6] for x in rows),'max unit',max(abs(x[7]) for x in rows))
assert max(x[5] for x in rows)<2e-4
assert max(x[6] for x in rows)<1e-5
assert max(abs(x[7]) for x in rows)<1e-12
assert max(x[4] for x in rows if x[2]==128)<.02
assert max(x[3] for x in rows if x[2]==128 and x[1]==1)<.02
~~~

RESUME HERE: action estimate paid, exact uniform nonconstant reflection remainder remains open. Do not run another static wall parameter sweep: manager requests native symmetry-protected degeneracy with reciprocal energy exchange. Next derive a conservative coupled dynamic material/wave action with explicitly independent energy ledger, test symmetry-protected degeneracy versus split-mode controls, and distinguish static eigenvalue degeneracy from dynamical exchange. Keep the scattering estimate as an open auxiliary problem. No claim of RH or laboratory validation.

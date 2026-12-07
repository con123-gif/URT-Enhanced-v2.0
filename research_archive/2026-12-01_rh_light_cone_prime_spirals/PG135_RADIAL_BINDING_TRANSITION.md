# P-G135 — Exact radial binding transition in native screened winding energy
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the radial variational theorem below and executed trial certificate. P1/G1 OPEN. Manager handoff: a genuine material-dependent binding threshold, not an arithmetic threshold or a universal constant. Independent audit requested.

Preflight: live AGENTS, excerpts of state/log/protocol/continuity, BOARD opening and M135 tail, PRIME_GEOMETRY tail, PG120–123, PG134 read from newtons-cathedral. PG134 proves a small-trace exterior but not a core. PG133 slope cancellation at lambda=4 is reported in PG134; exact original PG133 not fetched separately this run. Latest CI summary 2026-12-07 09:11:09Z run 47783521316 d1acae6 PASS predates this result. Full historical transcript, full unrelated Cathedral ledgers/registry not retrieved. No edits outside this file.

## Exact model and new theorem
Use the PG122/PG121 native stationary radial energy on the entire log-radius axis x=log r (screening-length units), with constant positive scalar mass coefficient M (native M=1), winding integer N>=2, material coefficient lambda>0. Common positive angular prefactor omitted:
 E=1/2 int_R [ exp(-2a)(f_x^2+N^2 sin^2 f)+lambda N^2 exp(-2x) sin^2 f f_x^2+a_x^2+M exp(2x)a^2 ] dx.
Admissible real locally H1 radial profiles of finite E satisfy f(-infty)=pi, f(+infty)=0, a(+infty)=0. No separate bounded-origin assumption on a in this theorem. This is a variational problem in the radial class, not the time-dependent dynamics or unrestricted 2D stability. M is a material control expressed in the same fixed length unit; not a change of units within a run.

Theorem: inf E=2N and is unattained if lambda>=4/M. If 0<lambda<4/M, inf E<2N and is attained in the stated radial finite-energy class. Proof follows.

Let j=N|f_x sin f|. Pointwise, AM-GM gives half the sigma term >= exp(-2a)j >= (1-2a)j by convexity of the exponential. Complete a square:
 E >= int [j + (lambda/2-2/M) exp(-2x) j^2 + (M exp(2x)/2)(a-2 exp(-2x)j/M)^2 + a_x^2/2] dx.
And int j>=2N by the boundary values of cos f. At lambda>=4/M this bounds E below by 2N. Equality impossible: on the positive-measure set j>0 equality of the exponential tangent requires a=0, while equality of the square requires a=2 exp(-2x)j/M>0. Dilated f_S=2 atan((S/r)^N), a=0 has E=2N+O(S^-2), proving the infimum claim, not absence of higher-energy saddles.

For lambda<4/M use same f_S with a_S=2 exp(-2x)j/M. Put y=x-log S, j=N^2 sech^2(Ny); then a_S=2 S^-2 exp(-2y)j/M, a_S and its y derivative are bounded by S^-2 times smooth exponentially decaying functions for N>=2. Since f_x=-N sin f the AM-GM inequality is equality. Taylor exp(-2a)=1-2a+O(a^2) uniformly and integrate:
 E(f_S,a_S)=2N+(lambda/2-2/M) C_N/S^2+O(S^-4),
 C_N=int exp(-2y)j(y)^2 dy=8 N^3 Beta(2-1/N,2+1/N)>0.
Remainder finite because int j a_S^2 and int (a_S')^2 are O(S^-4). Thus strictly sub-2N at large enough S. At lambda=4/M the leading nonzero trial correction is positive O(S^-4), from int [2j a_S^2+(a_S')^2/2], with positive coefficient. No fitted numbers.

Attainment below threshold: choose minimizing sequence with E<=B<2N, f projected to [0,pi], a projected to [0,infty); both projections can only decrease E (clamping f outside sets f_x and sin f to zero there; setting negative a to zero reduces exp(-2a) and mass/derivative terms). On any compact x interval the scalar derivative and mass control its H1 norm, hence its sup norm, so exp(-2a) is uniformly bounded below there. The sigma derivative term controls f in H1 locally. Extract a diagonal locally uniformly convergent, weak H1_loc subsequence (1D compact embedding). All nonnegative terms are lower semicontinuous on compact intervals: derivative quadratic weights converge uniformly, then weak L2 lower semicontinuity, and nondifferentiated terms converge. Exhaust intervals to get E_limit<=inf E.

Left boundary cannot escape: quartic controls integral exp(-2x) ((cos f)_x)^2 <=2B/(lambda N^2). Cauchy-Schwarz from -infty gives |cos f(x)+1| <= sqrt(B/(lambda N^2)) exp(x), uniformly in sequence and limit. Hence f(-infty)=pi. Right scalar bound for every member and limit follows from H1 tail and mass: for x>=X, |a(x)|^2 <=2 ||a||_L2(X,infty)||a_x||_L2(X,infty) <=4 B exp(-X)/sqrt(M). H1 tail implies a->0, and this estimate is uniform. Therefore limit f_x and sin f are square integrable on a right tail (exp(-2a) bounded below), and sin f is uniformly continuous there by Cauchy-Schwarz using f_x. Thus sin f->0, and continuity with 0<=f<=pi forces one of the two limits 0,pi. If pi, choose X arbitrarily large with f(X) close to pi. Every minimizing-sequence member ends at 0, so its tail energy is >= exp(-2 sup_tail a) N|1-cos f_k(X)|. Local convergence and the uniform scalar bound give liminf E_k >= exp(-2 sup_bound) N(1-cos f(X)), approaching 2N as X->infty, contradiction to B<2N. Hence right endpoint is 0. Limit admissible, E_limit=inf E. Since clipping never increases energy, this is also a minimizer in the unrestricted real profile class; compactly supported arbitrary variations yield the original Euler-Lagrange equations. On every finite x interval positive derivative coefficients and locally bounded fields imply weak momenta have locally integrable derivatives, hence continuous, then bootstrap to classical smoothness. This gives an actual finite-energy stationary core/exterior in the punctured radial plane for lambda<4/M, not a numerical matching certificate. Origin regularity of scalar a, explicit trace inclusion in PG134's fixed R=32 ball, minimizer uniqueness, nonradial stability and mixed-mode traction invertibility remain unproved. No claim of global absence of stationary states at/above threshold.

Physical prediction: with independently calibrated stiffness lambda and scalar screening coefficient M, globally energy-minimizing radial winding textures can be bound below the separated/dilated sigma energy 2N precisely for lambda*M<4. At or above this boundary the ground-state infimum is approached by dilation, not attained. Measure energy vs prepared radius S and compare to independently calibrated sigma energy (restore common angular prefactor); broad textures exhibit sign reversal of the S^-2 correction, and positive S^-4 correction in the specified trial family at threshold. This does not assert real-time expansion of every initial state, nor identify 4 as a fundamental constant. Vary M in a fixed length unit: threshold shifts from 4 to 2 when M doubles. Nonconstant positive M(r) obeys the same completed-square bound with pointwise M; no universal constant threshold follows. Native lambda=4 cancellation is therefore related to variational screening, not evidence of prime selection.

## Executed trial-energy experiment
Local Python NumPy/SciPy, /tmp/pg135.py, exit 0. 240 profile/coupling/scale cases, each two adaptive quadratures (480 integrals): N=2,3,4; native M=1, doubled M=2, power M=(1+r^2)^.125, and seeded random M=exp(c sin(log(1+r^2))+d sin(2 log(1+r^2))), c=.028939443893322314, d=-.13155060034991828. Four lambda values and five scales 16..256 per combination. All programmed assertions passed, including exact lower-bound comparison, sign for constant M, <5% relative leading-term discrepancy off threshold at S256 and <.5% ratio discrepancy for S^-4 at threshold. Values S^2(E-2N) at S=256, lambda just below/at/above constant threshold:
 N=2 native: -.620506592, .007811938, .636130469; double: -.626365476, .001953055, .630271586.
 N=3 native: -1.887491584, .047227738, 1.981947060; double: -1.922911560, .011807762, 1.946527084.
 N=4 native: -4.258848928, .184034010, 4.626916948; double: -4.396868976, .046013962, 4.488896901.
Power control at lambda=4 gives positive 18.564369902,57.666735771,132.815737296; random control at lambda=4 gives negative -1.376419689,-2.944102554,-4.516716413 (same N order). These are trial energies only: not solved equilibrium profiles, not a numerical verification of the entire direct method, not certified quadrature/tail errors. The exact analytic sign theorem for constant M does not depend on these numerics. Selected materials, radii, winding and random seed; no fit to experimental values, no independent replay, lab validation or fresh CI. No independently generated arithmetic spectrum or RH law.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import quad
from math import exp,cosh,tanh,log
rng=np.random.default_rng(135)
c,d=rng.uniform(-.3,.3,2)
def mass(y,S,kind):
    x=y+log(S); z=np.logaddexp(0.,2*x); dz=2/(1+exp(-2*x))
    if kind=='native': return 1.,0.
    if kind=='double': return 2.,0.
    if kind=='power': return exp(.125*z),.125*dz
    return exp(c*np.sin(z)+d*np.sin(2*z)),dz*(c*np.cos(z)+2*d*np.cos(2*z))
def obs(N,lam,S,kind):
    def integrands(y):
        r=S*exp(y); j=N*N/cosh(N*y)**2; M,dm=mass(y,S,kind); a=2*j/(r*r*M); b=a*(-2*N*tanh(N*y)-2-dm)
        delta=j*np.expm1(-2*a)+lam*j*j/(2*r*r)+.5*(b*b+r*r*M*a*a)
        lower=(lam/2-2/M)*j*j/(r*r)
        return delta,lower
    E=quad(lambda y:integrands(y)[0],-20,20,epsabs=1e-17,epsrel=1e-10)[0]
    L=quad(lambda y:integrands(y)[1],-20,20,epsabs=1e-17,epsrel=1e-10)[0]
    assert E>=L-1e-14
    return E,L
print('random',c,d)
for N in (2,3,4):
    for kind in ('native','double','power','random'):
        lams=(.7,3.9,4.,4.1) if kind!='double' else (.7,1.9,2.,2.1)
        for lam in lams:
            v=[obs(N,lam,S,kind) for S in (16,32,64,128,256)]
            if kind in ('native','double'):
                crit=4 if kind=='native' else 2
                if lam<crit: assert v[-1][0]<0
                else: assert all(e>0 for e,l in v)
                if lam!=crit: assert abs(v[-1][0]-v[-1][1])/abs(v[-1][1])<.05
                else: assert abs(v[-1][0]/v[-2][0]*16-1)<.005
            print(N,kind,lam,'S=16,32,64,128,256 scaled delta',[round(e*S*S,9) for (e,l),S in zip(v,(16,32,64,128,256))], 'last lower',v[-1][1]*256**2,flush=True)
print('240 trial integrals (each delta and lower), assertions passed')
~~~

RESUME HERE: independently audit radial direct-method compactness; show origin regularity and far-field derivative bounds of actual minimizer, then apply PG120/134 exterior machinery and mixed-mode traction to this core. Distinguish variational binding from dynamical nontrapping. Manager: evaluate significance of material-specific lambda*M=4 and contrast with arbitrary arithmetic criticality. Earlier research and schedules unchanged.

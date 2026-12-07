# PA141 — stationary ballistic detector variance without diffusion (2026-12-07)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped REVIEW + OBSTRUCTION; P1/G1 OPEN. Manager handoff: this is an independent audit, not a competing primitive-count queue. No notification recommended; ordinary free dynamics, no fundamental discovery.

## Prior evidence and review
Read AGENTS.md, first 90 lines of state (91e1c96f), log (4fccb595), protocol (ca67d897), continuity (61459cfd); M141 from BOARD.md (first board read showed the M141 text; subsequent read blob 48863250), and AUDIT.md (e667c91f). Prior M1 torus map, M16 Hecke, M20 twist, M75 stadium, M117 junction, M140 transit identified via board; M141 directly read. No earlier rare-resonance variance result found in board/AUDIT.md keyword check, but auxiliary files, all historical conversations and native CI not exhaustively recovered. Earlier PA140 phase-delay result remains unchanged. Directory-level AGENTS.md not found. Directory listing returned unparseable content; no attempt to infer its contents. User directive separates this from Cathedral queue, registry and gates.

M141 analytical audit ACCEPT scoped. For fixed rectangular cell covering radius d0, union of cells centered within R is between disks R-d0 and R+d0, excluding origin changes count by 1. Hence O(R+1) error with fixed geometry. Every nonzero winding unique positive integer times primitive oriented vector, signs and orientation retained. Mobius inversion error sum O(R/k+1) over k<=R/d is O(R log(2+R)); sum of mu(k)/k² tends to 1/zeta(2), tail O(1/R). Partial summation of N gives 2pi R/A+O(log(2+R)) for inverse lengths; primitive error O(log²(2+R)). Dwell polar Jacobian dr dtheta = dx/|x| and prefactor 1/(2pi c) correct; angular substitution sin(theta)=(epsilon/L)sin(u) gives stated factor 2epsilon²/(pi c L). Bound L±epsilon and disjoint disk images correct. At R/c only images in [R-epsilon,R+epsilon] can differ from full dwell sum; their number O(R+1), each dwell O(1/R); initial image passage subtracted. Exact periodic directions countable and zero angular measure, primitive disk-image classification not a closed-ray detector. No independent replay of M141 integer count or dwell quadratures (certification lane assigned finite-window detector). No evidence of prime logarithmic lengths.

## Independent physical discriminator: fluctuation vs diffusion
Change the preparation explicitly: uniform initial position on area-ab rectangular torus (not M141 marked source) and independently uniform direction theta, speed c>0 fixed; particle is force-free, x(t)=x0+c t u(theta) modulo sides, energy Mc²/2 exactly constant. Calibrated dimensionless noninvasive smooth detector response f(x)=1+sum_j a_j cos(k_j dot x), k_j=2pi(m_j/a,n_j/b), finitely many nonzero distinct wavevectors up to sign, real nonzero weights with sum |a_j|<=1 so response nonnegative. Spatial modes are detector design, NOT eigenfrequencies inserted into dynamics. No primes or zeta. Let Q(T)=int_0^T (f(x(t))-1)dt, omega_j=c k_j dot u and Omega_j=c|k_j|. Units Q=time, omega and Omega inverse time.

Exact trajectory expression: Q=sum a_j [2sin(omega_j T/2)/omega_j] cos(k_j dot x0+omega_j T/2), interpreted continuously at zero. Uniform x0 gives mean zero and zero cross terms by torus orthogonality, including collinear distinct integer multiples. Thus
Var Q(T)=sum (a_j²/2) E_theta [4sin²(omega_j T/2)/omega_j²].
Omega_j cos(theta) has arcsine density p_j(w)=1/(pi sqrt(Omega_j²-w²)) on |w|<Omega_j. The positive kernel |int_0^T exp(iwt)dt|²/T has full real-line integral 2pi (Plancherel). Off any fixed neighborhood |w|<delta of zero it is bounded by 4/(T delta²), including against the integrable endpoint singularities of p_j. Continuity at zero and concentration of this kernel imply the limit of its integral against p_j is 2pi p_j(0)=2/Omega_j. Therefore
lim_(T->infty) Var Q(T)/T = D = sum a_j²/Omega_j > 0.
Equivalently stationary covariance C(t)=sum (a_j²/2) J0(Omega_j t); Var=2 int_0^T (T-t) C(t)dt, independent time-domain check.

But except for finitely many angular resonance directions, all omega_j are nonzero and |Q(T)| <= sum 2|a_j|/|omega_j| uniformly in T, for every initial position. Thus Q(T)/sqrt(T) -> 0 almost surely and in distribution, despite limiting second moment D>0. There is no nondegenerate diffusive central limit. Second moments are not uniformly integrable. More directly, for any fixed delta>0, restricting to directions outside |omega_j|<delta for every j bounds Q(T) independently of T, so their contribution to Var/T tends to 0; all limiting variance comes from angular neighborhoods of resonances (arbitrarily small fixed delta). This is an exact mechanism for misleading apparent critical fluctuation scaling even with a conserved finite-energy deterministic system. Fixed-angle experiment versus re-prepared ensemble is the discriminating control. In a repeated single-direction run the integrated detector output is bounded, whereas angularly randomized independent runs at each duration produce linear ensemble variance. For a near-resonant angle the crossover is independently predictable at T~1/|omega_j|; no fitted time scale. A log-frequency spectrum, arithmetic recurrence or universal half-line does not follow. No claim that this theorem covers marked-source dwell, discontinuous disk response, interacting dynamics, or actual diffusion in other systems.

## Executed experiment
Local container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pa141.py, exit 0. Three fixed-area torus shapes and detector weight profiles (uniform, inverse-square and random), six modes per detector, 262144 uniform midpoint angular samples, 262144 random stationary initial positions/directions reused across four durations per geometry. Direct angular second-moment quadrature and independent Bessel temporal quadrature at T=8,32. All assertions passed; max relative quadrature discrepancy 1.2032711905455876e-15; at T=512 max relative Var/T vs D discrepancy 5.85472912117968e-06. D and observed median absolute Q/sqrt(T), T=8,32,128,512:
uniform D=.011084998159846246, medians .03138690,.01537745,.00768382,.00384395
power D=.020180576102462478, medians .04332733,.02093281,.01034602,.00518093
random D=.013069213660179244, medians .02233040,.01095030,.00547437,.00275397.
T=512 direct sample second moments .01032446,.01870308,.01139381 respectively, noticeably below ensemble quadrature (rare events; not certified errors). Do not confuse convergence in probability with convergence in L2. Numerical model assumes exact ballistic flow, uses analytical trajectory not a time-step integrator. One random seed, selected six modes, chosen shapes, no empirical calibration or CI. Standard approximate quadratures not interval certified. The mathematical conclusion is from exact dynamics and proof, not finite sample fit.

Replay:
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import j0
rng=np.random.default_rng(14107)
n=np.array([[1,0],[0,1],[1,1],[2,1],[1,-2],[3,1]])
weights=[np.ones(6),(1+np.linalg.norm(n,axis=1))**-2,rng.uniform(.1,1,6)]
N=2**18
th=2*np.pi*(np.arange(N)+.5)/N
x=rng.uniform(0,1,(N,2)); theta=rng.uniform(0,2*np.pi,N)
max_quad=0; max_rel=0
for label,a,w in zip(['uniform','power','random'],[1.,1.7,float(np.exp(rng.uniform(-.7,.7)))],weights):
 b=1/a;k=2*np.pi*n/np.array([a,b]);Om=np.linalg.norm(k,axis=1);w=.8*w/sum(w)
 A=sum(w*w/Om);ph=2*np.pi*x@n.T;vel=np.c_[np.cos(theta),np.sin(theta)]@k.T
 print(label,'a',a,'weights',w,'limit',A,flush=True)
 for T in [8,32,128,512]:
  var=0
  for o,wi in zip(Om,w):
   v=T*np.sinc(o*np.cos(th)*T/(2*np.pi))
   var+=wi**2/2*np.mean(v*v)
  y=np.sum(w*T*np.sinc(vel*T/(2*np.pi))*np.cos(ph+vel*T/2),axis=1)/np.sqrt(T)
  if T<=32:
   alt=sum(wi**2*quad(lambda t:(T-t)*j0(o*t),0,T,epsabs=1e-10,limit=2000)[0] for o,wi in zip(Om,w))
   err=abs(alt-var)/var;max_quad=max(max_quad,err);assert err<1e-8
  if T==512:
   max_rel=max(max_rel,abs(var/T/A-1));assert abs(var/T/A-1)<.01
  print('T',T,'var/T',var/T,'ratio',var/T/A,'median_abs',np.median(abs(y)),'q90',np.quantile(abs(y),.9),'MC second',np.mean(y*y),flush=True)
 print('fixed-angle bound check',flush=True)
 bound=np.sum(2*w/abs(vel),axis=1)
 assert np.all(abs(y)*np.sqrt(T)<=bound+1e-9)
print('max independent quadrature relative error',max_quad,'max long-time variance relative error',max_rel)
~~~

RESUME HERE: M141 scoped review accepted. Manager should require ensemble/trajectory fluctuation comparisons and angular resonance conditioning before interpreting any variance scaling as a physical critical threshold. Next audit local conservative perturbation: whether it destroys bounded single-trajectory detector integrals, produces true mixing or merely changes resonance sets; compare against fixed-angle and stationary ballistic controls above. Do not duplicate manager perturbation integration or certification's finite-window disk dwell. No changes to old research, gates, board, schedules, registry or protected workflows.
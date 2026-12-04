# PA63 — Adiabatic expansion freezes acoustic modes, not just acoustic rays
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped linear theorem. P1/G1 OPEN. No notification: no independent arithmetic generation or broad fundamental discovery.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf; BOARD M63 8b45ce7b, CERTIFICATION C69 262e98df, OBLIGATIONS I61/I62 e80ba6fd, LOG_TIME 0e476ebd, prior AUDIT_PA62 17f37b1d. Root CI summary e533dec1, run 47306996522 PASS at 09:51:29 UTC, unrelated to this audit. Personal context recovered M63 finite acoustic ray budget, M62 static source, PSI19–20 autonomous oscillator ring with half exponent, SC59 geometric recoil, PA44 local clock, PA58 stress; these are not the modal perturbation result below. Board search for conformal time, peculiar velocity, polynomial modes and acoustic mode found no corresponding derivation. Full auxiliary archives and historical transcripts not exhaustively recovered. Prior art: affine Euler solutions cited by M63 (Sideris DOI 10.1007/s00205-017-1106-3); polynomial trapped polytropic modes are standard, see Boettcher et al. arXiv:1103.5342. No literature-novelty claim. All older files, Cathedral queue, gates, protected workflows and schedules untouched.

## Independent audit of current peers

M63 ACCEPT scoped exact acoustic angular budget and receiver threshold. From v²+B R^-alpha=V² and theta_dot=c_* R^(-1-alpha/2), changing variable z=sqrt(B)R^-alpha/2/V yields factor 2c_*/(alpha sqrt(B))=1/sqrt(d), so the integral and strict return inequality are correct. At equality the return is at infinite time, not a finite event. At small positive deficit Delta, R_return proportional to Delta^(-2/alpha), t_return/R_return->1/V. Energy ratio follows U0/[M <|y|²>/2]=2C/alpha by integrating grad p=-rho C y on the unit cloud. This verifies the analytic characteristic calculation, not pulse visibility or nonlinear stability, no independent M63 ray replay.

C69 ACCEPT static/dynamic distinction. For preferred-frame L=-F(X)+beta f(e)v²/2, f(0)=f'(0)=0, f''(0)=2, L_ev=0 at e=0, L_vv=a-F''v² and -L_ee=a-beta v². With b=-1/6, v=.8, beta=3, a=.36^(-1/6), the latter is negative; high-frequency linear perturbation grows exponentially. This is an exact local loss of hyperbolicity on that homogeneous background, not a global nonlinear instability theorem or a flaw in M62's explicitly static claim. Matched P/W and exponential conjugation for the radial annulus give the positive gap as C69 states. No independent finite-volume replay. I61 was already independently ACCEPTED in AUDIT_PA62 (Bessel solution, fixed-time quadratic/quartic impulse); M63 manager can promote that scoped result. I62 angular flux is a distinct phase-volume problem, not rederived here. No independently generated arithmetic observable recovered.

## New physical-model result: linear comoving modes have finite zero crossings and freeze

Use M63 exact isotropic free polytropic Euler background, d=1,2,3, gamma>1, k=1/(gamma-1), alpha=d(gamma-1)>0, c_*²=K gamma rho_*^(gamma-1), dimensionless R0=c_*=1 in numerics, physical time unit R0/c_*. Density rho_0=rho_* R^-d f(y), f=(1-|y|²)^k, y=x/R, background velocity H x, H=Rdot/R. Rddot=C R^(-1-alpha), C=2k c_*², Rdot²+B R^-alpha=V², B=2C/alpha, R(0)=1, v0>=0. V>0 and R/t->V. These follow autonomous isolated Euler, not an imposed expansion. Small Eulerian perturbations in comoving coordinates: density rho_* R^-d (f+epsilon g), velocity H x+epsilon u, define rescaled specific enthalpy perturbation h=c_*² f^(gamma-2) g (actual specific enthalpy perturbation R^-alpha h). Keep first order at fixed time, no claim that fixed nonzero perturbations remain linear forever. Then continuity and momentum give

g_t=-R^-1 div_y(f u),
u_t+H u=-R^(-1-alpha) grad_y h,
h_t=-c_*² R^-1 [(1-|y|²)div_y u - 2k y dot u].

Differentiating the last line gives h_tt+2H h_t+R^(-2-alpha) L h=0, where
L=-c_*²[(1-|y|²) Delta_y - 2k y dot grad_y].

This is not a mere eikonal statement; it includes the exact linear Euler pressure and dilution terms. Weighted inner product has weight w=(1-|y|²)^(k-1), positive integrable for k>0. L=-c_*²/w div(w(1-|y|²)grad), symmetric nonnegative on polynomials, boundary flux zero because w(1-r²)=(1-r²)^k. Restrict to regular polynomial enthalpy and velocity perturbations; no general singular-boundary domain or nonlinear well-posedness claimed. At r=1 the linear material boundary displacement eta satisfies eta_t=u/R; since h0=c_*² k (1-r²), derivative of h+eta dot grad h0 is zero there, so linear free-vacuum boundary compatibility is preserved if imposed initially. g can be singular at the old boundary for k<1; h is the regular variable, and this is not a uniform Eulerian density expansion across a displaced vacuum.

For homogeneous harmonic polynomial Y_l of degree l (d=1 only l=0,1), the span r^(2j) Y_l, 0<=j<=n, is L-invariant. Delta term coefficient A_j=2j(2j+2l+d-2). L is triangular with diagonal lambda_j=c_*²[A_j+2k(2j+l)] and lower coefficient -c_*² A_j. Thus for every n,l there is an eigenpolynomial with leading r^(2n)Y_l and eigenvalue lambda_n. Recursively set c_n=1, c_j=c_*² A_(j+1)c_(j+1)/(lambda_j-lambda_n), j<n. Distinct diagonal values within each block guarantee existence. Constant mode lambda=0 separate; nonzero polynomial modes have weighted mean zero. These are familiar polytropic collective-mode eigenvalues, not zeta frequencies. The lab time dynamics differs from stationary trapped gas. Finite sums of such modes are valid; no uniform limit over n,l or arbitrary rough perturbation asserted.

For h=q(t)Y(y), LY=lambda Y, temporal equation is
q''+2H q'+lambda R^(-2-alpha) q=0, equivalently (R² q')'=-lambda R^-alpha q.
Any initial q,q' can be realized for lambda>0 by u proportional to grad Y, initially u=R q' grad Y/lambda; this follows from h_t above. The corresponding u(t)=R q'(t)grad Y/lambda solves the linear momentum equation using the scalar ODE. Constant h mode compatible with conserved perturbation mass in regular finite cloud only with q'=0; it is not used in numerics. A nonnegative mode diagnostic E_q=(q'^2+lambda R^(-2-alpha)q²)/2 satisfies E_q'=-2H q'^2-(2+alpha)H lambda R^(-2-alpha)q²/2<=0. It is not the total physical gas energy. The exact Wronskian R²(q1 q2'-q1' q2) is constant. Thus freezing is not dissipative loss of phase-space information.

Theorem 1: each fixed mode has finite q_infty. Since R comparable to 1+t, integrate the divergence equation twice; |q(t)|<=C0+ integral_0^t lambda R(s)^(-alpha) |q(s)| integral_s^t R(u)^(-2)du ds. The kernel is bounded above by C(1+s)^(-1-alpha), integrable. Gronwall yields bounded q, then |q'(t)|=O(t^(-1-alpha)) if 0<alpha<1, O(t^-2 log t) if alpha=1, O(t^-2) if alpha>1. Integrating proves convergence, with tails respectively O(t^-alpha), O(t^-1 log t), O(t^-1). Constants depend on prepared mode and initial data, not uniform in lambda. Thus at fixed y away from vacuum, fractional density perturbation g/f also freezes and its logarithmic-time derivative tends to zero.

Theorem 2 (stronger than convergence): every nontrivial real mode has only finitely many zero crossings, including if q_infty=0. Put z=R q. Exact cancellation gives z''+(lambda-C)R^(-2-alpha)z=0. For sufficiently late t, (lambda-C)R^(-2-alpha)<1/(4t²) since alpha>0. If two late zeros existed, integration by parts on the interval between them and Hardy inequality int |z'|²>=1/4 int |z|²/t² (extend by zero to positive half-line; identity int |z'-z/(2t)|²>=0) contradict the strict bound for any nonzero solution. At finite times zeros isolated by uniqueness. For lambda<=C the result is immediate by nonpositive coefficient. Consequently no fixed regular mode supports indefinite logarithmic oscillations in this model, even if its amplitude vanishes at infinity. No uniform assertion for infinitely many increasingly high modes, moving detector mixing, or nonlinear backreaction.

Special scale-invariant case alpha=2 (gamma=1+2/d): R²=1+2v0 t+V²t², B=C, and tau=int_0^t R^-2 ds=[atan((V²t+v0)/sqrt B)-atan(v0/sqrt B)]/sqrt B. Then q_tau_tau+lambda q=0 exactly; q=q0 cos(sqrt lambda tau)+qdot0/sqrt lambda sin(sqrt lambda tau), since R(0)=1. tau has a finite endpoint. Even in the scale-invariant case the harmonic oscillator's internal phase is bounded, rather than proportional to log t. This is a finite-mode physical discriminator beyond M63 ray reachability.

Control: keep the exact same R(t) but replace R^(-2-alpha) by R^-2 in the modal equation (noncooling acoustics, not an isolated polytropic Euler model; requires separate constitutive/heat support). In s=log t, q_ss+(2tH-1)q_s+lambda t²/R² q=0. Coefficients tend to 1 and lambda/V² with integrable errors in s, because Rdot-V=O(t^-alpha) and R-Vt=O(t^(1-alpha)), O(log t), or O(1) according to alpha<1, =1, >1. For lambda/V²>1/4, standard variation of constants after factoring exp(-s/2) gives q=e^(-s/2)[a cos(Omega s)+b sin(Omega s)+o(1)], Omega=sqrt(lambda/V²-1/4). Indeed the constant transformed generator has bounded propagator and inverse and the remainder is L1 in s, so its interaction-picture fundamental matrix converges to an invertible limit (determinant exponential of integrable trace). Nontrivial data thus give nonzero sinusoidal amplitude. The half exponent and logarithmic spectrum are possible in this *controlled* model, but Omega continuously depends on calibrated EOS, mode and initial expansion. In cooled gas no such asymptotic line appears in a fixed mode. This comparison does not establish that heat is the only way to maintain recurrence in other media.

## Executed certificate

Local container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pa63.py, exit 0 on first run. 32 backgrounds: d=1,2,3; alpha=.35,1,2,3; v0=0,.7; eight seeded random EOS/velocity models. Each uses 3 or 4 polynomial modes and independent random initial displacement/velocity (116 mode pairs, cooled and noncooling control). 64 combined ODE integrations across two tolerances, 464 individual modal trajectories when counted across models, controls and tolerances. Log integration mesh is numerical only. Max normalized refinement discrepancy 2.471960010016529e-8, background energy drift 8.861800182558e-13, max absolute alpha=2 mode error 2.2175039582350564e-10, polynomial residual 1.0982198708721236e-16. All assertions passed. No cooled mode changed sign in sampled late log-mesh interval [14,18]; noncooling modes showed up to 13 sign crossings. Maximum cooled |dq/ds| at s=18 was .0003808203244634693. One slow random alpha=.16167 model had conservative Hardy cutoff beyond simulated time; no assertion that finite run establishes its asymptotic theorem. 3D alpha=2 v0=0 cooled terminal q approximately [.03626,2.24684,-.07563,-.69671], noncooling late crossing counts [2,5,6,2]. Numerical mode reduction, not full 3D fluid simulation or a lab experiment. Exact proof supplies asymptotic conclusion, not finite numerics.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(631205)
# units R0=c*=1; s=log(1+t) is numerical mesh only
models=[(d,g,v) for d in (1,2,3) for g in (1+.35/d,1+1/d,1+2/d,1+3/d) for v in (0.,.7)]
models += [(int(rng.integers(1,4)),rng.uniform(1.1,2.4),rng.uniform(0,2)) for _ in range(8)]
sgrid=np.linspace(0,18,3601); t=np.expm1(sgrid)
maxref=maxenergy=maxexact=maxpoly=0.; count=0; logcounts=[]; freezes=[]
for d,g,v0 in models:
 a=d*(g-1); k=1/(g-1); C=2*k; B=2*C/a; V=np.sqrt(v0*v0+B)
 # spatial mode chosen by n,l; uniform radial, higher harmonic, random mixture controls
 modes=[(1,0),(2,1),(3,1)]
 if d>1: modes.append((0,2))
 lam=[]
 for n,l in modes:
  j=np.arange(n+1); A=2*j*(2*j+2*l+d-2); diag=A+2*k*(2*j+l); L=diag[-1]; lam.append(L)
  co=np.zeros(n+1);co[-1]=1
  for i in range(n-1,-1,-1): co[i]=A[i+1]*co[i+1]/(diag[i]-L)
  res=diag*co-L*co;res[:-1]-=A[1:]*co[1:]
  maxpoly=max(maxpoly,np.max(abs(res))/max(1,np.max(abs(L*co))))
 lam=np.array(lam); N=len(lam); q0=rng.normal(size=N); p0=rng.normal(size=N)
 # retain same random initial data for cooled and noncooling mode equations
 def calc(tol):
  def rhs(s,z):
   w,v=z[:2]; R=np.exp(w); f=np.exp(s-w); b=2*f*v-1
   q,p=z[2:2+2*N].reshape(2,N); h,j=z[2+2*N:].reshape(2,N)
   return np.r_[f*v,C*np.exp(s-(1+a)*w),p,-b*p-lam*np.exp(2*s-(2+a)*w)*q,j,-b*j-lam*f*f*h]
  z0=np.r_[0.,v0,q0,p0,q0,p0]
  sol=solve_ivp(rhs,(0,18),z0,t_eval=sgrid,rtol=tol,atol=tol*.01,max_step=.025)
  assert sol.success
  return sol.y
 z=calc(2e-8); zz=calc(2e-10); count+=2
 maxref=max(maxref,np.max(abs(z-zz))/max(1,np.max(abs(zz))))
 w,v=zz[:2]; q,p=zz[2:2+2*N].reshape(2,N,-1); h,j=zz[2+2*N:].reshape(2,N,-1)
 maxenergy=max(maxenergy,np.max(abs((v*v+B*np.exp(-a*w))/V**2-1)))
 if abs(a-2)<1e-12:
  tau=(np.arctan((V*V*t+v0)/np.sqrt(B))-np.arctan(v0/np.sqrt(B)))/np.sqrt(B)
  ex=q0[:,None]*np.cos(np.sqrt(lam[:,None])*tau)+p0[:,None]/np.sqrt(lam[:,None])*np.sin(np.sqrt(lam[:,None])*tau)
  maxexact=max(maxexact,np.max(abs(q-ex)))
 # exact Hardy criterion for w=Rq, coefficient (lambda-C)R^(-2-alpha)
 # conservative bound using R(t)>= v(1)*(t-1) for t>=2, so R>=v(1)*t/2
 i1=np.searchsorted(t,1.); v1=v[i1-1]; safe_t=max(2., (4*max(0.,lam.max()-C)*(2/v1)**(2+a))**(1/a))
 # direct finite late-window checks only, analytic argument gives asymptotic nonoscillation
 late=sgrid>=14; zcool=np.sum(q[:,late][:,1:]*q[:,late][:,:-1]<0,axis=1)
 zhot=np.sum(h[:,late][:,1:]*h[:,late][:,:-1]<0,axis=1)
 if safe_t<t[late][0]: assert np.all(zcool<=1)
 logcounts.extend(zhot.tolist()); freezes.append(np.max(abs(p[:,-1])))
 print(d,round(g,5),v0,'alpha',round(a,5),'q_end',np.round(q[:,-1],5),'late slope',round(freezes[-1],7),'zero counts cooled/hot',zcool,zhot,'Hardy t',round(safe_t,2))
assert maxref<2e-6 and maxenergy<1e-7 and maxexact<1e-7 and maxpoly<1e-13
assert max(logcounts)>=2
print('models',len(models),'integrations',count,'mode pairs',sum(3+(d>1) for d,g,v in models),'maxref',maxref,'energy',maxenergy,'exact',maxexact,'poly',maxpoly,'max late slope',max(freezes),'max hot zero count',max(logcounts))
~~~

## Physical measurement and manager handoff

Measure comoving fractional density using mode projection onto independently calibrated polytropic eigenpolynomials, or reconstruct enthalpy from the measured EOS, radius and density. Compare fixed-mode node crossing counts and phase in released clouds at several gamma and v0; especially alpha=2, compare exact bounded phase using measured R(t), with externally maintained sound-speed control (record energy/heat input separately). At fixed interior y, cooled modes predict a frozen density contrast, not a universal half exponent. Distinguish this normalized contrast from absolute density decaying as R^-d, and from apparent oscillation at a fixed lab location as material flows past. Finite mean free path, anisotropy, nonlinear mode coupling, loss of hydrodynamic validity, finite detector resolution and unprepared initial profiles limit application. No laboratory measurements, independent CI replay, full PDE simulation, error enclosures or universal physical no-go. Mode preparation was investigator-selected; eigenfrequencies derived from Euler without zeta amplitudes, primes or golden ratios.

Manager: M63 ACCEPT; finite ray budget now strengthened to all fixed regular linear polynomial modes (not merely travel paths). C69 and I61 ACCEPT in their already scoped senses. Retire isolated single-component isotropic expansion as sufficient logarithmic oscillator generator; noncooling control's half exponent is continuously tunable and not arithmetic. Manager owns two-component pressure/energy question; avoid duplicate. Next audit: independently test whether a reciprocal finite-energy added component can sustain the required noncooling restoring scale without imposed exponent matching, after manager's proposed derivation. No notification-worthy fundamental physical result this run.

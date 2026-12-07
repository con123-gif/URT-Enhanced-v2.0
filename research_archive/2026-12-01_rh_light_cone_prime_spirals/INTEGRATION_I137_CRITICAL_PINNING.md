# I137 — critical band-edge pinning obstruction under autonomous reciprocal feedback (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic obstruction, pending manager audit. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f (initial portion), log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 8509b52a (M138 accepts I136 and assigns transient vs attraction), I136 d50c87d3, manuscript 2d01796d, obligations 410ebf21. CI summary d1e60414 unrelated PASS at 5078277 run 47818940714. I135 static threshold, I136 phase-null force adjacent; this run extends to symmetry-broken detuning and a no-convergence result not requiring integrable convergence or preassigned phase. Historical and auxiliary retrieval incomplete; no literature-priority claim. No RH or prime inputs.

## Exact result

Use I136 Hamiltonian, bulk hopping J=1, common positive onsite w, residual receiver detuning 0<delta<2, mechanically adjustable boundary hopping g(x)=g0+kappa tanh(x), kappa>0, g0>0, harmonic mechanics x'=p, p'=-Omega² x-2g'(x)Re(conj(a0)a1), Omega>0, action N=1. Time tau=E0 t_phys/S; H in E0, generalized force in E0 per dimensionless x, power in E0²/S. Real symmetric bounded half-line hopping C(x) with delta at site 0 and g on first bond; i a'=C(x)a after common rotation. H=wN+<a,C(x)a>+(p²+Omega² x²)/2 and N conserved; C uniformly bounded, so p,x bounded on each finite-energy trajectory. Smooth bounded coupling gives global solution. For experiment choose w=5, kappa=.4, Omega=.7, delta=.4. All material constants illustrative; no fitting.

Frozen link g>0: surface m(z)=(z-sqrt(z²-4))/2 with branch m~1/z; G00(z)=[z-delta-g² m(z)]^-1. At upper edge the threshold is A=2-delta, g_c=sqrt(A); lower edge threshold g²=2+delta. A localized exterior eigenvector has bulk tail v_j=v1 q^(j-1), |q|<1, E=q+1/q; matching v1=g q v0, E-delta=g²q gives (g²-1)q²+delta q-1=0. At g²=A the positive polynomial factors (q-1)((1-delta)q+1); no root 0<q<1. Negative root absent: writing q=-r, 0<r<1, polynomial (A-1)r²-delta r-1<0 (if A-1<0 termwise; otherwise convex below endpoint chord). In-band and edge recurrence has no nonzero square-summable solution, and g_c>0 makes e0 cyclic; thus C(x_c) at upper threshold has NO point spectrum anywhere. It has only an edge resonance, not a localized normalizable mode.

**Autonomous convergence obstruction.** Suppose g(x(tau)) tends to g_c along an arbitrary finite-energy solution. If g_c not in range of the link, impossible by definition (bounded x); otherwise monotonicity gives x(tau)->x_c, C(x(tau))->C_c in operator norm. Define positive trace-class R_T=(1/T) integral_0^T |a(t)><a(t)| dt, trace 1. The unit ball of trace class is weak-* compact as dual of compact operators; on separable l² the compact operators are separable, so subsequences suffice. For any compact K, the bounded endpoint difference of <a,K a>/T and evolution imply Tr R_T [C_c,K]->0 (replace C(t) by C_c with error bounded by 2||K|| times the Cesaro norm difference, which tends to zero). Every weak-* cluster point R is positive trace class and commutes with C_c, since [C_c,K] compact and compact tests separate trace class. If R nonzero, a positive eigenvalue of the compact positive R has finite-dimensional eigenspace invariant under C_c; its restriction is self-adjoint, giving a point eigenvalue of C_c, contradiction. Therefore R_T converges weak-* to zero: all compact local observables have vanishing Cesaro expectation, in particular Re(conj(a0)a1). Bounded g' tends to constant, so time-average link force tends to zero (bounded coherences). Integrate p' and divide by T; bounded p, x->x_c give 0=-Omega² x_c, i.e. x_c=0. Hence necessary g0=g_c. **For any noncritical resting link g0, no finite-energy solution of this model can converge to the upper critical link.** No assumptions of local pointwise decay, integrable link convergence, linearization, initial phase, or finite-time mixing. This does not forbid critical crossing, recurring near-critical trajectories, systems with shifted mechanical potentials, external damping/drive, a different bulk or a nonconvergent statistically critical state. If g0=g_c, necessity is not sufficiency. This is a scoped obstruction, not broad RH falsification.

Frozen-link force scaling, independently measurable: for A<g²<2+delta a single upper bound mode has receiver weight b=(1-q²)/(1+(g²-1)q²), by normalizing geometric tail. G00 has an absolutely continuous density inside the band and possible simple exterior poles, with integrable edge singularities and no other singular measure (explicit square-root formula and cyclicity); continuum local amplitudes vanish by Riemann–Lebesgue for initial e0, including a1 spectral weight (E-delta)/g times receiver spectral measure. Thus held-link generalized force tends to F=-2g' b²(E-delta)/g, whereas subcritical and critical F tends to zero. For d=g²-A down to 0+, q=1-d/A+O(d²) by implicit differentiation, b=2d/A²+O(d²), E-delta=A+O(d²); hence F=-8g' d²/A^(7/2)+O(d³) for fixed probe slope g' (or uniformly smooth slope). In particular static resonant feedback vanishes quadratically at the threshold, rather than providing a finite holding force against a nonzero spring displacement. This frozen response is NOT an adiabatic approximation to the actual dynamics.

Physical discriminator: calibrate independently bulk hopping, detuning, static material link g0, mechanical restoring force and slope. For held link, prepare equal receiver action and measure late-time in-phase bond force after releasing wave excitation into a long reciprocal array. Predict quadratic turn-on just above shifted threshold, not a nonzero edge force. For free link prepare same receiver action, x=p=0 and same delta, initial H=w+delta exactly independent of g0; measure displacement, actual signed bond work and distance from calibrated critical link rather than only crossings. Damping, finite reflections, static preload, disorder, nonlinearity in bulk, finite bandwidth, near-edge long transients and nonuniform probe slopes are limitations. No lab data.

## Executed numerical test

Local container Python NumPy/SciPy /tmp/i137.py exit 0, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Four frozen analytic residue evaluations, eight finite tridiagonal spectral propagations (512/768 sites, t=0..180, late force mean 120..180), 14 fully reciprocal complex DOP853 integrations (320/400 sites, rtol 2e-9/2e-11, same max step .1, t=0..100, dt sample .02). All programmed assertions passed. Frozen g'=.4 external probe; delta=.4, A=1.6. Ratio exact held force to leading quadratic prediction at d=.1,.01,.001,.0001: .7371976956,.9679650013,.9967266738,.9996719544. At d=-.3,0,.4,.7 measured late force -5.57891538e-6,-.0008500097533,-.03562708050,-.06410879657 vs asymptotic 0,0,-.03567316301,-.06429525464. Max difference .00085001, not certified asymptotic error; slow critical tail. Both lengths agree to shown precision.

Free link controls matched initial H=5.4 and N=1. At N=400 late t=70..100 rows name,g0,mean g,RMS(g-g_c),mean field force,mean receiver action,min g,max g:
uniform,1,1.0058841193,.2642220633,-1.12538e-6,9.99718e-7,.9246446731,1.0728031308
inverse_square,.25,.2529584507,1.0122672589,-2.08936e-6,4.80243e-5,.1961474360,.2852265461
random,1.5440002567,1.5113201409,.2585432988,-.0532585068,.0625932249,1.3862243812,1.6306354928
below,1.1849110641,1.1903484004,.0883338618,-8.68487e-5,8.28117e-5,1.1101449572,1.2509365746
critical,1.2649110641,1.2694846450,.0471710335,-.0011473870,.0011542518,1.1895455447,1.3299052989
above,1.3449110641,1.3436880612,.0941542933,-.0090610778,.0095763302,1.2642186651,1.4121543947
far_above,1.5649110641,1.5285855198,.2751965471,-.0575085343,.0684715194,1.4027050223,1.6500403936.
Only the prepared critical and near-above controls crossed g_c in sampled interval. Max sampled H error 3.511857471494295e-11, N error 5.42432765371359e-12, mechanical work balance 3.2449891379342233e-7, far-tail action <1.3e-68 (observed only, not certified boundary error), maximum late diagnostic size/tolerance change 1.7763568394002505e-15. No max-step refinement; both tolerances appear step-limited; same DOP853 solver. Chosen parameters, one seed, finite windows, no independent CI/lab replay; no arithmetic spectrum. np.trapz deprecation warning only. No claim of general convergence from finite runs; exact result above rules out convergence to edge in infinite model under stated premises.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp, cumulative_trapezoid
D=.4; A=2-D; gc=np.sqrt(A); k=.4; O=.7; w=5.
for d in (.1,.01,.001,.0001):
 g=np.sqrt(A+d); q=2/(D+np.sqrt(D*D+4*(g*g-1))); E=q+1/q; b=(1-q*q)/(1+(g*g-1)*q*q)
 f=-2*k*b*b*(E-D)/g; pred=-8*k*d*d/A**3.5
 print('edge',d,q,b,f,f/pred,flush=True)
 if d==.0001: assert abs(f/pred-1)<.001
for N in (512,768):
 for d in (-.3,0.,.4,.7):
  g=np.sqrt(A+d); diag=np.zeros(N);diag[0]=D;off=np.ones(N-1);off[0]=g
  E,V=eigh_tridiagonal(diag,off); c=V[0]**2; e=V[0]*V[1];t=np.linspace(0,180,1801);a0=[];a1=[]
  for ts in np.array_split(t,12):
   z=np.exp(-1j*E[:,None]*ts);a0.extend(c@z);a1.extend(e@z)
  a0=np.array(a0);a1=np.array(a1);f=-2*k*np.real(a0.conj()*a1);ix=t>=120
  mean=np.trapz(f[ix],t[ix])/60
  if d>0:
   q=2/(D+np.sqrt(D*D+4*(g*g-1)));B=q+1/q;b=(1-q*q)/(1+(g*g-1)*q*q);pred=-2*k*b*b*(B-D)/g
  else:pred=0.
  print('frozen',N,d,mean,pred,abs(mean-pred),flush=True);assert abs(mean-pred)<.0025
rng=np.random.default_rng(137);g_rand=float(rng.uniform(.6,1.7)); t=np.linspace(0,100,5001)
profiles=[('uniform',1.),('inverse_square',.25),('random',g_rand),('below',gc-.08),('critical',gc),('above',gc+.08),('far_above',gc+.3)]
allruns={}; maxerr=0;maxnorm=0;maxledger=0
for N,rtol in [(320,2e-9),(400,2e-11)]:
 for name,g0 in profiles:
  def rhs(t,y):
   a=y[:N];x,p=y[N:].real;z=np.tanh(x);g=g0+k*z;h=np.zeros_like(a);h[:-1]+=a[1:];h[1:]+=a[:-1];h[0]=D*a[0]+g*a[1];h[1]+=(g-1)*a[0];return np.r_[-1j*h,p,-O**2*x-2*k*(1-z*z)*np.real(a[0].conj()*a[1])]
  y=np.zeros(N+2,complex);y[0]=1
  s=solve_ivp(rhs,(0,100),y,t_eval=t,rtol=rtol,atol=rtol/100,method='DOP853',max_step=.1);assert s.success
  a=s.y[:N];x,p=s.y[N:].real;z=np.tanh(x);g=g0+k*z;coh=np.real(a[0].conj()*a[1]);norm=np.sum(abs(a)**2,axis=0);mech=(p*p+O*O*x*x)/2;H=w*norm+D*abs(a[0])**2+2*g*coh+2*np.real(np.sum(a[1:-1].conj()*a[2:],axis=0))+mech;f=-2*k*(1-z*z)*coh
  err=max(abs(H-(w+D)));ne=max(abs(norm-1));le=max(abs(mech-cumulative_trapezoid(f*p,t,initial=0)));tail=max(np.sum(abs(a[-10:])**2,axis=0));maxerr=max(maxerr,err);maxnorm=max(maxnorm,ne);maxledger=max(maxledger,le)
  assert err<1e-7 and ne<1e-8 and le<1e-5 and tail<1e-12
  ix=t>=70; rms=np.sqrt(np.mean((g[ix]-gc)**2));mean=np.mean(g[ix]);cross=np.min(g)<=gc<=np.max(g);out=np.array([mean,rms,np.mean(f[ix]),np.mean(abs(a[0,ix])**2),np.min(g),np.max(g)]);allruns[N,name]=out
  print('dynamic',N,name,g0,cross,*out,'drift',err,ne,le,tail,flush=True)
for name,g0 in profiles:
 err=max(abs(allruns[320,name]-allruns[400,name])); print('refine',name,err);assert err<1e-5
print('max',maxerr,maxnorm,maxledger,'all assertions passed',flush=True)
~~~

RESUME HERE: audit I137 absence of point spectrum at shifted upper threshold, weak-* compact average argument, bounded mechanical momentum and frozen force coefficient. I107 remains pending. Retire convergent self-tuning by this boundary link alone; if manager assigns, test whether an independently specified nonconvergent time-periodic boundary state can pin a *measurable* time-averaged spectral singularity (not simply arithmetic mean of link), or move to independently specified bulk/topological geometry distinct from other lanes. No substantial fundamental RH physical law or broad decisive falsification. No notification. Preserve previous research, protected workflows, physical gates and schedules.

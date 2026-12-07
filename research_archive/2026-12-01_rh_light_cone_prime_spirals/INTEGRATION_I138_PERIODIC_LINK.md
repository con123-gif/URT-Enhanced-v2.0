# I138 — low-frequency periodic reciprocal boundary cannot trap a Floquet state (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem, pending manager audit. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f and log 4fccb595 (initial portions), protocol ca67d897, continuity 61459cfd, BOARD a6576808 (M139 accepts I137, assigns nonconvergent periodic boundary), manuscript 96e2a21e, obligations 34ba233c, I137 669e8ad7, CI summary 26a22b9a unrelated PASS 57fb0ae. Retrieved historical Dec 1 cone and echo summaries and Dec 2–5 sideband/Floquet work; previous I99–101 constructed radiation node and transverse Floquet instability, I135–137 static edge and convergence obstruction. P-G84 prior sideband instability, distinct from absence of any Floquet point spectrum at a single harmonically modulated contact. Full historical and auxiliary records not recovered, directory listing empty; no priority claim or confirmed live dispatch. This is the M139 assigned boundary lane, not bulk packet transport or prime scattering. No arithmetic inputs.

## Exact theorem
Use I137 half-line dimensionless hopping C(t): onsite detuning delta at site 0, real first link g(t)=g0+c sin(O t), c nonzero, bulk hopping J=1, no bulk onsite shifts after common rotation. More generally a real single harmonic with arbitrary phase. Unit time S/E0, link and frequency in E0/S physical angular-frequency units, field energy E0(w N+<a,Ca>), a'= -i C(t)a, N=||a||² conserved. Choose w sufficiently large for positive instantaneous field energy. Time dependent drive exchanges energy, not an isolated field Hamiltonian.

**For 0<O<=2/3, the period propagator U(P), P=2pi/O, has no point spectrum anywhere, regardless of g0, nonzero c or delta.** In physical units O_phys <= (2/3) J_phys. Sufficient condition, not a sharp threshold.

Proof: assume a nonzero normalizable Floquet eigenvector, U(P)a(0)=exp(-i eps P)a(0), eps real. Periodic factor exp(i eps t)a(t) has Fourier coefficients A_n in l²(half-line) and sum_n ||A_n||² finite (Hilbert-valued Parseval). Use exp(-in O t), E_n=eps+n O. Bounded smooth C makes Fourier equations valid. Write u_n=A_n(0), v_n=A_n(1). Link convolution G z at n = g0 z_n + g_+ z_(n-1)+g_- z_(n+1), where both nonzero conjugate coefficients for c nonzero. Receiver and first bulk equations:
(E_n-delta) u_n=(G v)_n,
E_n v_n=A_n(2)+(G u)_n.
For j>=2, E_n A_n(j)=A_n(j-1)+A_n(j+1).
If E_n in [-2,2], the free recurrence has no nonzero l² tail, including band edges (oscillatory, or constant/linear times sign). Thus v_n and all bulk sites vanish. For all E_n, if v_n=0 then the entire tail vanishes: outside the band the unique possible l² recurrence is a single decaying root and its boundary value zero kills it; inside the band use previous argument.

Interval [-2,2] contains at least six consecutive E_n when O<=2/3 (length >= six lattice spacings). For each of the four interior indices, (G v)_n=0. Thus u_n=0 except possibly one index E_n=delta. Among four consecutive indices after deleting at most one, at least two consecutive remain. On this adjacent pair all u,v vanish. Propagate in either direction: at a zero index with one neighbor also zero, receiver equation forces the other neighbor's v to vanish (nonzero g_±); at the same index its tail is zero, so the site-1 equation forces the other neighbor's u to vanish. Iterate; every Fourier coefficient vanishes, contradiction. No perturbative, adiabatic or weak-driving premise. The theorem does not extend automatically to multiharmonic modulation, finite chains, disorder, interior contacts, finite-dimensional arrays or arbitrary O.

Discrete-time compact-observable RAGE/Wiener lemma consequence: for every initial normalizable state and finite-site projection Q, lim_{M->infty} (1/M) sum_{m=0}^{M-1} ||Q U(P)^m a||²=0. For within-cycle s, apply the same lemma to compact operator Q U(s,0); integrate over s with dominated convergence to obtain continuous-time Cesaro local action zero. No rate, absolute-continuous spectrum, monotone escape or pointwise decay claimed. In particular mean absolute bond coherence vanishes by 2|a0 a1|<=|a0|²+|a1|². The corresponding spectral measure has no atoms; its singular-continuous/absolutely-continuous decomposition and edge exponent remain undetermined.

**Conditional autonomous corollary:** retain I137 mechanical equations x'=p, p'=-Omega_m² x-2g'(x)Re(conj(a0)a1), positive Omega_m, monotone g(x)=g0+k tanh x, k>0. Suppose an exact nonconstant, single-harmonic g(t) with O<=2/3 persists for all t>=0. Invertible g and finite x imply smooth periodic x and force; g' bounded, mean absolute force zero by preceding result. Since force itself is periodic it must vanish identically; x is a free harmonic oscillator centered at zero. For a nonzero free sinusoid x=A sin(Omega_m t+phase), tanh(x) cannot be a single sinusoid: its zeros force matching fundamental frequency/phase, derivative at zero fixes sinusoid amplitude A, but extrema give tanh(A) != A. Contradiction. For a linear link the argument only forces free mechanical motion, not impossibility. This excludes exactly periodic single-harmonic link motion of specified frequency in the tanh model, not almost-periodic, multi-harmonic, transient or generic nonlinear self-tuning. A mechanical period is not a guarantee of a Floquet-localized field.

## Physical discriminator
Prepare the same calibrated static bound mode at g0 above the shifted upper threshold, then compare no modulation, weak and stronger single-frequency sinusoidal modulation, inverse-square harmonics and seeded random harmonic controls with equal modulation coefficient l² norm for the three stronger controls. Record stroboscopic near-contact action (not just bare receiver amplitude), integrated signed modulation work and flux escaping the contact. A stationary static mode remains localized, whereas a single-harmonic drive within the theorem range cannot retain positive infinite-time Cesaro local action; slow leakage at weak modulation is expected to complicate observation. The random and power controls are not covered by the theorem. The drive is prescribed, with physical power 2 E0²/S gdot Re(conj(a0)a1) where dot denotes dimensionless-time derivative. A finite array can recur; measure before reflection, independently calibrate g(t), detuning, J, and initial bound profile. Work includes external source, not a closed autonomous energy budget. No experimental data.

## Executed experiment
Local container Python NumPy/SciPy /tmp/i138.py exit 0, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Ten DOP853 trajectories, N=768/896, max step .16/.08, common rtol 2e-10 atol 2e-12. delta=.4, g0=1.45, O=.5, w=5; q=.7880978832848957, bound E=2.0569757996064935. Initially identical normalized static upper bound vector, truncated tail; 24 periods, 256 observations/period. Accumulated external work integrated as additional dynamical variable. Stronger drive norm .3, weak .03. Fine-size rows name, average action in first 8 sites over stroboscopic periods 1–8, 9–16, 17–24; last action; signed work:
static .97236367 .97236367 .97236367 .97236367 0
harmonic .349104213 .0237631781 .00164103524 .000391308350 -.504924739
weak .96436747 .93958670 .91579293 .90558238 -.03690810
power .35940568 .02693880 .00205287 .00052292 -.49648120
random .41690843 .06610417 .01041761 .00399675 -.69732112
Maximum sampled action error 1.61196045e-9, external-work energy ledger error 1.13755663e-8, far-tail action 8.85488414e-64 (observed, not certified boundary error), diagnostic refinement max 1.24210320e-9. All programmed assertions passed; no assertion of decay rate or finite-time loss as proof of absence of atoms. No direct spectrum or flux FFT, no independent solver or lab, one seed, chosen material and prepared bound state, finite windows, size and step varied together; work ledger derived from same Hamiltonian. Finite controls do not establish behavior at other drive frequencies. No prime-log spectrum or fundamental RH law. The exact theorem is a scoped obstruction to periodic bound-state persistence, not decisive falsification of broad hypothesis.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp,cumulative_trapezoid
D=.4;g0=1.45;O=.5;w=5.;amp=.3
q=2/(D+np.sqrt(D*D+4*(g0*g0-1)));E=q+1/q
print('q,E',q,E,flush=True)
rng=np.random.default_rng(138);rv=rng.normal(size=3);rv=amp*rv/np.linalg.norm(rv)
profiles={'static':np.zeros(3),'harmonic':np.array([amp,0,0]),'weak':np.array([amp/10,0,0]),'power':amp*np.array([1.,.25,1/9])/np.linalg.norm([1.,.25,1/9]),'random':rv}
T=2*np.pi/O;t=np.linspace(0,24*T,24*256+1);res={};mx=np.zeros(3)
for N,step in [(768,.16),(896,.08)]:
 for name,c in profiles.items():
  k=np.arange(1,4);a=np.r_[1,g0*q**np.arange(1,N)];a=a/np.linalg.norm(a);y=np.r_[a.astype(complex),0j]
  def rhs(t,y):
   a=y[:N];g=g0+c@np.sin(k*O*t);dg=(c*k*O)@np.cos(k*O*t);h=np.zeros_like(a);h[:-1]+=a[1:];h[1:]+=a[:-1];h[0]=D*a[0]+g*a[1];h[1]+=(g-1)*a[0];return np.r_[-1j*h,2*dg*np.real(a[0].conj()*a[1])]
  s=solve_ivp(rhs,(0,t[-1]),y,t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853',max_step=step);assert s.success
  a=s.y[:N];g=g0+c@np.sin(k[:,None]*O*t);coh=np.real(a[0].conj()*a[1]);norm=np.sum(abs(a)**2,axis=0);H=w*norm+D*abs(a[0])**2+2*g*coh+2*np.real(np.sum(a[1:-1].conj()*a[2:],axis=0));err=np.array([max(abs(norm-1)),max(abs(H-H[0]-s.y[-1].real)),max(np.sum(abs(a[-10:])**2,axis=0))]);mx=np.maximum(mx,err);assert err[0]<1e-7 and err[1]<1e-6 and err[2]<1e-10
  local=np.sum(abs(a[:8])**2,axis=0);st=local[::256];out=np.array([np.mean(st[1:9]),np.mean(st[9:17]),np.mean(st[17:25]),st[-1],s.y[-1,-1].real]);res[N,name]=out;print(N,name,out,err,flush=True)
  if name=='static':assert max(abs(st-st[0]))<1e-7
for name in profiles:
 err=max(abs(res[768,name]-res[896,name]));print('refine',name,err,flush=True);assert err<1e-5
print('max errors',mx,'all assertions passed',flush=True)
~~~

RESUME HERE: manager audit Fourier signs, six-channel counting, zero-tail implication, two-index propagation, discrete RAGE/Wiener and periodic mechanical corollary. I107 pending. If assigned, test whether multiharmonic endogenous link motion permits a localized Floquet state without tuned source, using finite-bandwidth sideband recurrence and direct local spectral diagnostics; no further repetition of static pinning. No notification. Previous projects, board ownership, gates, workflows and schedules unchanged.
